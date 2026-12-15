### Step 0: Initial State (Before `dt2dd` Starts)

* **Action:** Load the 17-node Decision Tree (`0`–`16`). Initialize an empty `TDD` (`tdd.root = None`, `node_store = {}`, `template_store = {}`, `next_id = 0`).



```dot
digraph G {
  bgcolor="transparent";
  ranksep=0.45;
  nodesep=0.35;
  node [fontname="Helvetica", fontsize=12, penwidth=1.2];
  edge [fontname="Helvetica", fontsize=10, color="#1E293B", penwidth=1.2];

  subgraph cluster_dt {
    label="Input DT (Read-Only)";
    style="rounded,dashed";
    color="#94A3B8";
    __dt_entry__ [shape=point, width=0.01, height=0.01, style=invis];
    __dt_entry__ -> dt_0 [arrowsize=0.8];
    dt_0 [label=<0: <I>x</I><SUB>0</SUB> &le; 0.5>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dt_1 [label=<1: <I>x</I><SUB>1</SUB> &le; 20>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dt_2 [label=<2: <I>x</I><SUB>1</SUB> &le; 80>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dt_3 [label=<3: {pause}>, shape=none, margin=0.04];
    dt_4 [label=<4: {trickle}>, shape=none, margin=0.04];
    dt_2 -> dt_3 [style=dotted];
    dt_2 -> dt_4 [style=solid];
    dt_5 [label=<5: <I>x</I><SUB>2</SUB> &le; 45>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dt_6 [label=<6: {pause}>, shape=none, margin=0.04];
    dt_7 [label=<7: {trickle}>, shape=none, margin=0.04];
    dt_5 -> dt_6 [style=dotted];
    dt_5 -> dt_7 [style=solid];
    dt_1 -> dt_2 [style=dotted];
    dt_1 -> dt_5 [style=solid];
    dt_8 [label=<8: <I>x</I><SUB>1</SUB> &le; 20>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dt_9 [label=<9: <I>x</I><SUB>1</SUB> &le; 80>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dt_10 [label=<10: <I>x</I><SUB>2</SUB> &le; 45>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dt_11 [label=<11: {trickle}>, shape=none, margin=0.04];
    dt_12 [label=<12: {trickle}>, shape=none, margin=0.04];
    dt_10 -> dt_11 [style=dotted];
    dt_10 -> dt_12 [style=solid];
    dt_13 [label=<13: {fast}>, shape=none, margin=0.04];
    dt_9 -> dt_10 [style=dotted];
    dt_9 -> dt_13 [style=solid];
    dt_14 [label=<14: <I>x</I><SUB>2</SUB> &le; 45>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dt_15 [label=<15: {trickle}>, shape=none, margin=0.04];
    dt_16 [label=<16: {fast}>, shape=none, margin=0.04];
    dt_14 -> dt_15 [style=dotted];
    dt_14 -> dt_16 [style=solid];
    dt_8 -> dt_9 [style=dotted];
    dt_8 -> dt_14 [style=solid];
    dt_0 -> dt_1 [style=dotted];
    dt_0 -> dt_8 [style=solid];
  }

  subgraph cluster_dd {
    label="TDD State (node_store = empty)";
    style="rounded,dashed";
    color="#94A3B8";
    dd_empty [label="(empty)", shape=none, fontcolor="#64748B"];
  }
}

```

---

### Phase 1: Bottom-Up Post-Order Reduction (`dt2dd`)

#### Step 1: Visit DT Leaf `3` (`{pause}`) — Cache Miss $\to$ Create `DD 0`

* **Traversal:** Descend `0` (`dotted`) $\to$ `1` (`dotted`) $\to$ `2` (`dotted`) $\to$ leaf `3` (`['pause']`).


* **Cache Check (`find_or_add("['pause']", {})`):** `node_store` is empty (**Miss**) $\to$ allocate **`DD 0`** (`['pause']`), `next_id = 1`.



```dot
digraph G {
  bgcolor="transparent";
  ranksep=0.45;
  nodesep=0.35;
  node [fontname="Helvetica", fontsize=12, penwidth=1.2];
  edge [fontname="Helvetica", fontsize=10, color="#1E293B", penwidth=1.2];

  subgraph cluster_dt {
    label="Input DT (Cursor at 3)";
    style="rounded,dashed";
    color="#94A3B8";
    __dt_entry__ [shape=point, width=0.01, height=0.01, style=invis];
    __dt_entry__ -> dt_0 [arrowsize=0.8];
    dt_0 [label=<0: <I>x</I><SUB>0</SUB> &le; 0.5>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dt_1 [label=<1: <I>x</I><SUB>1</SUB> &le; 20>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dt_2 [label=<2: <I>x</I><SUB>1</SUB> &le; 80>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dt_3 [label=<3: {pause}>, shape=box, style="rounded,filled", fillcolor="#FEF3C7", color="#D97706", penwidth=2.0];
    dt_4 [label=<4: {trickle}>, shape=none, margin=0.04];
    dt_2 -> dt_3 [style=dotted];
    dt_2 -> dt_4 [style=solid];
    dt_5 [label=<5: <I>x</I><SUB>2</SUB> &le; 45>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dt_6 [label=<6: {pause}>, shape=none, margin=0.04];
    dt_7 [label=<7: {trickle}>, shape=none, margin=0.04];
    dt_5 -> dt_6 [style=dotted];
    dt_5 -> dt_7 [style=solid];
    dt_1 -> dt_2 [style=dotted];
    dt_1 -> dt_5 [style=solid];
    dt_8 [label=<8: <I>x</I><SUB>1</SUB> &le; 20>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dt_9 [label=<9: <I>x</I><SUB>1</SUB> &le; 80>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dt_10 [label=<10: <I>x</I><SUB>2</SUB> &le; 45>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dt_11 [label=<11: {trickle}>, shape=none, margin=0.04];
    dt_12 [label=<12: {trickle}>, shape=none, margin=0.04];
    dt_10 -> dt_11 [style=dotted];
    dt_10 -> dt_12 [style=solid];
    dt_13 [label=<13: {fast}>, shape=none, margin=0.04];
    dt_9 -> dt_10 [style=dotted];
    dt_9 -> dt_13 [style=solid];
    dt_14 [label=<14: <I>x</I><SUB>2</SUB> &le; 45>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dt_15 [label=<15: {trickle}>, shape=none, margin=0.04];
    dt_16 [label=<16: {fast}>, shape=none, margin=0.04];
    dt_14 -> dt_15 [style=dotted];
    dt_14 -> dt_16 [style=solid];
    dt_8 -> dt_9 [style=dotted];
    dt_8 -> dt_14 [style=solid];
    dt_0 -> dt_1 [style=dotted];
    dt_0 -> dt_8 [style=solid];
  }

  subgraph cluster_dd {
    label="TDD State (node_store: {0})";
    style="rounded,dashed";
    color="#94A3B8";
    dd_0 [label=<0: {pause}>, shape=box, style="rounded,filled", fillcolor="#FEF3C7", color="#D97706"];
  }
}

```

---

#### Step 2: Visit DT Leaf `4` (`{trickle}`) — Cache Miss $\to$ Create `DD 1`

* **Traversal:** Return to `2`, visit `solid` (`true`) leaf `4` (`['trickle']`).


* **Cache Check (`find_or_add("['trickle']", {})`):** Only `DD 0` (`['pause']`) exists (**Miss**) $\to$ allocate **`DD 1`** (`['trickle']`), `next_id = 2`.



```dot
digraph G {
  bgcolor="transparent";
  ranksep=0.45;
  nodesep=0.35;
  node [fontname="Helvetica", fontsize=12, penwidth=1.2];
  edge [fontname="Helvetica", fontsize=10, color="#1E293B", penwidth=1.2];

  subgraph cluster_dt {
    label="Input DT (Cursor at 4)";
    style="rounded,dashed";
    color="#94A3B8";
    __dt_entry__ [shape=point, width=0.01, height=0.01, style=invis];
    __dt_entry__ -> dt_0 [arrowsize=0.8];
    dt_0 [label=<0: <I>x</I><SUB>0</SUB> &le; 0.5>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dt_1 [label=<1: <I>x</I><SUB>1</SUB> &le; 20>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dt_2 [label=<2: <I>x</I><SUB>1</SUB> &le; 80>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dt_3 [label=<3: {pause}>, shape=none, margin=0.04, fontcolor="#64748B"];
    dt_4 [label=<4: {trickle}>, shape=box, style="rounded,filled", fillcolor="#FEF3C7", color="#D97706", penwidth=2.0];
    dt_2 -> dt_3 [style=dotted];
    dt_2 -> dt_4 [style=solid];
    dt_5 [label=<5: <I>x</I><SUB>2</SUB> &le; 45>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dt_6 [label=<6: {pause}>, shape=none, margin=0.04];
    dt_7 [label=<7: {trickle}>, shape=none, margin=0.04];
    dt_5 -> dt_6 [style=dotted];
    dt_5 -> dt_7 [style=solid];
    dt_1 -> dt_2 [style=dotted];
    dt_1 -> dt_5 [style=solid];
    dt_8 [label=<8: <I>x</I><SUB>1</SUB> &le; 20>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dt_9 [label=<9: <I>x</I><SUB>1</SUB> &le; 80>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dt_10 [label=<10: <I>x</I><SUB>2</SUB> &le; 45>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dt_11 [label=<11: {trickle}>, shape=none, margin=0.04];
    dt_12 [label=<12: {trickle}>, shape=none, margin=0.04];
    dt_10 -> dt_11 [style=dotted];
    dt_10 -> dt_12 [style=solid];
    dt_13 [label=<13: {fast}>, shape=none, margin=0.04];
    dt_9 -> dt_10 [style=dotted];
    dt_9 -> dt_13 [style=solid];
    dt_14 [label=<14: <I>x</I><SUB>2</SUB> &le; 45>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dt_15 [label=<15: {trickle}>, shape=none, margin=0.04];
    dt_16 [label=<16: {fast}>, shape=none, margin=0.04];
    dt_14 -> dt_15 [style=dotted];
    dt_14 -> dt_16 [style=solid];
    dt_8 -> dt_9 [style=dotted];
    dt_8 -> dt_14 [style=solid];
    dt_0 -> dt_1 [style=dotted];
    dt_0 -> dt_8 [style=solid];
  }

  subgraph cluster_dd {
    label="TDD State (node_store: {0, 1})";
    style="rounded,dashed";
    color="#94A3B8";
    dd_0 [label=<0: {pause}>, shape=none, margin=0.04];
    dd_1 [label=<1: {trickle}>, shape=box, style="rounded,filled", fillcolor="#FEF3C7", color="#D97706"];
  }
}

```

---

#### Step 3: Process DT Split `2` (`x_1 <= 80`) — Cache Miss $\to$ Create `DD 2`

* **Traversal:** Both children of `2` returned (`n0 = DD 0`, `n1 = DD 1`).


* **Cache Check (`find_or_add("x[1] <= 80.0", {0: DD 0, 1: DD 1})`):** Not in `node_store` (**Miss**), and `len({DD 0, DD 1}) == 2` (essential) $\to$ allocate **`DD 2`**, `next_id = 3`.



```dot
digraph G {
  bgcolor="transparent";
  ranksep=0.45;
  nodesep=0.35;
  node [fontname="Helvetica", fontsize=12, penwidth=1.2];
  edge [fontname="Helvetica", fontsize=10, color="#1E293B", penwidth=1.2];

  subgraph cluster_dt {
    label="Input DT (Cursor at 2)";
    style="rounded,dashed";
    color="#94A3B8";
    __dt_entry__ [shape=point, width=0.01, height=0.01, style=invis];
    __dt_entry__ -> dt_0 [arrowsize=0.8];
    dt_0 [label=<0: <I>x</I><SUB>0</SUB> &le; 0.5>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dt_1 [label=<1: <I>x</I><SUB>1</SUB> &le; 20>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dt_2 [label=<2: <I>x</I><SUB>1</SUB> &le; 80>, shape=box, style="rounded,filled", fillcolor="#FEF3C7", color="#D97706", penwidth=2.0];
    dt_3 [label=<3: {pause}>, shape=none, margin=0.04, fontcolor="#64748B"];
    dt_4 [label=<4: {trickle}>, shape=none, margin=0.04, fontcolor="#64748B"];
    dt_2 -> dt_3 [style=dotted];
    dt_2 -> dt_4 [style=solid];
    dt_5 [label=<5: <I>x</I><SUB>2</SUB> &le; 45>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dt_6 [label=<6: {pause}>, shape=none, margin=0.04];
    dt_7 [label=<7: {trickle}>, shape=none, margin=0.04];
    dt_5 -> dt_6 [style=dotted];
    dt_5 -> dt_7 [style=solid];
    dt_1 -> dt_2 [style=dotted];
    dt_1 -> dt_5 [style=solid];
    dt_8 [label=<8: <I>x</I><SUB>1</SUB> &le; 20>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dt_9 [label=<9: <I>x</I><SUB>1</SUB> &le; 80>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dt_10 [label=<10: <I>x</I><SUB>2</SUB> &le; 45>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dt_11 [label=<11: {trickle}>, shape=none, margin=0.04];
    dt_12 [label=<12: {trickle}>, shape=none, margin=0.04];
    dt_10 -> dt_11 [style=dotted];
    dt_10 -> dt_12 [style=solid];
    dt_13 [label=<13: {fast}>, shape=none, margin=0.04];
    dt_9 -> dt_10 [style=dotted];
    dt_9 -> dt_13 [style=solid];
    dt_14 [label=<14: <I>x</I><SUB>2</SUB> &le; 45>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dt_15 [label=<15: {trickle}>, shape=none, margin=0.04];
    dt_16 [label=<16: {fast}>, shape=none, margin=0.04];
    dt_14 -> dt_15 [style=dotted];
    dt_14 -> dt_16 [style=solid];
    dt_8 -> dt_9 [style=dotted];
    dt_8 -> dt_14 [style=solid];
    dt_0 -> dt_1 [style=dotted];
    dt_0 -> dt_8 [style=solid];
  }

  subgraph cluster_dd {
    label="TDD State (node_store: {0..2})";
    style="rounded,dashed";
    color="#94A3B8";
    dd_2 [label=<2: <I>x</I><SUB>1</SUB> &le; 80>, shape=box, style="rounded,filled", fillcolor="#FEF3C7", color="#D97706"];
    dd_0 [label=<0: {pause}>, shape=none, margin=0.04];
    dd_1 [label=<1: {trickle}>, shape=none, margin=0.04];
    dd_2 -> dd_0 [style=dotted];
    dd_2 -> dd_1 [style=solid];
  }
}

```

