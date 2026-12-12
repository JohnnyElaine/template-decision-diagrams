# tdd_viz.py
from __future__ import annotations

import ast
import json
import re
import subprocess
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Tuple, Union


@dataclass(frozen=True)
class TemplateColor:
    """Translucent fill + solid border pair for a single template ID."""
    fill: str          # 8-digit RGBA hex (#RRGGBBAA) for call & header nodes
    border: str        # Solid hex border color
    cluster_fill: str  # Very low-alpha RGBA hex for template definition box


DEFAULT_PALETTE: Tuple[TemplateColor, ...] = (
    TemplateColor(fill="#6366F130", border="#4F46E5", cluster_fill="#6366F110"),  # Indigo
    TemplateColor(fill="#10B98130", border="#059669", cluster_fill="#10B98110"),  # Emerald
    TemplateColor(fill="#F59E0B30", border="#D97706", cluster_fill="#F59E0B10"),  # Amber
    TemplateColor(fill="#EC489930", border="#DB2777", cluster_fill="#EC489910"),  # Rose
    TemplateColor(fill="#06B6D430", border="#0891B2", cluster_fill="#06B6D410"),  # Cyan
    TemplateColor(fill="#8B5CF630", border="#7C3AED", cluster_fill="#8B5CF610"),  # Violet
)


@dataclass
class TDDStyleConfig:
    """Centralized visual & label configuration for slide-ready Graphviz exports."""
    # Label formatting
    label_style: str = "math"                    # "math" | "code" | "dtcontrol"
    var_index_offset: Optional[int] = None       # None = auto-detect (0 if x[0] exists, else -1)
    show_node_ids: bool = False                  # Set True only when debugging node IDs
    max_leaf_actions: int = 3                    # Collapse leaf sets larger than this into "{N actions}"
    show_template_index: Optional[bool] = None   # None = auto (show t_0 only if >1 template exists)
    var_names: Optional[Union[Dict[int, str], List[str]]] = None  # Optional human-readable names for x[i]

    # Decision Tree options
    dt_match_tdd_branch_order: bool = True       # True: False (dotted) left, True (solid) right
    highlight_dt_templates: bool = False         # True: tint isomorphic template subtrees in DT

    # Colors & layout
    palette: Tuple[TemplateColor, ...] = DEFAULT_PALETTE
    decision_fill: str = "#FFFFFF"
    decision_border: str = "#1E293B"
    edge_color: str = "#1E293B"
    transparent_bg: bool = True                  # Transparent PDF background for slides
    show_root_arrow: bool = True                 # Incoming entry arrow at root node
    wrap_template_clusters: bool = True          # Subtle translucent box around template definitions

    # Typography & spacing
    font_name: str = "Helvetica"
    font_size: int = 12
    edge_font_size: int = 10
    ranksep: float = 0.45
    nodesep: float = 0.35

    def color_for_template(self, tid: int) -> TemplateColor:
        return self.palette[tid % len(self.palette)]


def _escape_html(text: str) -> str:
    return (
        text.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
    )


