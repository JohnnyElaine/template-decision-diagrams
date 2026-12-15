import os, subprocess, platform, sys, argparse, time

from pathlib import Path
from tdd_viz import (
	DTDotExporter,
	TDDDotExporter,
	TDDStyleConfig,
	VariableSpec,
	load_tree_from_json,
	render_dot_to_svg,
	render_dot_to_pdf,
)
from dataclasses import replace
# change path to use dtcontrol/ directly (TODO: think of a better solution for this)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "dtcontrol"))

from dtcontrol.benchmark_suite import BenchmarkSuite
from dtcontrol.decision_tree.decision_tree import DecisionTree
from dtcontrol.decision_tree.impurity.entropy import Entropy
from dtcontrol.decision_tree.splitting.axis_aligned import AxisAlignedSplittingStrategy


################ template DD class
class TDD:
	def __init__(self):
		self.root = None
		self.node_store = dict() # (node_id, Node)
		self.template_store = dict() # (template_id, Node)
		self.next_id = 0

	# add node
	def add_node(self, label, children=dict()):
		n = self.node_store[self.next_id] = DNode(self.next_id,label,children)
		self.next_id += 1
		return n

	# checks whether a node already exists, returns node_id
	def find_or_add(self, label, children):
		# simply go through all the nodes with the same label...
		for n in [ n for n in self.node_store.values() if n.label == label and children == n.children ]:
			return n
		cs = set(children.values())
		if len(cs) == 1: # reduce if not relevant decision
			c = cs.pop()
			return c # return only child
		else: # otherwise add a new node
			return self.add_node(label,children)

	# find isomorphic diagrams and turn biggest one into a template
	# TODO: for now, simply assume matching branches (0,1,2,...)
	def iso2template(self, gthresh = 10):
		# safe constraints of node_ids, do not include actions, since they would have been merged already
		constr = { node_id : get_constraint(n.label) for node_id,n in self.node_store.items() if isinstance(get_constraint(n.label), tuple) }
		# make a dict with (node_id, [node_id0,...,node_idk])
		sons = { node_id : [ ni.id for ni in n.children.values() ] for node_id,n in self.node_store.items() if len(n.children.values()) > 0 }
		# print(constr,sons)
		# generate starting partition with same constraints
		# e.g. [ [[2], [16], [22]], [[5], [18]], [[6], [19]] ]
		blocks = dict()
		for (nid,c) in constr.items():
			if c in blocks.keys():
				blocks[c].append(nid)
			else:
				blocks[c]=[nid]
		blocks = [ s for s in blocks.values() if len(s) > 1 ]
		# print(blocks, constr.keys(), "\n\n")

		# go through all the blocks and find maximal subdiagrams that have a second use in future
		def find_max_iso(n, m, visited=set()):
			if n == m or n in visited or m in visited or n not in constr.keys() or m not in constr.keys() or constr[n] != constr[m] or len(sons[n]) != len(sons[m]):
				return ([],[])
			# labels match, recurse
			(niso,miso) = ([n],[m])
			nvisited = visited | {n, m}
			for i in range(len(sons[n])):
				(ni,mi) = find_max_iso(sons[n][i],sons[m][i], nvisited)
				nvisited |= set(ni) | set(mi)
				niso.extend(ni)
				miso.extend(mi)
			return (niso,miso)

		candidates = dict()
		maximal = dict()
		for b in blocks:
			for n in b:
				# TODO other possible heuristics: check whether other candidates would be better (instead increasing)
				# mcand = { m for m in b if m > n }
				mcand = b
				candidates[n] = []
				# histo = dict()
				for m in mcand:
					(niso,miso) = find_max_iso(n,m)
					if len(niso) > 1:
						candidates[n].append((niso,miso))

				# calculate gain
				if len(candidates[n])>0:
					# print(candidates[n])
					# filter all possible maximals
					# maximals[n] = dict()
					done = set()
					maximal[n] = (gthresh, []) # set minimal gain (gain, matched)
					maximal_nodes = -1
					for (i,(naxi,maxi)) in enumerate(candidates[n]):
						if i in done:
							continue
						else:
							done.add(i)
							# TODO: price in the number of outgoing edges
							gaini = set(naxi) | set(maxi) # gaining naxi/maxi benefit from template
							matches = [naxi, maxi]
							for (j,(naxj,maxj)) in list(enumerate(candidates[n]))[i+1:]:
								# if same template without overlapping
								if set(naxi) == set(naxj) and len(set(maxj) & gaini) == 0:
									done.add(j)
									gaini |= set(maxj)
									matches.append(maxj)
							if len(gaini)-len(naxi) > maximal[n][0] or (len(gaini)-len(naxi) == maximal[n][0] and len(naxi) < maximal_nodes):
								# more gain or more sharing
								maximal[n] = (len(gaini)-len(naxi), matches)
								maximal_nodes = len(naxi)
					if maximal_nodes == -1: # no candidate found with more than gthresh gain
						maximal.pop(n)

		# makes a template out of nodelist, with root first node (keep root node)
		# if template_id given, use this template
		def make_template(nodelist, template_id=None):
			root = self.node_store[nodelist[0]]
			if template_id == None: # generate template
				tid = len(self.template_store)
				troot = self.add_node(root.label, root.children)
				self.template_store[tid] = troot
			else:
				tid = template_id
			# set template in place
			root.template_id = tid
			root.label = f"template {tid}"

			leafdict = dict()
			rlist = list()
			for nid in nodelist:
				n = self.node_store[nid]
				for (b,nc) in n.children.items():
					if nc.id not in nodelist:
						if template_id == None: # create action node in new template
							l = self.add_node(f"t{tid}-{len(leafdict)}:{b}")
							# redirect b-child of n to l
							rlist.append((n,b,l))
						# set template outgoing branch
						leafdict[len(leafdict)] = nc

			# redirect leaf nodes if new created template
			if template_id == None:
				for (n,b,l) in rlist:
					n.children[b] = l
			else: # if existing template, then remove old nodes in the node store
				for nid in nodelist[1:]:
					self.node_store.pop(nid)

			# set new children of root node
			root.children = leafdict

			return tid

		if len(maximal) > 0: # found template opportunity
			# sort the maximals
			process_list = [ l for (_, (_, l)) in sorted(maximal.items(), key=lambda item: item[1][0], reverse=True) ][0]
			template = make_template(process_list[0])
			done = set(process_list[0])
			for p in process_list[1:]:
				# print(p, template)
				if len(done & set(p)) == 0: # no overlapping templates please!
					make_template(p,template)
				else:
					print("--- overlapping ---", p, template)

	# count nodes and shared nodes
	def nodecount(self, node, inner=False):
		def count_rec(pnode, visited):
			if pnode in visited:
				if pnode.is_leaf():
					return (0, 0, visited)
				else:
					# print("shared node discovered!", pnode.id, pnode.label)
					return (0, 1, visited) # count only shared inner nodes
			elif pnode.is_leaf():
				if inner:
					return (0, 0, {pnode} | visited) # add n to visited
				else:
					return (1, 0, {pnode} | visited) # add n to visited
			else:
				c = 1
				s = 0
				v = {pnode} | visited
				for (_,n) in pnode.children.items():
					(newc, news, newv) = count_rec(n, v)
					c += newc
					s += news
					v |= newv
				return (c, s, v)
		return count_rec(node, set())

	def to_dot(self, node, outputf, config: TDDStyleConfig | None = None):
		TDDDotExporter(config).export(self, node, outputf)