---

#### Step 4: Visit DT Leaf `6` (`{pause}`) — Cache HIT $\to$ Reuse `DD 0`

* **Traversal:** Return to `1`, descend `solid` (`true`) $\to$ `5` (`dotted`) $\to$ leaf `6` (`['pause']`).


* **Cache Check (`find_or_add("['pause']", {})`):** **Cache HIT!** `DD 0` already matches $\to$ return **`DD 0`**, `next_id` stays `3`.



```dot
digraph G {
  bgcolor="transparent";
  ranksep=0.45;
  nodesep=0.35;
  node [fontname="Helvetica", fontsize=12, penwidth=1.2];
  edge [fontname="Helvetica", fontsize=10, color="#1E293B", penwidth=1.2];

  subgraph cluster_dt {
    label="Input DT (Cursor at 6 — Cache Hit)";
    style="rounded,dashed";
    color="#94A3B8";
    __dt_entry__ [shape=point, width=0.01, height=0.01, style=invis];
    __dt_entry__ -> dt_0 [arrowsize=0.8];
    dt_0 [label=<0: <I>x</I><SUB>0</SUB> &le; 0.5>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dt_1 [label=<1: <I>x</I><SUB>1</SUB> &le; 20>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dt_2 [label=<2: <I>x</I><SUB>1</SUB> &le; 80>, shape=box, style="rounded,filled", fillcolor="#F1F5F9", color="#64748B"];
    dt_3 [label=<3: {pause}>, shape=none, margin=0.04, fontcolor="#64748B"];
    dt_4 [label=<4: {trickle}>, shape=none, margin=0.04, fontcolor="#64748B"];
    dt_2 -> dt_3 [style=dotted];
    dt_2 -> dt_4 [style=solid];
    dt_5 [label=<5: <I>x</I><SUB>2</SUB> &le; 45>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dt_6 [label=<6: {pause}>, shape=box, style="rounded,filled", fillcolor="#FEF3C7", color="#D97706", penwidth=2.0];
    dt_7 [label=<7: {trickle}>, shape=none, margin=0.04];
    dt_5 -> dt_6 [style=dotted];
    dt_5 -> dt_7 [style=solid];
    dt_1 -> dt_2 [style=dotted];
    dt_1 -> dt_5 [style=solid];
    dt_8 [label=<8: <I>x</I><SUB>1</SUB> &le; 20>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dt_9 [label=<9: <I>x</I><SUB>1</SUB> &le; 80>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dt_10 [label=<10: <I>x</I><SUB>2</SUB> &le; 45>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dt_11 [label=<11: {trickle}>, shape=none, margin=0.04];
    dt_12 [label=<12: {trickle}>, shape=none, margin=0.04];
    dt_10 -> dt_11 [style=dotted];
    dt_10 -> dt_12 [style=solid];
    dt_13 [label=<13: {fast}>, shape=none, margin=0.04];
    dt_9 -> dt_10 [style=dotted];
    dt_9 -> dt_13 [style=solid];
    dt_14 [label=<14: <I>x</I><SUB>2</SUB> &le; 45>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dt_15 [label=<15: {trickle}>, shape=none, margin=0.04];
    dt_16 [label=<16: {fast}>, shape=none, margin=0.04];
    dt_14 -> dt_15 [style=dotted];
    dt_14 -> dt_16 [style=solid];
    dt_8 -> dt_9 [style=dotted];
    dt_8 -> dt_14 [style=solid];
    dt_0 -> dt_1 [style=dotted];
    dt_0 -> dt_8 [style=solid];
  }

  subgraph cluster_dd {
    label="TDD State (node_store: {0..2} — Hit DD 0)";
    style="rounded,dashed";
    color="#94A3B8";
    dd_2 [label=<2: <I>x</I><SUB>1</SUB> &le; 80>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dd_0 [label=<0: {pause}>, shape=box, style="rounded,filled", fillcolor="#DCFCE7", color="#16A34A"];
    dd_1 [label=<1: {trickle}>, shape=none, margin=0.04];
    dd_2 -> dd_0 [style=dotted];
    dd_2 -> dd_1 [style=solid];
  }
}

```

---

#### Step 5: Visit DT Leaf `7` (`{trickle}`) — Cache HIT $\to$ Reuse `DD 1`

* **Traversal:** Return to `5`, visit `solid` (`true`) leaf `7` (`['trickle']`).


* **Cache Check (`find_or_add("['trickle']", {})`):** **Cache HIT!** `DD 1` already matches $\to$ return **`DD 1`**, `next_id` stays `3`.



```dot
digraph G {
  bgcolor="transparent";
  ranksep=0.45;
  nodesep=0.35;
  node [fontname="Helvetica", fontsize=12, penwidth=1.2];
  edge [fontname="Helvetica", fontsize=10, color="#1E293B", penwidth=1.2];

  subgraph cluster_dt {
    label="Input DT (Cursor at 7 — Cache Hit)";
    style="rounded,dashed";
    color="#94A3B8";
    __dt_entry__ [shape=point, width=0.01, height=0.01, style=invis];
    __dt_entry__ -> dt_0 [arrowsize=0.8];
    dt_0 [label=<0: <I>x</I><SUB>0</SUB> &le; 0.5>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dt_1 [label=<1: <I>x</I><SUB>1</SUB> &le; 20>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dt_2 [label=<2: <I>x</I><SUB>1</SUB> &le; 80>, shape=box, style="rounded,filled", fillcolor="#F1F5F9", color="#64748B"];
    dt_3 [label=<3: {pause}>, shape=none, margin=0.04, fontcolor="#64748B"];
    dt_4 [label=<4: {trickle}>, shape=none, margin=0.04, fontcolor="#64748B"];
    dt_2 -> dt_3 [style=dotted];
    dt_2 -> dt_4 [style=solid];
    dt_5 [label=<5: <I>x</I><SUB>2</SUB> &le; 45>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dt_6 [label=<6: {pause}>, shape=none, margin=0.04, fontcolor="#64748B"];
    dt_7 [label=<7: {trickle}>, shape=box, style="rounded,filled", fillcolor="#FEF3C7", color="#D97706", penwidth=2.0];
    dt_5 -> dt_6 [style=dotted];
    dt_5 -> dt_7 [style=solid];
    dt_1 -> dt_2 [style=dotted];
    dt_1 -> dt_5 [style=solid];
    dt_8 [label=<8: <I>x</I><SUB>1</SUB> &le; 20>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dt_9 [label=<9: <I>x</I><SUB>1</SUB> &le; 80>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dt_10 [label=<10: <I>x</I><SUB>2</SUB> &le; 45>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dt_11 [label=<11: {trickle}>, shape=none, margin=0.04];
    dt_12 [label=<12: {trickle}>, shape=none, margin=0.04];
    dt_10 -> dt_11 [style=dotted];
    dt_10 -> dt_12 [style=solid];
    dt_13 [label=<13: {fast}>, shape=none, margin=0.04];
    dt_9 -> dt_10 [style=dotted];
    dt_9 -> dt_13 [style=solid];
    dt_14 [label=<14: <I>x</I><SUB>2</SUB> &le; 45>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dt_15 [label=<15: {trickle}>, shape=none, margin=0.04];
    dt_16 [label=<16: {fast}>, shape=none, margin=0.04];
    dt_14 -> dt_15 [style=dotted];
    dt_14 -> dt_16 [style=solid];
    dt_8 -> dt_9 [style=dotted];
    dt_8 -> dt_14 [style=solid];
    dt_0 -> dt_1 [style=dotted];
    dt_0 -> dt_8 [style=solid];
  }

  subgraph cluster_dd {
    label="TDD State (node_store: {0..2} — Hit DD 1)";
    style="rounded,dashed";
    color="#94A3B8";
    dd_2 [label=<2: <I>x</I><SUB>1</SUB> &le; 80>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dd_0 [label=<0: {pause}>, shape=none, margin=0.04];
    dd_1 [label=<1: {trickle}>, shape=box, style="rounded,filled", fillcolor="#DCFCE7", color="#16A34A"];
    dd_2 -> dd_0 [style=dotted];
    dd_2 -> dd_1 [style=solid];
  }
}

```

---

#### Step 6: Process DT Split `5` (`x_2 <= 45`) — Cache Miss $\to$ Create `DD 3`

* **Traversal:** Both children of `5` returned (`n0 = DD 0`, `n1 = DD 1`).


* **Cache Check (`find_or_add("x[2] <= 45.0", {0: DD 0, 1: DD 1})`):** Label differs from `DD 2` (**Miss**), 2 distinct children $\to$ allocate **`DD 3`**, `next_id = 4`.



```dot
digraph G {
  bgcolor="transparent";
  ranksep=0.45;
  nodesep=0.35;
  node [fontname="Helvetica", fontsize=12, penwidth=1.2];
  edge [fontname="Helvetica", fontsize=10, color="#1E293B", penwidth=1.2];

  subgraph cluster_dt {
    label="Input DT (Cursor at 5)";
    style="rounded,dashed";
    color="#94A3B8";
    __dt_entry__ [shape=point, width=0.01, height=0.01, style=invis];
    __dt_entry__ -> dt_0 [arrowsize=0.8];
    dt_0 [label=<0: <I>x</I><SUB>0</SUB> &le; 0.5>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dt_1 [label=<1: <I>x</I><SUB>1</SUB> &le; 20>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dt_2 [label=<2: <I>x</I><SUB>1</SUB> &le; 80>, shape=box, style="rounded,filled", fillcolor="#F1F5F9", color="#64748B"];
    dt_3 [label=<3: {pause}>, shape=none, margin=0.04, fontcolor="#64748B"];
    dt_4 [label=<4: {trickle}>, shape=none, margin=0.04, fontcolor="#64748B"];
    dt_2 -> dt_3 [style=dotted];
    dt_2 -> dt_4 [style=solid];
    dt_5 [label=<5: <I>x</I><SUB>2</SUB> &le; 45>, shape=box, style="rounded,filled", fillcolor="#FEF3C7", color="#D97706", penwidth=2.0];
    dt_6 [label=<6: {pause}>, shape=none, margin=0.04, fontcolor="#64748B"];
    dt_7 [label=<7: {trickle}>, shape=none, margin=0.04, fontcolor="#64748B"];
    dt_5 -> dt_6 [style=dotted];
    dt_5 -> dt_7 [style=solid];
    dt_1 -> dt_2 [style=dotted];
    dt_1 -> dt_5 [style=solid];
    dt_8 [label=<8: <I>x</I><SUB>1</SUB> &le; 20>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dt_9 [label=<9: <I>x</I><SUB>1</SUB> &le; 80>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dt_10 [label=<10: <I>x</I><SUB>2</SUB> &le; 45>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dt_11 [label=<11: {trickle}>, shape=none, margin=0.04];
    dt_12 [label=<12: {trickle}>, shape=none, margin=0.04];
    dt_10 -> dt_11 [style=dotted];
    dt_10 -> dt_12 [style=solid];
    dt_13 [label=<13: {fast}>, shape=none, margin=0.04];
    dt_9 -> dt_10 [style=dotted];
    dt_9 -> dt_13 [style=solid];
    dt_14 [label=<14: <I>x</I><SUB>2</SUB> &le; 45>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dt_15 [label=<15: {trickle}>, shape=none, margin=0.04];
    dt_16 [label=<16: {fast}>, shape=none, margin=0.04];
    dt_14 -> dt_15 [style=dotted];
    dt_14 -> dt_16 [style=solid];
    dt_8 -> dt_9 [style=dotted];
    dt_8 -> dt_14 [style=solid];
    dt_0 -> dt_1 [style=dotted];
    dt_0 -> dt_8 [style=solid];
  }

  subgraph cluster_dd {
    label="TDD State (node_store: {0..3})";
    style="rounded,dashed";
    color="#94A3B8";
    dd_2 [label=<2: <I>x</I><SUB>1</SUB> &le; 80>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dd_3 [label=<3: <I>x</I><SUB>2</SUB> &le; 45>, shape=box, style="rounded,filled", fillcolor="#FEF3C7", color="#D97706"];
    dd_0 [label=<0: {pause}>, shape=none, margin=0.04];
    dd_1 [label=<1: {trickle}>, shape=none, margin=0.04];
    dd_2 -> dd_0 [style=dotted];
    dd_2 -> dd_1 [style=solid];
    dd_3 -> dd_0 [style=dotted];
    dd_3 -> dd_1 [style=solid];
  }
}

```