class LabelFormatter:
    """Formats raw TDD/DT node labels into clean Graphviz HTML or text labels."""

    _CONSTRAINT_RE = re.compile(r"^(?:x\[(\d+)\]|var(\d+))\s*(<=|>=|<|>|==)\s*(.+)$")
    _TEMPLATE_EXIT_RE = re.compile(r"^t(\d+)-(\d+):(\d+)$")

    def __init__(self, config: TDDStyleConfig, num_templates: int = 1, detected_offset: int = 0):
        self.cfg = config
        self.num_templates = num_templates
        self.offset = config.var_index_offset if config.var_index_offset is not None else detected_offset
        if isinstance(config.var_names, list):
            self.var_map: Dict[int, str] = {i: name for i, name in enumerate(config.var_names)}
        elif isinstance(config.var_names, dict):
            self.var_map = dict(config.var_names)
        else:
            self.var_map = {}

    @staticmethod
    def infer_offset(labels: Iterable[str]) -> int:
        x_indices = []
        for lbl in labels:
            m = LabelFormatter._CONSTRAINT_RE.match(lbl.strip())
            if m and m.group(1) is not None:
                x_indices.append(int(m.group(1)))
        if not x_indices:
            return 0
        return 0 if min(x_indices) == 0 else -1

    def _prefix(self, node_id: Optional[int]) -> str:
        return f"{node_id}: " if (self.cfg.show_node_ids and node_id is not None) else ""

    @staticmethod
    def _clean_number(val_str: str) -> str:
        try:
            f = float(val_str)
            return str(int(f)) if f.is_integer() else f"{f:g}"
        except ValueError:
            return val_str

    def format_decision(self, raw_label: str, node_id: Optional[int] = None) -> str:
        m = self._CONSTRAINT_RE.match(raw_label.strip())
        if not m:
            return f'"{self._prefix(node_id)}{raw_label}"'

        raw_idx = int(m.group(1) if m.group(1) is not None else m.group(2))
        idx = raw_idx + self.offset if m.group(1) is not None else raw_idx
        op = m.group(3)
        thresh = self._clean_number(m.group(4))
        prefix = self._prefix(node_id)
        custom_name = self.var_map.get(raw_idx)

        if self.cfg.label_style == "math":
            html_op = "&le;" if op == "<=" else ("&ge;" if op == ">=" else _escape_html(op))
            if custom_name:
                return f"<{prefix}<I>{_escape_html(custom_name)}</I> {html_op} {thresh}>"
            return f"<{prefix}<I>x</I><SUB>{idx}</SUB> {html_op} {thresh}>"

        if custom_name:
            return f'"{prefix}{custom_name} {op} {thresh}"'
        if self.cfg.label_style == "dtcontrol":
            return f'"{prefix}var{idx} {op} {thresh}"'
        return f'"{prefix}x[{idx}] {op} {thresh}"'

    def format_leaf(self, actions: List[str], node_id: Optional[int] = None) -> str:
        prefix = self._prefix(node_id)
        cleaned = [self._clean_number(a) for a in actions]
        if len(cleaned) > self.cfg.max_leaf_actions:
            return f'"{prefix}{{{len(cleaned)} actions}}"'

        if self.cfg.label_style == "math":
            def fmt_act(a: str) -> str:
                if a.isdigit():
                    return f"&alpha;<SUB>{a}</SUB>"
                return _escape_html(a)
            items = ", ".join(fmt_act(a) for a in cleaned)
            return f"<{prefix}{{{items}}}>"
        if self.cfg.label_style == "dtcontrol":
            items = ", ".join(f"act{a}" if a.isdigit() else a for a in cleaned)
            return f'"{prefix}{items}"'
        return f'"{prefix}{{{", ".join(cleaned)}}}"'

    def format_template_exit(self, raw_label: str, node_id: Optional[int] = None) -> str:
        m = self._TEMPLATE_EXIT_RE.match(raw_label.strip())
        if not m:
            return f'"{self._prefix(node_id)}{raw_label}"'
        out_idx = int(m.group(2))
        prefix = self._prefix(node_id)

        if self.cfg.label_style == "math":
            return f"<{prefix}{{<I>o</I><SUB>{out_idx}</SUB>}}>"
        return f'"{prefix}{{o{out_idx}}}"'

    def format_template_signature(
        self, tid: int, arity: int, node_id: Optional[int] = None
    ) -> str:
        prefix = self._prefix(node_id)
        show_idx = (
            self.cfg.show_template_index
            if self.cfg.show_template_index is not None
            else (self.num_templates > 1)
        )

        if self.cfg.label_style == "math":
            t_sym = f"<I>t</I><SUB>{tid}</SUB>" if show_idx else "<I>t</I>"
            ports = ", ".join(f"<I>o</I><SUB>{i}</SUB>" for i in range(arity))
            return f"<{prefix}{t_sym}&lang;{ports}&rang;>"

        t_sym = f"T{tid}" if show_idx else "T"
        ports = ", ".join(f"o{i}" for i in range(arity))
        return f'"{prefix}{t_sym}({ports})"'