################ node class
class DNode:
	def __init__(self, node_id, label, children=None, actions=None):
		self.id = node_id
		self.label = label
		self.children = dict(children) if children is not None else {}
		self.actions = list(actions) if actions is not None else []
		self.template_id = None

	def is_leaf(self):
		return not self.children

	def is_template(self):
		return self.template_id != None

def dt2dd(dt,tdd):
	def build_rec(dt):
		if dt.is_leaf():
			alist = [str(a) for a in dt.actual_label] if isinstance(dt.actual_label, list) else [str(dt.actual_label)]
			alist = sorted(alist)
			node = tdd.find_or_add(str(alist), {})
			node.actions = alist
			return node
		else:
			pstring = dt.split.print_c()
			n0 = build_rec(dt.children[1])
			n1 = build_rec(dt.children[0])
			return tdd.find_or_add(pstring,{0:n0, 1:n1})
	tdd.root = build_rec(dt)
	return tdd.root

############ Helpers ###########

# extract a (varnum, float) pair from an axis-aligned constraint "x[varnum] <= float"
def get_constraint(pname):
	if "<=" in pname:
		pstr = pname.split("] <= ")
		sn = int(pstr[0].split("[")[1])
		sf = float(pstr[1])
		return (sn,sf)
	else:
		return pname