---

#### Step 7: Process DT Split `1` (`x_1 <= 20`) — Cache Miss $\to$ Create `DD 4`

* **Traversal:** Both children of `1` returned (`n0 = DD 2`, `n1 = DD 3`).


* **Cache Check (`find_or_add("x[1] <= 20.0", {0: DD 2, 1: DD 3})`):** Not in `node_store` (**Miss**), 2 distinct children $\to$ allocate **`DD 4`**, `next_id = 5`. (Left/`false` branch of root `0` is now complete.)



```dot
digraph G {
  bgcolor="transparent";
  ranksep=0.45;
  nodesep=0.35;
  node [fontname="Helvetica", fontsize=12, penwidth=1.2];
  edge [fontname="Helvetica", fontsize=10, color="#1E293B", penwidth=1.2];

  subgraph cluster_dt {
    label="Input DT (Cursor at 1)";
    style="rounded,dashed";
    color="#94A3B8";
    __dt_entry__ [shape=point, width=0.01, height=0.01, style=invis];
    __dt_entry__ -> dt_0 [arrowsize=0.8];
    dt_0 [label=<0: <I>x</I><SUB>0</SUB> &le; 0.5>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dt_1 [label=<1: <I>x</I><SUB>1</SUB> &le; 20>, shape=box, style="rounded,filled", fillcolor="#FEF3C7", color="#D97706", penwidth=2.0];
    dt_2 [label=<2: <I>x</I><SUB>1</SUB> &le; 80>, shape=box, style="rounded,filled", fillcolor="#F1F5F9", color="#64748B"];
    dt_3 [label=<3: {pause}>, shape=none, margin=0.04, fontcolor="#64748B"];
    dt_4 [label=<4: {trickle}>, shape=none, margin=0.04, fontcolor="#64748B"];
    dt_2 -> dt_3 [style=dotted];
    dt_2 -> dt_4 [style=solid];
    dt_5 [label=<5: <I>x</I><SUB>2</SUB> &le; 45>, shape=box, style="rounded,filled", fillcolor="#F1F5F9", color="#64748B"];
    dt_6 [label=<6: {pause}>, shape=none, margin=0.04, fontcolor="#64748B"];
    dt_7 [label=<7: {trickle}>, shape=none, margin=0.04, fontcolor="#64748B"];
    dt_5 -> dt_6 [style=dotted];
    dt_5 -> dt_7 [style=solid];
    dt_1 -> dt_2 [style=dotted];
    dt_1 -> dt_5 [style=solid];
    dt_8 [label=<8: <I>x</I><SUB>1</SUB> &le; 20>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dt_9 [label=<9: <I>x</I><SUB>1</SUB> &le; 80>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dt_10 [label=<10: <I>x</I><SUB>2</SUB> &le; 45>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dt_11 [label=<11: {trickle}>, shape=none, margin=0.04];
    dt_12 [label=<12: {trickle}>, shape=none, margin=0.04];
    dt_10 -> dt_11 [style=dotted];
    dt_10 -> dt_12 [style=solid];
    dt_13 [label=<13: {fast}>, shape=none, margin=0.04];
    dt_9 -> dt_10 [style=dotted];
    dt_9 -> dt_13 [style=solid];
    dt_14 [label=<14: <I>x</I><SUB>2</SUB> &le; 45>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dt_15 [label=<15: {trickle}>, shape=none, margin=0.04];
    dt_16 [label=<16: {fast}>, shape=none, margin=0.04];
    dt_14 -> dt_15 [style=dotted];
    dt_14 -> dt_16 [style=solid];
    dt_8 -> dt_9 [style=dotted];
    dt_8 -> dt_14 [style=solid];
    dt_0 -> dt_1 [style=dotted];
    dt_0 -> dt_8 [style=solid];
  }

  subgraph cluster_dd {
    label="TDD State (node_store: {0..4})";
    style="rounded,dashed";
    color="#94A3B8";
    dd_4 [label=<4: <I>x</I><SUB>1</SUB> &le; 20>, shape=box, style="rounded,filled", fillcolor="#FEF3C7", color="#D97706"];
    dd_2 [label=<2: <I>x</I><SUB>1</SUB> &le; 80>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dd_3 [label=<3: <I>x</I><SUB>2</SUB> &le; 45>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dd_0 [label=<0: {pause}>, shape=none, margin=0.04];
    dd_1 [label=<1: {trickle}>, shape=none, margin=0.04];
    dd_4 -> dd_2 [style=dotted];
    dd_4 -> dd_3 [style=solid];
    dd_2 -> dd_0 [style=dotted];
    dd_2 -> dd_1 [style=solid];
    dd_3 -> dd_0 [style=dotted];
    dd_3 -> dd_1 [style=solid];
  }
}

```

---

#### Step 8: Visit DT Leaf `11` (`{trickle}`) — Cache HIT $\to$ Reuse `DD 1`

* **Traversal:** Return to root `0`, descend `solid` (`true`) $\to$ `8` (`dotted`) $\to$ `9` (`dotted`) $\to$ `10` (`dotted`) $\to$ leaf `11` (`['trickle']`).


* **Cache Check (`find_or_add("['trickle']", {})`):** **Cache HIT!** Reuses **`DD 1`**, `next_id` stays `5`.



```dot
digraph G {
  bgcolor="transparent";
  ranksep=0.45;
  nodesep=0.35;
  node [fontname="Helvetica", fontsize=12, penwidth=1.2];
  edge [fontname="Helvetica", fontsize=10, color="#1E293B", penwidth=1.2];

  subgraph cluster_dt {
    label="Input DT (Cursor at 11 — Cache Hit)";
    style="rounded,dashed";
    color="#94A3B8";
    __dt_entry__ [shape=point, width=0.01, height=0.01, style=invis];
    __dt_entry__ -> dt_0 [arrowsize=0.8];
    dt_0 [label=<0: <I>x</I><SUB>0</SUB> &le; 0.5>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dt_1 [label=<1: <I>x</I><SUB>1</SUB> &le; 20>, shape=box, style="rounded,filled", fillcolor="#F1F5F9", color="#64748B"];
    dt_2 [label=<2: <I>x</I><SUB>1</SUB> &le; 80>, shape=box, style="rounded,filled", fillcolor="#F1F5F9", color="#64748B"];
    dt_3 [label=<3: {pause}>, shape=none, margin=0.04, fontcolor="#64748B"];
    dt_4 [label=<4: {trickle}>, shape=none, margin=0.04, fontcolor="#64748B"];
    dt_2 -> dt_3 [style=dotted];
    dt_2 -> dt_4 [style=solid];
    dt_5 [label=<5: <I>x</I><SUB>2</SUB> &le; 45>, shape=box, style="rounded,filled", fillcolor="#F1F5F9", color="#64748B"];
    dt_6 [label=<6: {pause}>, shape=none, margin=0.04, fontcolor="#64748B"];
    dt_7 [label=<7: {trickle}>, shape=none, margin=0.04, fontcolor="#64748B"];
    dt_5 -> dt_6 [style=dotted];
    dt_5 -> dt_7 [style=solid];
    dt_1 -> dt_2 [style=dotted];
    dt_1 -> dt_5 [style=solid];
    dt_8 [label=<8: <I>x</I><SUB>1</SUB> &le; 20>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dt_9 [label=<9: <I>x</I><SUB>1</SUB> &le; 80>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dt_10 [label=<10: <I>x</I><SUB>2</SUB> &le; 45>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dt_11 [label=<11: {trickle}>, shape=box, style="rounded,filled", fillcolor="#FEF3C7", color="#D97706", penwidth=2.0];
    dt_12 [label=<12: {trickle}>, shape=none, margin=0.04];
    dt_10 -> dt_11 [style=dotted];
    dt_10 -> dt_12 [style=solid];
    dt_13 [label=<13: {fast}>, shape=none, margin=0.04];
    dt_9 -> dt_10 [style=dotted];
    dt_9 -> dt_13 [style=solid];
    dt_14 [label=<14: <I>x</I><SUB>2</SUB> &le; 45>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dt_15 [label=<15: {trickle}>, shape=none, margin=0.04];
    dt_16 [label=<16: {fast}>, shape=none, margin=0.04];
    dt_14 -> dt_15 [style=dotted];
    dt_14 -> dt_16 [style=solid];
    dt_8 -> dt_9 [style=dotted];
    dt_8 -> dt_14 [style=solid];
    dt_0 -> dt_1 [style=dotted];
    dt_0 -> dt_8 [style=solid];
  }

  subgraph cluster_dd {
    label="TDD State (node_store: {0..4} — Hit DD 1)";
    style="rounded,dashed";
    color="#94A3B8";
    dd_4 [label=<4: <I>x</I><SUB>1</SUB> &le; 20>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dd_2 [label=<2: <I>x</I><SUB>1</SUB> &le; 80>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dd_3 [label=<3: <I>x</I><SUB>2</SUB> &le; 45>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dd_0 [label=<0: {pause}>, shape=none, margin=0.04];
    dd_1 [label=<1: {trickle}>, shape=box, style="rounded,filled", fillcolor="#DCFCE7", color="#16A34A"];
    dd_4 -> dd_2 [style=dotted];
    dd_4 -> dd_3 [style=solid];
    dd_2 -> dd_0 [style=dotted];
    dd_2 -> dd_1 [style=solid];
    dd_3 -> dd_0 [style=dotted];
    dd_3 -> dd_1 [style=solid];
  }
}

```

---

#### Step 9: Visit DT Leaf `12` (`{trickle}`) — Cache HIT $\to$ Reuse `DD 1`

* **Traversal:** Return to `10`, visit `solid` (`true`) leaf `12` (`['trickle']`).


* **Cache Check (`find_or_add("['trickle']", {})`):** **Cache HIT!** Reuses **`DD 1`**, `next_id` stays `5`.



```dot
digraph G {
  bgcolor="transparent";
  ranksep=0.45;
  nodesep=0.35;
  node [fontname="Helvetica", fontsize=12, penwidth=1.2];
  edge [fontname="Helvetica", fontsize=10, color="#1E293B", penwidth=1.2];

  subgraph cluster_dt {
    label="Input DT (Cursor at 12 — Cache Hit)";
    style="rounded,dashed";
    color="#94A3B8";
    __dt_entry__ [shape=point, width=0.01, height=0.01, style=invis];
    __dt_entry__ -> dt_0 [arrowsize=0.8];
    dt_0 [label=<0: <I>x</I><SUB>0</SUB> &le; 0.5>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dt_1 [label=<1: <I>x</I><SUB>1</SUB> &le; 20>, shape=box, style="rounded,filled", fillcolor="#F1F5F9", color="#64748B"];
    dt_2 [label=<2: <I>x</I><SUB>1</SUB> &le; 80>, shape=box, style="rounded,filled", fillcolor="#F1F5F9", color="#64748B"];
    dt_3 [label=<3: {pause}>, shape=none, margin=0.04, fontcolor="#64748B"];
    dt_4 [label=<4: {trickle}>, shape=none, margin=0.04, fontcolor="#64748B"];
    dt_2 -> dt_3 [style=dotted];
    dt_2 -> dt_4 [style=solid];
    dt_5 [label=<5: <I>x</I><SUB>2</SUB> &le; 45>, shape=box, style="rounded,filled", fillcolor="#F1F5F9", color="#64748B"];
    dt_6 [label=<6: {pause}>, shape=none, margin=0.04, fontcolor="#64748B"];
    dt_7 [label=<7: {trickle}>, shape=none, margin=0.04, fontcolor="#64748B"];
    dt_5 -> dt_6 [style=dotted];
    dt_5 -> dt_7 [style=solid];
    dt_1 -> dt_2 [style=dotted];
    dt_1 -> dt_5 [style=solid];
    dt_8 [label=<8: <I>x</I><SUB>1</SUB> &le; 20>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dt_9 [label=<9: <I>x</I><SUB>1</SUB> &le; 80>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dt_10 [label=<10: <I>x</I><SUB>2</SUB> &le; 45>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dt_11 [label=<11: {trickle}>, shape=none, margin=0.04, fontcolor="#64748B"];
    dt_12 [label=<12: {trickle}>, shape=box, style="rounded,filled", fillcolor="#FEF3C7", color="#D97706", penwidth=2.0];
    dt_10 -> dt_11 [style=dotted];
    dt_10 -> dt_12 [style=solid];
    dt_13 [label=<13: {fast}>, shape=none, margin=0.04];
    dt_9 -> dt_10 [style=dotted];
    dt_9 -> dt_13 [style=solid];
    dt_14 [label=<14: <I>x</I><SUB>2</SUB> &le; 45>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dt_15 [label=<15: {trickle}>, shape=none, margin=0.04];
    dt_16 [label=<16: {fast}>, shape=none, margin=0.04];
    dt_14 -> dt_15 [style=dotted];
    dt_14 -> dt_16 [style=solid];
    dt_8 -> dt_9 [style=dotted];
    dt_8 -> dt_14 [style=solid];
    dt_0 -> dt_1 [style=dotted];
    dt_0 -> dt_8 [style=solid];
  }

  subgraph cluster_dd {
    label="TDD State (node_store: {0..4} — Hit DD 1)";
    style="rounded,dashed";
    color="#94A3B8";
    dd_4 [label=<4: <I>x</I><SUB>1</SUB> &le; 20>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dd_2 [label=<2: <I>x</I><SUB>1</SUB> &le; 80>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dd_3 [label=<3: <I>x</I><SUB>2</SUB> &le; 45>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dd_0 [label=<0: {pause}>, shape=none, margin=0.04];
    dd_1 [label=<1: {trickle}>, shape=box, style="rounded,filled", fillcolor="#DCFCE7", color="#16A34A"];
    dd_4 -> dd_2 [style=dotted];
    dd_4 -> dd_3 [style=solid];
    dd_2 -> dd_0 [style=dotted];
    dd_2 -> dd_1 [style=solid];
    dd_3 -> dd_0 [style=dotted];
    dd_3 -> dd_1 [style=solid];
  }
}

```