class TDDDotExporter:
    """Exports a TDD instance to styled Graphviz DOT."""

    def __init__(self, config: Optional[TDDStyleConfig] = None):
        self.cfg = config or TDDStyleConfig()

    def export(self, tdd, root, output_path: str) -> str:
        num_templates = len(tdd.template_store)
        labels = [
            n.label
            for n in tdd.node_store.values()
            if not n.is_leaf() and not n.is_template()
        ]
        fmt = LabelFormatter(
            self.cfg,
            num_templates=num_templates,
            detected_offset=LabelFormatter.infer_offset(labels),
        )
        template_arities = self._collect_template_arities(tdd, root)

        lines: List[str] = [
            "digraph G {",
            f'  bgcolor="{"transparent" if self.cfg.transparent_bg else "white"}";',
            f"  ranksep={self.cfg.ranksep};",
            f"  nodesep={self.cfg.nodesep};",
            f'  node [fontname="{self.cfg.font_name}", fontsize={self.cfg.font_size}, penwidth=1.2];',
            f'  edge [fontname="{self.cfg.font_name}", fontsize={self.cfg.edge_font_size}, color="{self.cfg.edge_color}", penwidth=1.2];',
        ]

        if self.cfg.show_root_arrow:
            lines.append("  __root_entry__ [shape=point, width=0.01, height=0.01, style=invis];")
            lines.append(f"  __root_entry__ -> {root.id} [arrowsize=0.8];")

        visited = set()
        lines.extend(self._render_nodes(root, fmt, visited, indent="  "))

        for tid, troot in tdd.template_store.items():
            tcolor = self.cfg.color_for_template(tid)
            arity = template_arities.get(tid, 0)
            sig_label = fmt.format_template_signature(tid, arity)
            body: List[str] = [
                f't{tid} [label={sig_label}, shape=box, style="rounded,filled", '
                f'fillcolor="{tcolor.fill}", color="{tcolor.border}", penwidth=1.4];',
                f't{tid} -> {troot.id} [style=dashed, color="{tcolor.border}"];',
            ]
            body.extend(self._render_nodes(troot, fmt, visited, indent=""))

            if self.cfg.wrap_template_clusters:
                lines.extend([
                    f"  subgraph cluster_t{tid} {{",
                    '    style="rounded,filled,dashed";',
                    f'    fillcolor="{tcolor.cluster_fill}";',
                    f'    color="{tcolor.border}";',
                    "    penwidth=1.0;",
                    "    margin=12;",
                    *(f"    {line}" for line in body),
                    "  }",
                ])
            else:
                lines.extend(f"  {line}" for line in body)

        lines.append("}")
        dot_source = "\n".join(lines) + "\n"
        Path(output_path).write_text(dot_source, encoding="utf-8")
        return dot_source

    def _collect_template_arities(self, tdd, root) -> Dict[int, int]:
        arities: Dict[int, int] = {}
        seen = set()

        def walk(n):
            if n in seen:
                return
            seen.add(n)
            if n.is_template() and n.template_id not in arities:
                arities[n.template_id] = len(n.children)
            for child in n.children.values():
                walk(child)

        walk(root)
        for troot in tdd.template_store.values():
            walk(troot)
        return arities

    def _render_nodes(self, pnode, fmt: LabelFormatter, visited: set, indent: str) -> List[str]:
        if pnode in visited:
            return []
        visited.add(pnode)
        out: List[str] = []

        if pnode.is_leaf():
            if getattr(pnode, "actions", None):
                lbl = fmt.format_leaf(pnode.actions, pnode.id)
            elif pnode.label.startswith("t"):
                lbl = fmt.format_template_exit(pnode.label, pnode.id)
            else:
                lbl = fmt.format_leaf(_parse_action_list(pnode.label), pnode.id)
            out.append(f"{indent}{pnode.id} [label={lbl}, shape=none, margin=0.04];")
            return out

        if pnode.is_template():
            tid = pnode.template_id
            tcolor = self.cfg.color_for_template(tid)
            lbl = fmt.format_template_signature(tid, len(pnode.children), pnode.id)
            out.append(
                f'{indent}{pnode.id} [label={lbl}, shape=box, style="filled", '
                f'fillcolor="{tcolor.fill}", color="{tcolor.border}", penwidth=1.5];'
            )
            for branch_idx, child in sorted(pnode.children.items()):
                out.append(
                    f'{indent}{pnode.id} -> {child.id} '
                    f'[label=" {branch_idx} ", style=dashed, color="{tcolor.border}"];'
                )
        else:
            lbl = fmt.format_decision(pnode.label, pnode.id)
            out.append(
                f'{indent}{pnode.id} [label={lbl}, shape=box, style="rounded,filled", '
                f'fillcolor="{self.cfg.decision_fill}", color="{self.cfg.decision_border}"];'
            )
            if len(pnode.children) == 2 and 0 in pnode.children and 1 in pnode.children:
                out.append(f"{indent}{pnode.id} -> {pnode.children[0].id} [style=dotted];")
                out.append(f"{indent}{pnode.id} -> {pnode.children[1].id} [style=solid];")
            else:
                for branch_idx, child in sorted(pnode.children.items()):
                    out.append(f'{indent}{pnode.id} -> {child.id} [label=" {branch_idx} ", style=dashed];')

        for _, child in sorted(pnode.children.items()):
            out.extend(self._render_nodes(child, fmt, visited, indent))
        return out