# parse CLI --var-names entries supporting "label" or "label:description"
def _parse_cli_var_names(raw: str):
	items = []
	for token in raw.split(","):
		tok = token.strip()
		if ":" in tok:
			lbl, desc = tok.split(":", 1)
			items.append(VariableSpec(label=lbl.strip(), description=desc.strip() or None))
		else:
			items.append(tok)
	return items

# open the PDF of a generated DOT file
def open_dot(name):
	os.system(f"dot -Tpdf {name}.dot -o {name}.pdf")

	if platform.system() == 'Darwin':       # macOS
		subprocess.call(('open', f"{name}.pdf"))
	elif platform.system() == 'Windows':    # Windows
		os.startfile(f"{name}.pdf")
	else:                                   # linux variants
		subprocess.call(('xdg-open', f"{name}.pdf"))

################## Main Program ##################

# output directory for all generated artifacts
OUTPUT_DIR = "out"
TREE_DIR = os.path.join(OUTPUT_DIR, "decision_trees")
os.makedirs(OUTPUT_DIR, exist_ok=True)

# Create the parser
parser = argparse.ArgumentParser(description='Template DDs for dtControl')

# Add arguments
parser.add_argument('--dataset', default="exp", type=str, help='dtControl dataset (e.g., 10rooms, cartpole, helicopter, truck_trailer, traffic_30m)')
parser.add_argument('--iso', type=int, default=-1, help='Factor out templates with more than K gain [default: K=infinity, i.e., no factorization]')
parser.add_argument('--tree-file', type=str, default=None, help='Path to a custom JSON decision tree file (bypasses dtControl training)')
parser.add_argument('--dtdot', action='store_true', help='Generate DOT/PDF for the plain Decision Tree (Entropy.pdf)')
parser.add_argument(
    '--highlight-dt-templates', '--dtdot-hl',
    dest='highlight_dt_templates',
    action='store_true',
    help='Generate DOT/PDF for the Decision Tree with highlighted template subtrees (Entropy_highlighted.pdf)',
)
parser.add_argument('--tdddot', action='store_true', help='Generate DOT/PDF for the Template Decision Diagram (Entropy_dd.pdf)')
parser.add_argument('--slides', action='store_true', help='Shorthand to generate all 3 PDFs (--dtdot --highlight-dt-templates --tdddot)')
parser.add_argument('--label-style', choices=['math', 'code', 'dtcontrol'], default='math', help='Label formatting style for PDFs')
parser.add_argument('--index-offset', type=int, default=None, help='Variable index offset (None = auto-detect 0-based vs 1-based)')
parser.add_argument('--show-ids', action='store_true', help='Show internal node IDs in labels for debugging')
parser.add_argument('--var-names', type=str, default=None, help='Comma-separated variable labels (or label:description) for x[0],x[1],...')
parser.add_argument('--legend', action='store_true', help='Show the variable description legend box (opt-in)')
parser.add_argument('--legend-pos', choices=['top-left', 'top-right', 'none'], default=None, help='Corner position for the variable legend box (implies --legend unless set to none)')
parser.add_argument('--legend-title', type=str, default='Variables', help='Header title inside the variable legend box')
# Parse the arguments
args = parser.parse_args()

aa = AxisAlignedSplittingStrategy()
aa.priority = 1
strategies = [aa]
dt = DecisionTree(strategies, Entropy(), 'Entropy', early_stopping=False)

if args.tree_file:
	experiments = [args.tree_file]
	ename = Path(args.tree_file).stem
elif os.path.isfile(args.dataset): # read datasets experiments from file
	with open(args.dataset, "r") as einp:
		experiments = [line.rstrip('\n') for line in einp]
	ename = args.dataset.split('.')[0]
else: # otherwise only one experiment
	experiments = [args.dataset]
	ename = args.dataset.split('.')[0]

outfile = open(os.path.join(OUTPUT_DIR, f'results_{ename}.txt'), "w")
outfile.write("experiment\tDT\tDT inner\tDD\tDD inner\tfactor(DD)\tfactor(DD) inner\n")