---

#### Step 10: Process DT Split `10` (`x_2 <= 45`) — Redundant Test Elimination!

* **Traversal:** Both children of `10` returned the **exact same pointer** (`n0 = DD 1`, `n1 = DD 1`).


* **Essentiality Check (`find_or_add("x[2] <= 45.0", {0: DD 1, 1: DD 1})`):** `cs = set({0: DD 1, 1: DD 1}.values()) = {DD 1}` $\to$ `len(cs) == 1`. DT node `10` is **eliminated** and `find_or_add` returns **`DD 1`** directly without allocating a node (`next_id` stays `5`).



```dot
digraph G {
  bgcolor="transparent";
  ranksep=0.45;
  nodesep=0.35;
  node [fontname="Helvetica", fontsize=12, penwidth=1.2];
  edge [fontname="Helvetica", fontsize=10, color="#1E293B", penwidth=1.2];

  subgraph cluster_dt {
    label="Input DT (Cursor at 10 — Eliminated!)";
    style="rounded,dashed";
    color="#94A3B8";
    __dt_entry__ [shape=point, width=0.01, height=0.01, style=invis];
    __dt_entry__ -> dt_0 [arrowsize=0.8];
    dt_0 [label=<0: <I>x</I><SUB>0</SUB> &le; 0.5>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dt_1 [label=<1: <I>x</I><SUB>1</SUB> &le; 20>, shape=box, style="rounded,filled", fillcolor="#F1F5F9", color="#64748B"];
    dt_2 [label=<2: <I>x</I><SUB>1</SUB> &le; 80>, shape=box, style="rounded,filled", fillcolor="#F1F5F9", color="#64748B"];
    dt_3 [label=<3: {pause}>, shape=none, margin=0.04, fontcolor="#64748B"];
    dt_4 [label=<4: {trickle}>, shape=none, margin=0.04, fontcolor="#64748B"];
    dt_2 -> dt_3 [style=dotted];
    dt_2 -> dt_4 [style=solid];
    dt_5 [label=<5: <I>x</I><SUB>2</SUB> &le; 45>, shape=box, style="rounded,filled", fillcolor="#F1F5F9", color="#64748B"];
    dt_6 [label=<6: {pause}>, shape=none, margin=0.04, fontcolor="#64748B"];
    dt_7 [label=<7: {trickle}>, shape=none, margin=0.04, fontcolor="#64748B"];
    dt_5 -> dt_6 [style=dotted];
    dt_5 -> dt_7 [style=solid];
    dt_1 -> dt_2 [style=dotted];
    dt_1 -> dt_5 [style=solid];
    dt_8 [label=<8: <I>x</I><SUB>1</SUB> &le; 20>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dt_9 [label=<9: <I>x</I><SUB>1</SUB> &le; 80>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dt_10 [label=<10: <I>x</I><SUB>2</SUB> &le; 45 (skipped)>, shape=box, style="rounded,filled,dashed", fillcolor="#FEE2E2", color="#DC2626", penwidth=2.0];
    dt_11 [label=<11: {trickle}>, shape=none, margin=0.04, fontcolor="#64748B"];
    dt_12 [label=<12: {trickle}>, shape=none, margin=0.04, fontcolor="#64748B"];
    dt_10 -> dt_11 [style=dotted];
    dt_10 -> dt_12 [style=solid];
    dt_13 [label=<13: {fast}>, shape=none, margin=0.04];
    dt_9 -> dt_10 [style=dotted];
    dt_9 -> dt_13 [style=solid];
    dt_14 [label=<14: <I>x</I><SUB>2</SUB> &le; 45>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dt_15 [label=<15: {trickle}>, shape=none, margin=0.04];
    dt_16 [label=<16: {fast}>, shape=none, margin=0.04];
    dt_14 -> dt_15 [style=dotted];
    dt_14 -> dt_16 [style=solid];
    dt_8 -> dt_9 [style=dotted];
    dt_8 -> dt_14 [style=solid];
    dt_0 -> dt_1 [style=dotted];
    dt_0 -> dt_8 [style=solid];
  }

  subgraph cluster_dd {
    label="TDD State (node_store: {0..4} — Returned DD 1)";
    style="rounded,dashed";
    color="#94A3B8";
    dd_4 [label=<4: <I>x</I><SUB>1</SUB> &le; 20>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dd_2 [label=<2: <I>x</I><SUB>1</SUB> &le; 80>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dd_3 [label=<3: <I>x</I><SUB>2</SUB> &le; 45>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dd_0 [label=<0: {pause}>, shape=none, margin=0.04];
    dd_1 [label=<1: {trickle}>, shape=box, style="rounded,filled", fillcolor="#DCFCE7", color="#16A34A"];
    dd_4 -> dd_2 [style=dotted];
    dd_4 -> dd_3 [style=solid];
    dd_2 -> dd_0 [style=dotted];
    dd_2 -> dd_1 [style=solid];
    dd_3 -> dd_0 [style=dotted];
    dd_3 -> dd_1 [style=solid];
  }
}

```

---

#### Step 11: Visit DT Leaf `13` (`{fast}`) — Cache Miss $\to$ Create `DD 5`

* **Traversal:** Return to `9`, visit `solid` (`true`) leaf `13` (`['fast']`).


* **Cache Check (`find_or_add("['fast']", {})`):** Not in `node_store` (**Miss**) $\to$ allocate **`DD 5`** (`['fast']`), `next_id = 6`.



```dot
digraph G {
  bgcolor="transparent";
  ranksep=0.45;
  nodesep=0.35;
  node [fontname="Helvetica", fontsize=12, penwidth=1.2];
  edge [fontname="Helvetica", fontsize=10, color="#1E293B", penwidth=1.2];

  subgraph cluster_dt {
    label="Input DT (Cursor at 13)";
    style="rounded,dashed";
    color="#94A3B8";
    __dt_entry__ [shape=point, width=0.01, height=0.01, style=invis];
    __dt_entry__ -> dt_0 [arrowsize=0.8];
    dt_0 [label=<0: <I>x</I><SUB>0</SUB> &le; 0.5>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dt_1 [label=<1: <I>x</I><SUB>1</SUB> &le; 20>, shape=box, style="rounded,filled", fillcolor="#F1F5F9", color="#64748B"];
    dt_2 [label=<2: <I>x</I><SUB>1</SUB> &le; 80>, shape=box, style="rounded,filled", fillcolor="#F1F5F9", color="#64748B"];
    dt_3 [label=<3: {pause}>, shape=none, margin=0.04, fontcolor="#64748B"];
    dt_4 [label=<4: {trickle}>, shape=none, margin=0.04, fontcolor="#64748B"];
    dt_2 -> dt_3 [style=dotted];
    dt_2 -> dt_4 [style=solid];
    dt_5 [label=<5: <I>x</I><SUB>2</SUB> &le; 45>, shape=box, style="rounded,filled", fillcolor="#F1F5F9", color="#64748B"];
    dt_6 [label=<6: {pause}>, shape=none, margin=0.04, fontcolor="#64748B"];
    dt_7 [label=<7: {trickle}>, shape=none, margin=0.04, fontcolor="#64748B"];
    dt_5 -> dt_6 [style=dotted];
    dt_5 -> dt_7 [style=solid];
    dt_1 -> dt_2 [style=dotted];
    dt_1 -> dt_5 [style=solid];
    dt_8 [label=<8: <I>x</I><SUB>1</SUB> &le; 20>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dt_9 [label=<9: <I>x</I><SUB>1</SUB> &le; 80>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dt_10 [label=<10: <I>x</I><SUB>2</SUB> &le; 45>, shape=box, style="rounded,filled,dashed", fillcolor="#F1F5F9", color="#94A3B8"];
    dt_11 [label=<11: {trickle}>, shape=none, margin=0.04, fontcolor="#64748B"];
    dt_12 [label=<12: {trickle}>, shape=none, margin=0.04, fontcolor="#64748B"];
    dt_10 -> dt_11 [style=dotted];
    dt_10 -> dt_12 [style=solid];
    dt_13 [label=<13: {fast}>, shape=box, style="rounded,filled", fillcolor="#FEF3C7", color="#D97706", penwidth=2.0];
    dt_9 -> dt_10 [style=dotted];
    dt_9 -> dt_13 [style=solid];
    dt_14 [label=<14: <I>x</I><SUB>2</SUB> &le; 45>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dt_15 [label=<15: {trickle}>, shape=none, margin=0.04];
    dt_16 [label=<16: {fast}>, shape=none, margin=0.04];
    dt_14 -> dt_15 [style=dotted];
    dt_14 -> dt_16 [style=solid];
    dt_8 -> dt_9 [style=dotted];
    dt_8 -> dt_14 [style=solid];
    dt_0 -> dt_1 [style=dotted];
    dt_0 -> dt_8 [style=solid];
  }

  subgraph cluster_dd {
    label="TDD State (node_store: {0..5})";
    style="rounded,dashed";
    color="#94A3B8";
    dd_4 [label=<4: <I>x</I><SUB>1</SUB> &le; 20>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dd_2 [label=<2: <I>x</I><SUB>1</SUB> &le; 80>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dd_3 [label=<3: <I>x</I><SUB>2</SUB> &le; 45>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dd_0 [label=<0: {pause}>, shape=none, margin=0.04];
    dd_1 [label=<1: {trickle}>, shape=none, margin=0.04];
    dd_5 [label=<5: {fast}>, shape=box, style="rounded,filled", fillcolor="#FEF3C7", color="#D97706"];
    dd_4 -> dd_2 [style=dotted];
    dd_4 -> dd_3 [style=solid];
    dd_2 -> dd_0 [style=dotted];
    dd_2 -> dd_1 [style=solid];
    dd_3 -> dd_0 [style=dotted];
    dd_3 -> dd_1 [style=solid];
  }
}

```

---

#### Step 12: Process DT Split `9` (`x_1 <= 80`) — Cache Miss $\to$ Create `DD 6`

* **Traversal:** Both children of `9` returned (`n0 = DD 1`, `n1 = DD 5`).


* **Cache Check (`find_or_add("x[1] <= 80.0", {0: DD 1, 1: DD 5})`):** Children `{0: DD 1, 1: DD 5}` differ from `DD 2`'s `{0: DD 0, 1: DD 1}` (**Miss**) $\to$ allocate **`DD 6`**, `next_id = 7`.