class DTDotExporter:
    """Exports a dtControl DecisionTree (or custom JSON tree) to match TDD styling."""

    def __init__(self, config: Optional[TDDStyleConfig] = None):
        self.cfg = config or TDDStyleConfig()

    def _base_header(self, root_id: str) -> List[str]:
        lines = [
            "digraph G {",
            f'  bgcolor="{"transparent" if self.cfg.transparent_bg else "white"}";',
            f"  ranksep={self.cfg.ranksep};",
            f"  nodesep={self.cfg.nodesep};",
            f'  node [fontname="{self.cfg.font_name}", fontsize={self.cfg.font_size}, penwidth=1.2];',
            f'  edge [fontname="{self.cfg.font_name}", fontsize={self.cfg.edge_font_size}, color="{self.cfg.edge_color}", penwidth=1.2];',
        ]
        if self.cfg.show_root_arrow:
            lines.append("  __root_entry__ [shape=point, width=0.01, height=0.01, style=invis];")
            lines.append(f"  __root_entry__ -> {root_id} [arrowsize=0.8];")
        return lines

    def export_from_tree(self, dt_root, output_path: str, tdd=None) -> str:
        """Exports directly from an in-memory DecisionTree root node."""
        num_templates = len(tdd.template_store) if tdd is not None else 0

        labels: List[str] = []

        def collect(n):
            if not n.is_leaf():
                labels.append(n.split.print_c())
                collect(n.children[0])
                collect(n.children[1])

        collect(dt_root)

        fmt = LabelFormatter(
            self.cfg,
            num_templates=max(1, num_templates),
            detected_offset=LabelFormatter.infer_offset(labels),
        )
        matched_nodes = (
            self._match_templates_on_dt(dt_root, tdd)
            if (tdd is not None and self.cfg.highlight_dt_templates)
            else {}
        )

        lines = self._base_header("0")
        counter = [0]

        def walk(node) -> int:
            nid = counter[0]
            counter[0] += 1

            if node.is_leaf():
                raw_acts = node.actual_label if isinstance(node.actual_label, list) else [node.actual_label]
                actions = sorted(str(a) for a in raw_acts)
                lbl = fmt.format_leaf(actions, nid)
                lines.append(f"  {nid} [label={lbl}, shape=none, margin=0.04];")
                return nid

            tid = matched_nodes.get(id(node))
            if tid is not None:
                tcolor = self.cfg.color_for_template(tid)
                fill, border = tcolor.fill, tcolor.border
            else:
                fill, border = self.cfg.decision_fill, self.cfg.decision_border

            lbl = fmt.format_decision(node.split.print_c(), nid)
            lines.append(
                f'  {nid} [label={lbl}, shape=box, style="rounded,filled", '
                f'fillcolor="{fill}", color="{border}"];'
            )

            # In dtControl: children[0] is True (solid), children[1] is False (dotted)
            true_child, false_child = node.children[0], node.children[1]
            if self.cfg.dt_match_tdd_branch_order:
                false_id = walk(false_child)
                true_id = walk(true_child)
                lines.append(f"  {nid} -> {false_id} [style=dotted];")
                lines.append(f"  {nid} -> {true_id} [style=solid];")
            else:
                true_id = walk(true_child)
                false_id = walk(false_child)
                lines.append(f"  {nid} -> {true_id} [style=solid];")
                lines.append(f"  {nid} -> {false_id} [style=dotted];")
            return nid

        walk(dt_root)
        lines.append("}")
        dot_src = "\n".join(lines) + "\n"
        Path(output_path).write_text(dot_src, encoding="utf-8")
        return dot_src

    def _match_templates_on_dt(self, dt_root, tdd) -> Dict[int, int]:
        """Finds DT nodes belonging to a TDD template subtree so they can be tinted."""
        matched: Dict[int, int] = {}

        def norm_constraint(s: str):
            m = LabelFormatter._CONSTRAINT_RE.match(s.strip())
            if not m:
                return s.strip()
            raw_idx = int(m.group(1) if m.group(1) is not None else m.group(2))
            return (raw_idx, m.group(3), float(m.group(4)))

        def match_subtree(dt_node, tpl_node) -> Optional[List[int]]:
            # 1. Template exit port (e.g. "t0-0:1") matches any continuation (leaf or subtree)
            if tpl_node.is_leaf() and LabelFormatter._TEMPLATE_EXIT_RE.match(tpl_node.label.strip()):
                return []

            # 2. Nested template call inside another template definition: expand recursively
            if tpl_node.is_template():
                sub_troot = tdd.template_store.get(tpl_node.template_id)
                if sub_troot is None:
                    return None
                return match_subtree(dt_node, sub_troot)

            # 3. Direct leaf child preserved on template root by tdd.make_template()
            #    (acts as an exit port for any leaf, or matches an identical concrete leaf)
            if tpl_node.is_leaf():
                return [] if dt_node.is_leaf() else None

            if dt_node.is_leaf():
                return None

            if norm_constraint(dt_node.split.print_c()) != norm_constraint(tpl_node.label):
                return None

            # In dtControl: children[1] is False (TDD branch 0), children[0] is True (TDD branch 1)
            left_ids = match_subtree(dt_node.children[1], tpl_node.children[0])
            if left_ids is None:
                return None
            right_ids = match_subtree(dt_node.children[0], tpl_node.children[1])
            if right_ids is None:
                return None
            return [id(dt_node)] + left_ids + right_ids

        def scan(dt_node):
            if dt_node.is_leaf():
                return
            for tid, troot in tdd.template_store.items():
                hit = match_subtree(dt_node, troot)
                if hit:
                    for obj_id in hit:
                        matched[obj_id] = tid
            scan(dt_node.children[0])
            scan(dt_node.children[1])

        scan(dt_root)
        return matched