for experiment in [e for e in experiments if len(e) > 2 and e[0] != "#"]:
	exp_name = Path(args.tree_file).stem if args.tree_file else experiment
	print(f"------------- Starting experiment {exp_name} ---------------")
	outfile.write(f"{exp_name}\t")

	if args.tree_file:
		print(f"Loading custom tree from {args.tree_file}...")
		tree_root = load_tree_from_json(args.tree_file)
		outfile.write("-\t-\t")
	else:
		suite = BenchmarkSuite(
		    timeout=3 * 24 * 3600,
		    output_folder=TREE_DIR,
		    save_folder=os.path.join(OUTPUT_DIR, 'saved_classifiers'),
		    output_type='dot',
		    benchmark_file=os.path.join(OUTPUT_DIR, f'benchmark_{experiment}'),
		    rerun=True,
		)
		suite.add_datasets(
		    ['dtcontrol/examples/prism', 'dtcontrol/examples/storm', 'dtcontrol/examples/cps', 'examples/tdd'],
		    include=[experiment],
		)
		print("Constructing DT...")
		suite.benchmark([dt])
		tree_root = dt.root
		if tree_root:
			print(f'DT nodes: {dt.root.num_nodes}, DT inner nodes: {dt.root.num_inner_nodes}')
			outfile.write(f"{dt.root.num_nodes}\t{dt.root.num_inner_nodes}\t")

	time_start = time.perf_counter()
	if tree_root:
		print("Starting Template DDs...")

		tdd = TDD()
		root = dt2dd(tree_root, tdd)

		ncount = tdd.nodecount(root)
		incount = tdd.nodecount(root, inner=True)
		print(f'DD nodes: {ncount[0]}, DD inner nodes: {incount[0]}, shared: {ncount[1]}')
		outfile.write(f"{ncount[0]}\t{incount[0]}\t")

		allncount = tdd.nodecount(root)[0]
		ncount = tdd.nodecount(root, inner=True)[0]
		if args.iso > -1:
			ocount = ncount + 1
			while ncount < ocount:
				ocount = ncount
				tdd.iso2template(args.iso)
				ncount = tdd.nodecount(root, inner=True)[0]
				allncount = tdd.nodecount(root)[0]
				for (_, tn) in tdd.template_store.items():
					ncount += tdd.nodecount(tn, inner=True)[0]
					allncount += tdd.nodecount(tn)[0]
		print(f'TDD nodes: {allncount}, TDD inner nodes: {ncount}')
		outfile.write(f"{allncount}\t{ncount}\n")

		name = os.path.join(TREE_DIR, "Entropy", exp_name, "Entropy")
		dd_name = name + "_dd"
		os.makedirs(os.path.dirname(name), exist_ok=True)

		want_dt = args.dtdot or args.slides
		want_dt_hl = args.highlight_dt_templates or args.slides
		want_tdd = args.tdddot or args.slides

		if want_dt_hl and args.iso < 0:
			print("Note: --highlight-dt-templates requested without --iso; no templates were factored.")

		var_names = None
		if args.var_names:
			var_names = _parse_cli_var_names(args.var_names)
		elif args.tree_file and getattr(tree_root, "var_names", None):
			var_names = tree_root.var_names

		want_legend = (args.legend or args.legend_pos is not None) and args.legend_pos != "none"
		legend_pos = (args.legend_pos or "top-left") if want_legend else "none"

		base_cfg = TDDStyleConfig(
		    label_style=args.label_style,
		    var_index_offset=args.index_offset,
		    show_node_ids=args.show_ids,
		    var_names=var_names,
		    show_legend=want_legend,
		    legend_position=legend_pos,
		    legend_title=args.legend_title,
		)

		# 1. Plain Decision Tree -> Entropy.pdf
		if want_dt:
			cfg_plain = replace(base_cfg, highlight_dt_templates=False)
			DTDotExporter(cfg_plain).export_from_tree(tree_root, f"{name}.dot")
			render_dot_to_pdf(f"{name}.dot")
			render_dot_to_svg(f"{name}.dot")

		# 2. Highlighted Decision Tree -> Entropy_highlighted.pdf
		if want_dt_hl:
			cfg_hl = replace(base_cfg, highlight_dt_templates=True)
			DTDotExporter(cfg_hl).export_from_tree(tree_root, f"{name}_highlighted.dot", tdd=tdd)
			render_dot_to_pdf(f"{name}_highlighted.dot")
			render_dot_to_svg(f"{name}_highlighted.dot")

		# 3. Factored Template Decision Diagram -> Entropy_dd.pdf
		if want_tdd:
			tdd.to_dot(root, f"{dd_name}.dot", config=base_cfg)
			render_dot_to_pdf(f"{dd_name}.dot")
			render_dot_to_svg(f"{dd_name}.dot")
	else:
		outfile.write("-\n")
		print(f"{exp_name} not found")

	time_end = time.perf_counter()
	print(f"finished in {time_end - time_start} seconds")

# close results txt
outfile.close()