```dot
digraph G {
  bgcolor="transparent";
  ranksep=0.45;
  nodesep=0.35;
  node [fontname="Helvetica", fontsize=12, penwidth=1.2];
  edge [fontname="Helvetica", fontsize=10, color="#1E293B", penwidth=1.2];

  subgraph cluster_dt {
    label="Input DT (Cursor at 9)";
    style="rounded,dashed";
    color="#94A3B8";
    __dt_entry__ [shape=point, width=0.01, height=0.01, style=invis];
    __dt_entry__ -> dt_0 [arrowsize=0.8];
    dt_0 [label=<0: <I>x</I><SUB>0</SUB> &le; 0.5>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dt_1 [label=<1: <I>x</I><SUB>1</SUB> &le; 20>, shape=box, style="rounded,filled", fillcolor="#F1F5F9", color="#64748B"];
    dt_2 [label=<2: <I>x</I><SUB>1</SUB> &le; 80>, shape=box, style="rounded,filled", fillcolor="#F1F5F9", color="#64748B"];
    dt_3 [label=<3: {pause}>, shape=none, margin=0.04, fontcolor="#64748B"];
    dt_4 [label=<4: {trickle}>, shape=none, margin=0.04, fontcolor="#64748B"];
    dt_2 -> dt_3 [style=dotted];
    dt_2 -> dt_4 [style=solid];
    dt_5 [label=<5: <I>x</I><SUB>2</SUB> &le; 45>, shape=box, style="rounded,filled", fillcolor="#F1F5F9", color="#64748B"];
    dt_6 [label=<6: {pause}>, shape=none, margin=0.04, fontcolor="#64748B"];
    dt_7 [label=<7: {trickle}>, shape=none, margin=0.04, fontcolor="#64748B"];
    dt_5 -> dt_6 [style=dotted];
    dt_5 -> dt_7 [style=solid];
    dt_1 -> dt_2 [style=dotted];
    dt_1 -> dt_5 [style=solid];
    dt_8 [label=<8: <I>x</I><SUB>1</SUB> &le; 20>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dt_9 [label=<9: <I>x</I><SUB>1</SUB> &le; 80>, shape=box, style="rounded,filled", fillcolor="#FEF3C7", color="#D97706", penwidth=2.0];
    dt_10 [label=<10: <I>x</I><SUB>2</SUB> &le; 45>, shape=box, style="rounded,filled,dashed", fillcolor="#F1F5F9", color="#94A3B8"];
    dt_11 [label=<11: {trickle}>, shape=none, margin=0.04, fontcolor="#64748B"];
    dt_12 [label=<12: {trickle}>, shape=none, margin=0.04, fontcolor="#64748B"];
    dt_10 -> dt_11 [style=dotted];
    dt_10 -> dt_12 [style=solid];
    dt_13 [label=<13: {fast}>, shape=none, margin=0.04, fontcolor="#64748B"];
    dt_9 -> dt_10 [style=dotted];
    dt_9 -> dt_13 [style=solid];
    dt_14 [label=<14: <I>x</I><SUB>2</SUB> &le; 45>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dt_15 [label=<15: {trickle}>, shape=none, margin=0.04];
    dt_16 [label=<16: {fast}>, shape=none, margin=0.04];
    dt_14 -> dt_15 [style=dotted];
    dt_14 -> dt_16 [style=solid];
    dt_8 -> dt_9 [style=dotted];
    dt_8 -> dt_14 [style=solid];
    dt_0 -> dt_1 [style=dotted];
    dt_0 -> dt_8 [style=solid];
  }

  subgraph cluster_dd {
    label="TDD State (node_store: {0..6})";
    style="rounded,dashed";
    color="#94A3B8";
    dd_4 [label=<4: <I>x</I><SUB>1</SUB> &le; 20>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dd_2 [label=<2: <I>x</I><SUB>1</SUB> &le; 80>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dd_3 [label=<3: <I>x</I><SUB>2</SUB> &le; 45>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dd_6 [label=<6: <I>x</I><SUB>1</SUB> &le; 80>, shape=box, style="rounded,filled", fillcolor="#FEF3C7", color="#D97706"];
    dd_0 [label=<0: {pause}>, shape=none, margin=0.04];
    dd_1 [label=<1: {trickle}>, shape=none, margin=0.04];
    dd_5 [label=<5: {fast}>, shape=none, margin=0.04];
    dd_4 -> dd_2 [style=dotted];
    dd_4 -> dd_3 [style=solid];
    dd_2 -> dd_0 [style=dotted];
    dd_2 -> dd_1 [style=solid];
    dd_3 -> dd_0 [style=dotted];
    dd_3 -> dd_1 [style=solid];
    dd_6 -> dd_1 [style=dotted];
    dd_6 -> dd_5 [style=solid];
  }
}

```

---

#### Step 13: Visit DT Leaf `15` (`{trickle}`) — Cache HIT $\to$ Reuse `DD 1`

* **Traversal:** Return to `8`, descend `solid` (`true`) $\to$ `14` (`dotted`) $\to$ leaf `15` (`['trickle']`).


* **Cache Check (`find_or_add("['trickle']", {})`):** **Cache HIT!** Reuses **`DD 1`**, `next_id` stays `7`.



```dot
digraph G {
  bgcolor="transparent";
  ranksep=0.45;
  nodesep=0.35;
  node [fontname="Helvetica", fontsize=12, penwidth=1.2];
  edge [fontname="Helvetica", fontsize=10, color="#1E293B", penwidth=1.2];

  subgraph cluster_dt {
    label="Input DT (Cursor at 15 — Cache Hit)";
    style="rounded,dashed";
    color="#94A3B8";
    __dt_entry__ [shape=point, width=0.01, height=0.01, style=invis];
    __dt_entry__ -> dt_0 [arrowsize=0.8];
    dt_0 [label=<0: <I>x</I><SUB>0</SUB> &le; 0.5>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dt_1 [label=<1: <I>x</I><SUB>1</SUB> &le; 20>, shape=box, style="rounded,filled", fillcolor="#F1F5F9", color="#64748B"];
    dt_2 [label=<2: <I>x</I><SUB>1</SUB> &le; 80>, shape=box, style="rounded,filled", fillcolor="#F1F5F9", color="#64748B"];
    dt_3 [label=<3: {pause}>, shape=none, margin=0.04, fontcolor="#64748B"];
    dt_4 [label=<4: {trickle}>, shape=none, margin=0.04, fontcolor="#64748B"];
    dt_2 -> dt_3 [style=dotted];
    dt_2 -> dt_4 [style=solid];
    dt_5 [label=<5: <I>x</I><SUB>2</SUB> &le; 45>, shape=box, style="rounded,filled", fillcolor="#F1F5F9", color="#64748B"];
    dt_6 [label=<6: {pause}>, shape=none, margin=0.04, fontcolor="#64748B"];
    dt_7 [label=<7: {trickle}>, shape=none, margin=0.04, fontcolor="#64748B"];
    dt_5 -> dt_6 [style=dotted];
    dt_5 -> dt_7 [style=solid];
    dt_1 -> dt_2 [style=dotted];
    dt_1 -> dt_5 [style=solid];
    dt_8 [label=<8: <I>x</I><SUB>1</SUB> &le; 20>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dt_9 [label=<9: <I>x</I><SUB>1</SUB> &le; 80>, shape=box, style="rounded,filled", fillcolor="#F1F5F9", color="#64748B"];
    dt_10 [label=<10: <I>x</I><SUB>2</SUB> &le; 45>, shape=box, style="rounded,filled,dashed", fillcolor="#F1F5F9", color="#94A3B8"];
    dt_11 [label=<11: {trickle}>, shape=none, margin=0.04, fontcolor="#64748B"];
    dt_12 [label=<12: {trickle}>, shape=none, margin=0.04, fontcolor="#64748B"];
    dt_10 -> dt_11 [style=dotted];
    dt_10 -> dt_12 [style=solid];
    dt_13 [label=<13: {fast}>, shape=none, margin=0.04, fontcolor="#64748B"];
    dt_9 -> dt_10 [style=dotted];
    dt_9 -> dt_13 [style=solid];
    dt_14 [label=<14: <I>x</I><SUB>2</SUB> &le; 45>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dt_15 [label=<15: {trickle}>, shape=box, style="rounded,filled", fillcolor="#FEF3C7", color="#D97706", penwidth=2.0];
    dt_16 [label=<16: {fast}>, shape=none, margin=0.04];
    dt_14 -> dt_15 [style=dotted];
    dt_14 -> dt_16 [style=solid];
    dt_8 -> dt_9 [style=dotted];
    dt_8 -> dt_14 [style=solid];
    dt_0 -> dt_1 [style=dotted];
    dt_0 -> dt_8 [style=solid];
  }

  subgraph cluster_dd {
    label="TDD State (node_store: {0..6} — Hit DD 1)";
    style="rounded,dashed";
    color="#94A3B8";
    dd_4 [label=<4: <I>x</I><SUB>1</SUB> &le; 20>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dd_2 [label=<2: <I>x</I><SUB>1</SUB> &le; 80>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dd_3 [label=<3: <I>x</I><SUB>2</SUB> &le; 45>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dd_6 [label=<6: <I>x</I><SUB>1</SUB> &le; 80>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dd_0 [label=<0: {pause}>, shape=none, margin=0.04];
    dd_1 [label=<1: {trickle}>, shape=box, style="rounded,filled", fillcolor="#DCFCE7", color="#16A34A"];
    dd_5 [label=<5: {fast}>, shape=none, margin=0.04];
    dd_4 -> dd_2 [style=dotted];
    dd_4 -> dd_3 [style=solid];
    dd_2 -> dd_0 [style=dotted];
    dd_2 -> dd_1 [style=solid];
    dd_3 -> dd_0 [style=dotted];
    dd_3 -> dd_1 [style=solid];
    dd_6 -> dd_1 [style=dotted];
    dd_6 -> dd_5 [style=solid];
  }
}

```

---

#### Step 14: Visit DT Leaf `16` (`{fast}`) — Cache HIT $\to$ Reuse `DD 5`

* **Traversal:** Return to `14`, visit `solid` (`true`) leaf `16` (`['fast']`).


* **Cache Check (`find_or_add("['fast']", {})`):** **Cache HIT!** Reuses **`DD 5`**, `next_id` stays `7`.



```dot
digraph G {
  bgcolor="transparent";
  ranksep=0.45;
  nodesep=0.35;
  node [fontname="Helvetica", fontsize=12, penwidth=1.2];
  edge [fontname="Helvetica", fontsize=10, color="#1E293B", penwidth=1.2];

  subgraph cluster_dt {
    label="Input DT (Cursor at 16 — Cache Hit)";
    style="rounded,dashed";
    color="#94A3B8";
    __dt_entry__ [shape=point, width=0.01, height=0.01, style=invis];
    __dt_entry__ -> dt_0 [arrowsize=0.8];
    dt_0 [label=<0: <I>x</I><SUB>0</SUB> &le; 0.5>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dt_1 [label=<1: <I>x</I><SUB>1</SUB> &le; 20>, shape=box, style="rounded,filled", fillcolor="#F1F5F9", color="#64748B"];
    dt_2 [label=<2: <I>x</I><SUB>1</SUB> &le; 80>, shape=box, style="rounded,filled", fillcolor="#F1F5F9", color="#64748B"];
    dt_3 [label=<3: {pause}>, shape=none, margin=0.04, fontcolor="#64748B"];
    dt_4 [label=<4: {trickle}>, shape=none, margin=0.04, fontcolor="#64748B"];
    dt_2 -> dt_3 [style=dotted];
    dt_2 -> dt_4 [style=solid];
    dt_5 [label=<5: <I>x</I><SUB>2</SUB> &le; 45>, shape=box, style="rounded,filled", fillcolor="#F1F5F9", color="#64748B"];
    dt_6 [label=<6: {pause}>, shape=none, margin=0.04, fontcolor="#64748B"];
    dt_7 [label=<7: {trickle}>, shape=none, margin=0.04, fontcolor="#64748B"];
    dt_5 -> dt_6 [style=dotted];
    dt_5 -> dt_7 [style=solid];
    dt_1 -> dt_2 [style=dotted];
    dt_1 -> dt_5 [style=solid];
    dt_8 [label=<8: <I>x</I><SUB>1</SUB> &le; 20>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dt_9 [label=<9: <I>x</I><SUB>1</SUB> &le; 80>, shape=box, style="rounded,filled", fillcolor="#F1F5F9", color="#64748B"];
    dt_10 [label=<10: <I>x</I><SUB>2</SUB> &le; 45>, shape=box, style="rounded,filled,dashed", fillcolor="#F1F5F9", color="#94A3B8"];
    dt_11 [label=<11: {trickle}>, shape=none, margin=0.04, fontcolor="#64748B"];
    dt_12 [label=<12: {trickle}>, shape=none, margin=0.04, fontcolor="#64748B"];
    dt_10 -> dt_11 [style=dotted];
    dt_10 -> dt_12 [style=solid];
    dt_13 [label=<13: {fast}>, shape=none, margin=0.04, fontcolor="#64748B"];
    dt_9 -> dt_10 [style=dotted];
    dt_9 -> dt_13 [style=solid];
    dt_14 [label=<14: <I>x</I><SUB>2</SUB> &le; 45>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dt_15 [label=<15: {trickle}>, shape=none, margin=0.04, fontcolor="#64748B"];
    dt_16 [label=<16: {fast}>, shape=box, style="rounded,filled", fillcolor="#FEF3C7", color="#D97706", penwidth=2.0];
    dt_14 -> dt_15 [style=dotted];
    dt_14 -> dt_16 [style=solid];
    dt_8 -> dt_9 [style=dotted];
    dt_8 -> dt_14 [style=solid];
    dt_0 -> dt_1 [style=dotted];
    dt_0 -> dt_8 [style=solid];
  }

  subgraph cluster_dd {
    label="TDD State (node_store: {0..6} — Hit DD 5)";
    style="rounded,dashed";
    color="#94A3B8";
    dd_4 [label=<4: <I>x</I><SUB>1</SUB> &le; 20>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dd_2 [label=<2: <I>x</I><SUB>1</SUB> &le; 80>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dd_3 [label=<3: <I>x</I><SUB>2</SUB> &le; 45>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dd_6 [label=<6: <I>x</I><SUB>1</SUB> &le; 80>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dd_0 [label=<0: {pause}>, shape=none, margin=0.04];
    dd_1 [label=<1: {trickle}>, shape=none, margin=0.04];
    dd_5 [label=<5: {fast}>, shape=box, style="rounded,filled", fillcolor="#DCFCE7", color="#16A34A"];
    dd_4 -> dd_2 [style=dotted];
    dd_4 -> dd_3 [style=solid];
    dd_2 -> dd_0 [style=dotted];
    dd_2 -> dd_1 [style=solid];
    dd_3 -> dd_0 [style=dotted];
    dd_3 -> dd_1 [style=solid];
    dd_6 -> dd_1 [style=dotted];
    dd_6 -> dd_5 [style=solid];
  }
}

```