class _JsonSplit:
    def __init__(self, expr: str):
        self.expr = expr

    def print_c(self) -> str:
        return self.expr


class _JsonTreeNode:
    """Duck-typed DecisionTree node compatible with dt2dd() and DTDotExporter."""

    def __init__(
        self,
        expr: str = "",
        true_branch: Optional["_JsonTreeNode"] = None,
        false_branch: Optional["_JsonTreeNode"] = None,
        actions: Optional[Union[str, List[str]]] = None,
    ):
        self.actual_label = actions
        self.var_names: Optional[Dict[int, str]] = None
        if actions is not None:
            self.split = None
            self.children = {}
        else:
            self.split = _JsonSplit(expr)
            # dtControl convention: 0 = True (solid), 1 = False (dotted)
            self.children = {0: true_branch, 1: false_branch}

    def is_leaf(self) -> bool:
        return self.actual_label is not None


def load_tree_from_json(path: str) -> _JsonTreeNode:
    """Loads a custom decision tree from a JSON file (supports optional 'variables' and 'tree' wrapper)."""
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    root_data = data["tree"] if (isinstance(data, dict) and "tree" in data) else data

    def parse(node: Any, loc: str = "root") -> _JsonTreeNode:
        if isinstance(node, (int, float, str)):
            return _JsonTreeNode(actions=str(node).removeprefix("act"))
        if isinstance(node, list):
            if not node:
                raise ValueError(f"Empty action list at '{loc}'")
            toks = [str(x).removeprefix("act") for x in node]
            return _JsonTreeNode(actions=toks[0] if len(toks) == 1 else toks)
        if isinstance(node, dict):
            if "actions" in node or "leaf" in node:
                return parse(node.get("actions", node.get("leaf")), loc)
            missing = [k for k in ("split", "true", "false") if k not in node]
            if missing:
                raise ValueError(f"Node at '{loc}' is missing required keys: {missing}")
            return _JsonTreeNode(
                expr=str(node["split"]),
                true_branch=parse(node["true"], f"{loc}.true"),
                false_branch=parse(node["false"], f"{loc}.false"),
            )
        raise ValueError(f"Unsupported node at '{loc}': {type(node).__name__}")

    root_node = parse(root_data)
    if isinstance(data, dict) and isinstance(data.get("variables"), dict):
        parsed_vars: Dict[int, str] = {}
        for k, v in data["variables"].items():
            m = re.match(r"^x\[(\d+)\]$", str(k).strip())
            if m:
                parsed_vars[int(m.group(1))] = str(v)
            elif str(k).isdigit():
                parsed_vars[int(k)] = str(v)
        root_node.var_names = parsed_vars
    return root_node


def _parse_action_list(raw_label: str) -> List[str]:
    try:
        val = ast.literal_eval(raw_label)
        if isinstance(val, (list, tuple, set)):
            return [str(x) for x in val]
    except (ValueError, SyntaxError):
        pass
    return [raw_label.removeprefix("act")]


def render_dot_to_pdf(dot_path: str, pdf_path: Optional[str] = None) -> str:
    """Compiles a .dot file into a vector PDF using Graphviz."""
    out_pdf = pdf_path or str(Path(dot_path).with_suffix(".pdf"))
    subprocess.run(["dot", "-Tpdf", dot_path, "-o", out_pdf], check=True)
    return out_pdf