---

#### Step 15: Process DT Split `14` (`x_2 <= 45`) — Cache Miss $\to$ Create `DD 7`

* **Traversal:** Both children of `14` returned (`n0 = DD 1`, `n1 = DD 5`).


* **Cache Check (`find_or_add("x[2] <= 45.0", {0: DD 1, 1: DD 5})`):** Children `{0: DD 1, 1: DD 5}` differ from `DD 3`'s `{0: DD 0, 1: DD 1}` (**Miss**) $\to$ allocate **`DD 7`**, `next_id = 8`.



```dot
digraph G {
  bgcolor="transparent";
  ranksep=0.45;
  nodesep=0.35;
  node [fontname="Helvetica", fontsize=12, penwidth=1.2];
  edge [fontname="Helvetica", fontsize=10, color="#1E293B", penwidth=1.2];

  subgraph cluster_dt {
    label="Input DT (Cursor at 14)";
    style="rounded,dashed";
    color="#94A3B8";
    __dt_entry__ [shape=point, width=0.01, height=0.01, style=invis];
    __dt_entry__ -> dt_0 [arrowsize=0.8];
    dt_0 [label=<0: <I>x</I><SUB>0</SUB> &le; 0.5>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dt_1 [label=<1: <I>x</I><SUB>1</SUB> &le; 20>, shape=box, style="rounded,filled", fillcolor="#F1F5F9", color="#64748B"];
    dt_2 [label=<2: <I>x</I><SUB>1</SUB> &le; 80>, shape=box, style="rounded,filled", fillcolor="#F1F5F9", color="#64748B"];
    dt_3 [label=<3: {pause}>, shape=none, margin=0.04, fontcolor="#64748B"];
    dt_4 [label=<4: {trickle}>, shape=none, margin=0.04, fontcolor="#64748B"];
    dt_2 -> dt_3 [style=dotted];
    dt_2 -> dt_4 [style=solid];
    dt_5 [label=<5: <I>x</I><SUB>2</SUB> &le; 45>, shape=box, style="rounded,filled", fillcolor="#F1F5F9", color="#64748B"];
    dt_6 [label=<6: {pause}>, shape=none, margin=0.04, fontcolor="#64748B"];
    dt_7 [label=<7: {trickle}>, shape=none, margin=0.04, fontcolor="#64748B"];
    dt_5 -> dt_6 [style=dotted];
    dt_5 -> dt_7 [style=solid];
    dt_1 -> dt_2 [style=dotted];
    dt_1 -> dt_5 [style=solid];
    dt_8 [label=<8: <I>x</I><SUB>1</SUB> &le; 20>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dt_9 [label=<9: <I>x</I><SUB>1</SUB> &le; 80>, shape=box, style="rounded,filled", fillcolor="#F1F5F9", color="#64748B"];
    dt_10 [label=<10: <I>x</I><SUB>2</SUB> &le; 45>, shape=box, style="rounded,filled,dashed", fillcolor="#F1F5F9", color="#94A3B8"];
    dt_11 [label=<11: {trickle}>, shape=none, margin=0.04, fontcolor="#64748B"];
    dt_12 [label=<12: {trickle}>, shape=none, margin=0.04, fontcolor="#64748B"];
    dt_10 -> dt_11 [style=dotted];
    dt_10 -> dt_12 [style=solid];
    dt_13 [label=<13: {fast}>, shape=none, margin=0.04, fontcolor="#64748B"];
    dt_9 -> dt_10 [style=dotted];
    dt_9 -> dt_13 [style=solid];
    dt_14 [label=<14: <I>x</I><SUB>2</SUB> &le; 45>, shape=box, style="rounded,filled", fillcolor="#FEF3C7", color="#D97706", penwidth=2.0];
    dt_15 [label=<15: {trickle}>, shape=none, margin=0.04, fontcolor="#64748B"];
    dt_16 [label=<16: {fast}>, shape=none, margin=0.04, fontcolor="#64748B"];
    dt_14 -> dt_15 [style=dotted];
    dt_14 -> dt_16 [style=solid];
    dt_8 -> dt_9 [style=dotted];
    dt_8 -> dt_14 [style=solid];
    dt_0 -> dt_1 [style=dotted];
    dt_0 -> dt_8 [style=solid];
  }

  subgraph cluster_dd {
    label="TDD State (node_store: {0..7})";
    style="rounded,dashed";
    color="#94A3B8";
    dd_4 [label=<4: <I>x</I><SUB>1</SUB> &le; 20>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dd_2 [label=<2: <I>x</I><SUB>1</SUB> &le; 80>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dd_3 [label=<3: <I>x</I><SUB>2</SUB> &le; 45>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dd_6 [label=<6: <I>x</I><SUB>1</SUB> &le; 80>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dd_7 [label=<7: <I>x</I><SUB>2</SUB> &le; 45>, shape=box, style="rounded,filled", fillcolor="#FEF3C7", color="#D97706"];
    dd_0 [label=<0: {pause}>, shape=none, margin=0.04];
    dd_1 [label=<1: {trickle}>, shape=none, margin=0.04];
    dd_5 [label=<5: {fast}>, shape=none, margin=0.04];
    dd_4 -> dd_2 [style=dotted];
    dd_4 -> dd_3 [style=solid];
    dd_2 -> dd_0 [style=dotted];
    dd_2 -> dd_1 [style=solid];
    dd_3 -> dd_0 [style=dotted];
    dd_3 -> dd_1 [style=solid];
    dd_6 -> dd_1 [style=dotted];
    dd_6 -> dd_5 [style=solid];
    dd_7 -> dd_1 [style=dotted];
    dd_7 -> dd_5 [style=solid];
  }
}

```

---

#### Step 16: Process DT Split `8` (`x_1 <= 20`) — Cache Miss $\to$ Create `DD 8`

* **Traversal:** Both children of `8` returned (`n0 = DD 6`, `n1 = DD 7`).


* **Cache Check (`find_or_add("x[1] <= 20.0", {0: DD 6, 1: DD 7})`):** Children `{0: DD 6, 1: DD 7}` differ from `DD 4`'s `{0: DD 2, 1: DD 3}` (**Miss**) $\to$ allocate **`DD 8`**, `next_id = 9`.



```dot
digraph G {
  bgcolor="transparent";
  ranksep=0.45;
  nodesep=0.35;
  node [fontname="Helvetica", fontsize=12, penwidth=1.2];
  edge [fontname="Helvetica", fontsize=10, color="#1E293B", penwidth=1.2];

  subgraph cluster_dt {
    label="Input DT (Cursor at 8)";
    style="rounded,dashed";
    color="#94A3B8";
    __dt_entry__ [shape=point, width=0.01, height=0.01, style=invis];
    __dt_entry__ -> dt_0 [arrowsize=0.8];
    dt_0 [label=<0: <I>x</I><SUB>0</SUB> &le; 0.5>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dt_1 [label=<1: <I>x</I><SUB>1</SUB> &le; 20>, shape=box, style="rounded,filled", fillcolor="#F1F5F9", color="#64748B"];
    dt_2 [label=<2: <I>x</I><SUB>1</SUB> &le; 80>, shape=box, style="rounded,filled", fillcolor="#F1F5F9", color="#64748B"];
    dt_3 [label=<3: {pause}>, shape=none, margin=0.04, fontcolor="#64748B"];
    dt_4 [label=<4: {trickle}>, shape=none, margin=0.04, fontcolor="#64748B"];
    dt_2 -> dt_3 [style=dotted];
    dt_2 -> dt_4 [style=solid];
    dt_5 [label=<5: <I>x</I><SUB>2</SUB> &le; 45>, shape=box, style="rounded,filled", fillcolor="#F1F5F9", color="#64748B"];
    dt_6 [label=<6: {pause}>, shape=none, margin=0.04, fontcolor="#64748B"];
    dt_7 [label=<7: {trickle}>, shape=none, margin=0.04, fontcolor="#64748B"];
    dt_5 -> dt_6 [style=dotted];
    dt_5 -> dt_7 [style=solid];
    dt_1 -> dt_2 [style=dotted];
    dt_1 -> dt_5 [style=solid];
    dt_8 [label=<8: <I>x</I><SUB>1</SUB> &le; 20>, shape=box, style="rounded,filled", fillcolor="#FEF3C7", color="#D97706", penwidth=2.0];
    dt_9 [label=<9: <I>x</I><SUB>1</SUB> &le; 80>, shape=box, style="rounded,filled", fillcolor="#F1F5F9", color="#64748B"];
    dt_10 [label=<10: <I>x</I><SUB>2</SUB> &le; 45>, shape=box, style="rounded,filled,dashed", fillcolor="#F1F5F9", color="#94A3B8"];
    dt_11 [label=<11: {trickle}>, shape=none, margin=0.04, fontcolor="#64748B"];
    dt_12 [label=<12: {trickle}>, shape=none, margin=0.04, fontcolor="#64748B"];
    dt_10 -> dt_11 [style=dotted];
    dt_10 -> dt_12 [style=solid];
    dt_13 [label=<13: {fast}>, shape=none, margin=0.04, fontcolor="#64748B"];
    dt_9 -> dt_10 [style=dotted];
    dt_9 -> dt_13 [style=solid];
    dt_14 [label=<14: <I>x</I><SUB>2</SUB> &le; 45>, shape=box, style="rounded,filled", fillcolor="#F1F5F9", color="#64748B"];
    dt_15 [label=<15: {trickle}>, shape=none, margin=0.04, fontcolor="#64748B"];
    dt_16 [label=<16: {fast}>, shape=none, margin=0.04, fontcolor="#64748B"];
    dt_14 -> dt_15 [style=dotted];
    dt_14 -> dt_16 [style=solid];
    dt_8 -> dt_9 [style=dotted];
    dt_8 -> dt_14 [style=solid];
    dt_0 -> dt_1 [style=dotted];
    dt_0 -> dt_8 [style=solid];
  }

  subgraph cluster_dd {
    label="TDD State (node_store: {0..8})";
    style="rounded,dashed";
    color="#94A3B8";
    dd_4 [label=<4: <I>x</I><SUB>1</SUB> &le; 20>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dd_2 [label=<2: <I>x</I><SUB>1</SUB> &le; 80>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dd_3 [label=<3: <I>x</I><SUB>2</SUB> &le; 45>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dd_8 [label=<8: <I>x</I><SUB>1</SUB> &le; 20>, shape=box, style="rounded,filled", fillcolor="#FEF3C7", color="#D97706"];
    dd_6 [label=<6: <I>x</I><SUB>1</SUB> &le; 80>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dd_7 [label=<7: <I>x</I><SUB>2</SUB> &le; 45>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dd_0 [label=<0: {pause}>, shape=none, margin=0.04];
    dd_1 [label=<1: {trickle}>, shape=none, margin=0.04];
    dd_5 [label=<5: {fast}>, shape=none, margin=0.04];
    dd_4 -> dd_2 [style=dotted];
    dd_4 -> dd_3 [style=solid];
    dd_2 -> dd_0 [style=dotted];
    dd_2 -> dd_1 [style=solid];
    dd_3 -> dd_0 [style=dotted];
    dd_3 -> dd_1 [style=solid];
    dd_8 -> dd_6 [style=dotted];
    dd_8 -> dd_7 [style=solid];
    dd_6 -> dd_1 [style=dotted];
    dd_6 -> dd_5 [style=solid];
    dd_7 -> dd_1 [style=dotted];
    dd_7 -> dd_5 [style=solid];
  }
}

```

---

#### Step 17: Process DT Root `0` (`x_0 <= 0.5`) — Create `DD 9` (`tdd.root`) — End of Phase 1!

* **Traversal:** Both children of `0` returned (`n0 = DD 4`, `n1 = DD 8`).


* **Cache Check (`find_or_add("x[0] <= 0.5", {0: DD 4, 1: DD 8})`):** Cache miss, 2 distinct children $\to$ allocate **`DD 9`**, assign `tdd.root = DD 9`, `next_id = 10`.


* **Phase 1 Complete:** The 17-node DT is now a **10-node reduced DD** (`7` inner predicate nodes + `3` shared leaves).



```dot
digraph G {
  bgcolor="transparent";
  ranksep=0.45;
  nodesep=0.35;
  node [fontname="Helvetica", fontsize=12, penwidth=1.2];
  edge [fontname="Helvetica", fontsize=10, color="#1E293B", penwidth=1.2];

  subgraph cluster_dt {
    label="Input DT (All 17 Nodes Visited)";
    style="rounded,dashed";
    color="#94A3B8";
    __dt_entry__ [shape=point, width=0.01, height=0.01, style=invis];
    __dt_entry__ -> dt_0 [arrowsize=0.8];
    dt_0 [label=<0: <I>x</I><SUB>0</SUB> &le; 0.5>, shape=box, style="rounded,filled", fillcolor="#FEF3C7", color="#D97706", penwidth=2.0];
    dt_1 [label=<1: <I>x</I><SUB>1</SUB> &le; 20>, shape=box, style="rounded,filled", fillcolor="#F1F5F9", color="#64748B"];
    dt_2 [label=<2: <I>x</I><SUB>1</SUB> &le; 80>, shape=box, style="rounded,filled", fillcolor="#F1F5F9", color="#64748B"];
    dt_3 [label=<3: {pause}>, shape=none, margin=0.04, fontcolor="#64748B"];
    dt_4 [label=<4: {trickle}>, shape=none, margin=0.04, fontcolor="#64748B"];
    dt_2 -> dt_3 [style=dotted];
    dt_2 -> dt_4 [style=solid];
    dt_5 [label=<5: <I>x</I><SUB>2</SUB> &le; 45>, shape=box, style="rounded,filled", fillcolor="#F1F5F9", color="#64748B"];
    dt_6 [label=<6: {pause}>, shape=none, margin=0.04, fontcolor="#64748B"];
    dt_7 [label=<7: {trickle}>, shape=none, margin=0.04, fontcolor="#64748B"];
    dt_5 -> dt_6 [style=dotted];
    dt_5 -> dt_7 [style=solid];
    dt_1 -> dt_2 [style=dotted];
    dt_1 -> dt_5 [style=solid];
    dt_8 [label=<8: <I>x</I><SUB>1</SUB> &le; 20>, shape=box, style="rounded,filled", fillcolor="#F1F5F9", color="#64748B"];
    dt_9 [label=<9: <I>x</I><SUB>1</SUB> &le; 80>, shape=box, style="rounded,filled", fillcolor="#F1F5F9", color="#64748B"];
    dt_10 [label=<10: <I>x</I><SUB>2</SUB> &le; 45>, shape=box, style="rounded,filled,dashed", fillcolor="#F1F5F9", color="#94A3B8"];
    dt_11 [label=<11: {trickle}>, shape=none, margin=0.04, fontcolor="#64748B"];
    dt_12 [label=<12: {trickle}>, shape=none, margin=0.04, fontcolor="#64748B"];
    dt_10 -> dt_11 [style=dotted];
    dt_10 -> dt_12 [style=solid];
    dt_13 [label=<13: {fast}>, shape=none, margin=0.04, fontcolor="#64748B"];
    dt_9 -> dt_10 [style=dotted];
    dt_9 -> dt_13 [style=solid];
    dt_14 [label=<14: <I>x</I><SUB>2</SUB> &le; 45>, shape=box, style="rounded,filled", fillcolor="#F1F5F9", color="#64748B"];
    dt_15 [label=<15: {trickle}>, shape=none, margin=0.04, fontcolor="#64748B"];
    dt_16 [label=<16: {fast}>, shape=none, margin=0.04, fontcolor="#64748B"];
    dt_14 -> dt_15 [style=dotted];
    dt_14 -> dt_16 [style=solid];
    dt_8 -> dt_9 [style=dotted];
    dt_8 -> dt_14 [style=solid];
    dt_0 -> dt_1 [style=dotted];
    dt_0 -> dt_8 [style=solid];
  }

  subgraph cluster_dd {
    label="Reduced DD (node_store: {0..9}, root = 9)";
    style="rounded,dashed";
    color="#94A3B8";
    __dd_entry__ [shape=point, width=0.01, height=0.01, style=invis];
    __dd_entry__ -> dd_9 [arrowsize=0.8];
    dd_9 [label=<9: <I>x</I><SUB>0</SUB> &le; 0.5>, shape=box, style="rounded,filled", fillcolor="#FEF3C7", color="#D97706"];
    dd_4 [label=<4: <I>x</I><SUB>1</SUB> &le; 20>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dd_2 [label=<2: <I>x</I><SUB>1</SUB> &le; 80>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dd_3 [label=<3: <I>x</I><SUB>2</SUB> &le; 45>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dd_8 [label=<8: <I>x</I><SUB>1</SUB> &le; 20>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dd_6 [label=<6: <I>x</I><SUB>1</SUB> &le; 80>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dd_7 [label=<7: <I>x</I><SUB>2</SUB> &le; 45>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dd_0 [label=<0: {pause}>, shape=none, margin=0.04];
    dd_1 [label=<1: {trickle}>, shape=none, margin=0.04];
    dd_5 [label=<5: {fast}>, shape=none, margin=0.04];
    dd_9 -> dd_4 [style=dotted];
    dd_9 -> dd_8 [style=solid];
    dd_4 -> dd_2 [style=dotted];
    dd_4 -> dd_3 [style=solid];
    dd_2 -> dd_0 [style=dotted];
    dd_2 -> dd_1 [style=solid];
    dd_3 -> dd_0 [style=dotted];
    dd_3 -> dd_1 [style=solid];
    dd_8 -> dd_6 [style=dotted];
    dd_8 -> dd_7 [style=solid];
    dd_6 -> dd_1 [style=dotted];
    dd_6 -> dd_5 [style=solid];
    dd_7 -> dd_1 [style=dotted];
    dd_7 -> dd_5 [style=solid];
  }
}

```

---

### Phase 2: Iterative Template Factorization (`iso2template(gthresh=0)`)

#### Step 18 (Phase 2A–2C): Bucket Predicates, Lockstep Search (`find_max_iso`), & Gain Scoring

* **Step 2A (Buckets):** `constr` groups the 7 predicate nodes by `(var, threshold)` and drops singleton `9` $\to$ `blocks = [[2, 6], [3, 7], [4, 8]]`.


* **Step 2B & 2C (Lockstep Search & Gain):** Pairs `(2, 6)` and `(3, 7)` match only 1 node before hitting leaves (`len(niso) == 1`, discarded). `find_max_iso(4, 8)` matches **`[4, 2, 3]`** and **`[8, 6, 7]`** ($S = 3$ inner nodes, $k = 2$ disjoint copies, $\text{gain} = (2 - 1) \times 3 = 3 > 0$), highlighted in indigo below.



```dot
digraph G {
  bgcolor="transparent";
  ranksep=0.45;
  nodesep=0.35;
  node [fontname="Helvetica", fontsize=12, penwidth=1.2];
  edge [fontname="Helvetica", fontsize=10, color="#1E293B", penwidth=1.2];

  subgraph cluster_dt {
    label="Input DT (Matched Template Subtrees Highlighted)";
    style="rounded,dashed";
    color="#94A3B8";
    __dt_entry__ [shape=point, width=0.01, height=0.01, style=invis];
    __dt_entry__ -> dt_0 [arrowsize=0.8];
    dt_0 [label=<0: <I>x</I><SUB>0</SUB> &le; 0.5>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dt_1 [label=<1: <I>x</I><SUB>1</SUB> &le; 20>, shape=box, style="rounded,filled", fillcolor="#6366F130", color="#4F46E5"];
    dt_2 [label=<2: <I>x</I><SUB>1</SUB> &le; 80>, shape=box, style="rounded,filled", fillcolor="#6366F130", color="#4F46E5"];
    dt_3 [label=<3: {pause}>, shape=none, margin=0.04];
    dt_4 [label=<4: {trickle}>, shape=none, margin=0.04];
    dt_2 -> dt_3 [style=dotted];
    dt_2 -> dt_4 [style=solid];
    dt_5 [label=<5: <I>x</I><SUB>2</SUB> &le; 45>, shape=box, style="rounded,filled", fillcolor="#6366F130", color="#4F46E5"];
    dt_6 [label=<6: {pause}>, shape=none, margin=0.04];
    dt_7 [label=<7: {trickle}>, shape=none, margin=0.04];
    dt_5 -> dt_6 [style=dotted];
    dt_5 -> dt_7 [style=solid];
    dt_1 -> dt_2 [style=dotted];
    dt_1 -> dt_5 [style=solid];
    dt_8 [label=<8: <I>x</I><SUB>1</SUB> &le; 20>, shape=box, style="rounded,filled", fillcolor="#6366F130", color="#4F46E5"];
    dt_9 [label=<9: <I>x</I><SUB>1</SUB> &le; 80>, shape=box, style="rounded,filled", fillcolor="#6366F130", color="#4F46E5"];
    dt_10 [label=<10: <I>x</I><SUB>2</SUB> &le; 45>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dt_11 [label=<11: {trickle}>, shape=none, margin=0.04];
    dt_12 [label=<12: {trickle}>, shape=none, margin=0.04];
    dt_10 -> dt_11 [style=dotted];
    dt_10 -> dt_12 [style=solid];
    dt_13 [label=<13: {fast}>, shape=none, margin=0.04];
    dt_9 -> dt_10 [style=dotted];
    dt_9 -> dt_13 [style=solid];
    dt_14 [label=<14: <I>x</I><SUB>2</SUB> &le; 45>, shape=box, style="rounded,filled", fillcolor="#6366F130", color="#4F46E5"];
    dt_15 [label=<15: {trickle}>, shape=none, margin=0.04];
    dt_16 [label=<16: {fast}>, shape=none, margin=0.04];
    dt_14 -> dt_15 [style=dotted];
    dt_14 -> dt_16 [style=solid];
    dt_8 -> dt_9 [style=dotted];
    dt_8 -> dt_14 [style=solid];
    dt_0 -> dt_1 [style=dotted];
    dt_0 -> dt_8 [style=solid];
  }

  subgraph cluster_dd {
    label="Reduced DD (Matched: [4,2,3] & [8,6,7], gain = 3)";
    style="rounded,dashed";
    color="#94A3B8";
    __dd_entry__ [shape=point, width=0.01, height=0.01, style=invis];
    __dd_entry__ -> dd_9 [arrowsize=0.8];
    dd_9 [label=<9: <I>x</I><SUB>0</SUB> &le; 0.5>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dd_4 [label=<4: <I>x</I><SUB>1</SUB> &le; 20>, shape=box, style="rounded,filled", fillcolor="#6366F130", color="#4F46E5"];
    dd_2 [label=<2: <I>x</I><SUB>1</SUB> &le; 80>, shape=box, style="rounded,filled", fillcolor="#6366F130", color="#4F46E5"];
    dd_3 [label=<3: <I>x</I><SUB>2</SUB> &le; 45>, shape=box, style="rounded,filled", fillcolor="#6366F130", color="#4F46E5"];
    dd_8 [label=<8: <I>x</I><SUB>1</SUB> &le; 20>, shape=box, style="rounded,filled", fillcolor="#6366F130", color="#4F46E5"];
    dd_6 [label=<6: <I>x</I><SUB>1</SUB> &le; 80>, shape=box, style="rounded,filled", fillcolor="#6366F130", color="#4F46E5"];
    dd_7 [label=<7: <I>x</I><SUB>2</SUB> &le; 45>, shape=box, style="rounded,filled", fillcolor="#6366F130", color="#4F46E5"];
    dd_0 [label=<0: {pause}>, shape=none, margin=0.04];
    dd_1 [label=<1: {trickle}>, shape=none, margin=0.04];
    dd_5 [label=<5: {fast}>, shape=none, margin=0.04];
    dd_9 -> dd_4 [style=dotted];
    dd_9 -> dd_8 [style=solid];
    dd_4 -> dd_2 [style=dotted];
    dd_4 -> dd_3 [style=solid];
    dd_2 -> dd_0 [style=dotted];
    dd_2 -> dd_1 [style=solid];
    dd_3 -> dd_0 [style=dotted];
    dd_3 -> dd_1 [style=solid];
    dd_8 -> dd_6 [style=dotted];
    dd_8 -> dd_7 [style=solid];
    dd_6 -> dd_1 [style=dotted];
    dd_6 -> dd_5 [style=solid];
    dd_7 -> dd_1 [style=dotted];
    dd_7 -> dd_5 [style=solid];
  }
}

```

---

#### Step 19 (Phase 2D-1): Extract `template 0` & Rewire First Copy `[4, 2, 3]`

* **Action (`make_template([4, 2, 3], template_id=None)`):**
1. Clones `4` as **`DD 10`** (`x_1 <= 20` $\to$ `0: DD 2`, `1: DD 3`) in `template_store[0]`.


2. Allocates 4 terminal exit port leaves **`DD 11..14`** (`{o_0}`..`{o_3}`) and redirects `DD 2` and `DD 3`'s outgoing branches to them.


3. Mutates **`DD 4`** in place into box node `4: t<o_0, o_1, o_2, o_3>` wired to `{0: DD 0, 1: DD 1, 2: DD 0, 3: DD 1}`, `next_id = 15`.





```dot
digraph G {
  bgcolor="transparent";
  ranksep=0.45;
  nodesep=0.35;
  node [fontname="Helvetica", fontsize=12, penwidth=1.2];
  edge [fontname="Helvetica", fontsize=10, color="#1E293B", penwidth=1.2];

  subgraph cluster_dt {
    label="Input DT (Copy 1 [4,2,3] Factored)";
    style="rounded,dashed";
    color="#94A3B8";
    __dt_entry__ [shape=point, width=0.01, height=0.01, style=invis];
    __dt_entry__ -> dt_0 [arrowsize=0.8];
    dt_0 [label=<0: <I>x</I><SUB>0</SUB> &le; 0.5>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dt_1 [label=<1: <I>x</I><SUB>1</SUB> &le; 20>, shape=box, style="rounded,filled", fillcolor="#6366F130", color="#4F46E5"];
    dt_2 [label=<2: <I>x</I><SUB>1</SUB> &le; 80>, shape=box, style="rounded,filled", fillcolor="#6366F130", color="#4F46E5"];
    dt_3 [label=<3: {pause}>, shape=none, margin=0.04];
    dt_4 [label=<4: {trickle}>, shape=none, margin=0.04];
    dt_2 -> dt_3 [style=dotted];
    dt_2 -> dt_4 [style=solid];
    dt_5 [label=<5: <I>x</I><SUB>2</SUB> &le; 45>, shape=box, style="rounded,filled", fillcolor="#6366F130", color="#4F46E5"];
    dt_6 [label=<6: {pause}>, shape=none, margin=0.04];
    dt_7 [label=<7: {trickle}>, shape=none, margin=0.04];
    dt_5 -> dt_6 [style=dotted];
    dt_5 -> dt_7 [style=solid];
    dt_1 -> dt_2 [style=dotted];
    dt_1 -> dt_5 [style=solid];
    dt_8 [label=<8: <I>x</I><SUB>1</SUB> &le; 20>, shape=box, style="rounded,filled", fillcolor="#FEF3C7", color="#D97706"];
    dt_9 [label=<9: <I>x</I><SUB>1</SUB> &le; 80>, shape=box, style="rounded,filled", fillcolor="#FEF3C7", color="#D97706"];
    dt_10 [label=<10: <I>x</I><SUB>2</SUB> &le; 45>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dt_11 [label=<11: {trickle}>, shape=none, margin=0.04];
    dt_12 [label=<12: {trickle}>, shape=none, margin=0.04];
    dt_10 -> dt_11 [style=dotted];
    dt_10 -> dt_12 [style=solid];
    dt_13 [label=<13: {fast}>, shape=none, margin=0.04];
    dt_9 -> dt_10 [style=dotted];
    dt_9 -> dt_13 [style=solid];
    dt_14 [label=<14: <I>x</I><SUB>2</SUB> &le; 45>, shape=box, style="rounded,filled", fillcolor="#FEF3C7", color="#D97706"];
    dt_15 [label=<15: {trickle}>, shape=none, margin=0.04];
    dt_16 [label=<16: {fast}>, shape=none, margin=0.04];
    dt_14 -> dt_15 [style=dotted];
    dt_14 -> dt_16 [style=solid];
    dt_8 -> dt_9 [style=dotted];
    dt_8 -> dt_14 [style=solid];
    dt_0 -> dt_1 [style=dotted];
    dt_0 -> dt_8 [style=solid];
  }

  subgraph cluster_dd {
    label="TDD State (Copy 1 -> Box 4, Template 0 Created)";
    style="rounded,dashed";
    color="#94A3B8";
    __dd_entry__ [shape=point, width=0.01, height=0.01, style=invis];
    __dd_entry__ -> dd_9 [arrowsize=0.8];
    dd_9 [label=<9: <I>x</I><SUB>0</SUB> &le; 0.5>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    dd_9 -> dd_4 [style=dotted];
    dd_9 -> dd_8 [style=solid];
    dd_4 [label=<4: <I>t</I>&lang;<I>o</I><SUB>0</SUB>, <I>o</I><SUB>1</SUB>, <I>o</I><SUB>2</SUB>, <I>o</I><SUB>3</SUB>&rang;>, shape=box, style="filled", fillcolor="#6366F130", color="#4F46E5", penwidth=1.5];
    dd_4 -> dd_0 [label=" 0 ", style=dashed, color="#4F46E5"];
    dd_4 -> dd_1 [label=" 1 ", style=dashed, color="#4F46E5"];
    dd_4 -> dd_0 [label=" 2 ", style=dashed, color="#4F46E5"];
    dd_4 -> dd_1 [label=" 3 ", style=dashed, color="#4F46E5"];
    dd_0 [label=<0: {pause}>, shape=none, margin=0.04];
    dd_1 [label=<1: {trickle}>, shape=none, margin=0.04];
    dd_8 [label=<8: <I>x</I><SUB>1</SUB> &le; 20>, shape=box, style="rounded,filled", fillcolor="#FEF3C7", color="#D97706"];
    dd_6 [label=<6: <I>x</I><SUB>1</SUB> &le; 80>, shape=box, style="rounded,filled", fillcolor="#FEF3C7", color="#D97706"];
    dd_7 [label=<7: <I>x</I><SUB>2</SUB> &le; 45>, shape=box, style="rounded,filled", fillcolor="#FEF3C7", color="#D97706"];
    dd_5 [label=<5: {fast}>, shape=none, margin=0.04];
    dd_8 -> dd_6 [style=dotted];
    dd_8 -> dd_7 [style=solid];
    dd_6 -> dd_1 [style=dotted];
    dd_6 -> dd_5 [style=solid];
    dd_7 -> dd_1 [style=dotted];
    dd_7 -> dd_5 [style=solid];

    subgraph cluster_t0 {
      style="rounded,filled,dashed";
      fillcolor="#6366F110";
      color="#4F46E5";
      penwidth=1.0;
      margin=12;
      t0 [label=<<I>t</I>&lang;<I>o</I><SUB>0</SUB>, <I>o</I><SUB>1</SUB>, <I>o</I><SUB>2</SUB>, <I>o</I><SUB>3</SUB>&rang;>, shape=box, style="rounded,filled", fillcolor="#6366F130", color="#4F46E5", penwidth=1.4];
      t0 -> dd_10 [style=dashed, color="#4F46E5"];
      dd_10 [label=<10: <I>x</I><SUB>1</SUB> &le; 20>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
      dd_10 -> dd_2 [style=dotted];
      dd_10 -> dd_3 [style=solid];
      dd_2 [label=<2: <I>x</I><SUB>1</SUB> &le; 80>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
      dd_2 -> dd_11 [style=dotted];
      dd_2 -> dd_12 [style=solid];
      dd_11 [label=<11: {<I>o</I><SUB>0</SUB>}>, shape=none, margin=0.04];
      dd_12 [label=<12: {<I>o</I><SUB>1</SUB>}>, shape=none, margin=0.04];
      dd_3 [label=<3: <I>x</I><SUB>2</SUB> &le; 45>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
      dd_3 -> dd_13 [style=dotted];
      dd_3 -> dd_14 [style=solid];
      dd_13 [label=<13: {<I>o</I><SUB>2</SUB>}>, shape=none, margin=0.04];
      dd_14 [label=<14: {<I>o</I><SUB>3</SUB>}>, shape=none, margin=0.04];
    }
    { rank=same; dd_9 t0; }
  }
}

```

---

#### Step 20 (Phase 2D-2 & Loop Termination): Rewire Second Copy `[8, 6, 7]` & Delete Duplicates

* **Action (`make_template([8, 6, 7], template_id=0)`):**
1. Mutates **`DD 8`** in place into box node `8: t<o_0, o_1, o_2, o_3>` wired to `{0: DD 1, 1: DD 5, 2: DD 1, 3: DD 5}`.


2. Deletes duplicate inner nodes **`DD 6`** and **`DD 7`** from `node_store` via `.pop()`.




* **Outer Loop Termination:** Inner node count drops from `7` to `6` (`9, 4, 8` in main + `10, 2, 3` in `template 0`). Iteration 2 finds `blocks = []` (all remaining predicates are unique), `ncount` remains `6 == ocount`, and the algorithm terminates with the final TDD.



```dot
digraph G {
  bgcolor="transparent";
  ranksep=0.45;
  nodesep=0.35;
  node [fontname="Helvetica", fontsize=12, penwidth=1.2];
  edge [fontname="Helvetica", fontsize=10, color="#1E293B", penwidth=1.2];
  __root_entry__ [shape=point, width=0.01, height=0.01, style=invis];
  __root_entry__ -> 9 [arrowsize=0.8];
  9 [label=<9: <I>x</I><SUB>0</SUB> &le; 0.5>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
  9 -> 4 [style=dotted];
  9 -> 8 [style=solid];
  4 [label=<4: <I>t</I>&lang;<I>o</I><SUB>0</SUB>, <I>o</I><SUB>1</SUB>, <I>o</I><SUB>2</SUB>, <I>o</I><SUB>3</SUB>&rang;>, shape=box, style="filled", fillcolor="#6366F130", color="#4F46E5", penwidth=1.5];
  4 -> 0 [label=" 0 ", style=dashed, color="#4F46E5"];
  4 -> 1 [label=" 1 ", style=dashed, color="#4F46E5"];
  4 -> 0 [label=" 2 ", style=dashed, color="#4F46E5"];
  4 -> 1 [label=" 3 ", style=dashed, color="#4F46E5"];
  0 [label=<0: {pause}>, shape=none, margin=0.04];
  1 [label=<1: {trickle}>, shape=none, margin=0.04];
  8 [label=<8: <I>t</I>&lang;<I>o</I><SUB>0</SUB>, <I>o</I><SUB>1</SUB>, <I>o</I><SUB>2</SUB>, <I>o</I><SUB>3</SUB>&rang;>, shape=box, style="filled", fillcolor="#6366F130", color="#4F46E5", penwidth=1.5];
  8 -> 1 [label=" 0 ", style=dashed, color="#4F46E5"];
  8 -> 5 [label=" 1 ", style=dashed, color="#4F46E5"];
  8 -> 1 [label=" 2 ", style=dashed, color="#4F46E5"];
  8 -> 5 [label=" 3 ", style=dashed, color="#4F46E5"];
  5 [label=<5: {fast}>, shape=none, margin=0.04];
  subgraph cluster_t0 {
    style="rounded,filled,dashed";
    fillcolor="#6366F110";
    color="#4F46E5";
    penwidth=1.0;
    margin=12;
    t0 [label=<<I>t</I>&lang;<I>o</I><SUB>0</SUB>, <I>o</I><SUB>1</SUB>, <I>o</I><SUB>2</SUB>, <I>o</I><SUB>3</SUB>&rang;>, shape=box, style="rounded,filled", fillcolor="#6366F130", color="#4F46E5", penwidth=1.4];
    t0 -> 10 [style=dashed, color="#4F46E5"];
    10 [label=<10: <I>x</I><SUB>1</SUB> &le; 20>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    10 -> 2 [style=dotted];
    10 -> 3 [style=solid];
    2 [label=<2: <I>x</I><SUB>1</SUB> &le; 80>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    2 -> 11 [style=dotted];
    2 -> 12 [style=solid];
    11 [label=<11: {<I>o</I><SUB>0</SUB>}>, shape=none, margin=0.04];
    12 [label=<12: {<I>o</I><SUB>1</SUB>}>, shape=none, margin=0.04];
    3 [label=<3: <I>x</I><SUB>2</SUB> &le; 45>, shape=box, style="rounded,filled", fillcolor="#FFFFFF", color="#1E293B"];
    3 -> 13 [style=dotted];
    3 -> 14 [style=solid];
    13 [label=<13: {<I>o</I><SUB>2</SUB>}>, shape=none, margin=0.04];
    14 [label=<14: {<I>o</I><SUB>3</SUB>}>, shape=none, margin=0.04];
  }
  { rank=same; 9 t0; }
}

```

*(Note on your observation about the template header: `TDDDotExporter` in `tdd_viz.py` draws the template signature `t<o_0, ..., o_3>` as an explicit Graphviz node `t0` with a dashed entry arrow inside `cluster_t0` to mirror the visual style of Figure 3 in the paper, rather than using a Graphviz cluster title `label=`.)*
