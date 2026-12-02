import os, subprocess, platform, sys, argparse, time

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
		else:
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

	def to_dot(self, node, outputf, collapse=True):
		def gendot_rec(pnode, visited=set()):
			t = ""
			v = visited
			if pnode not in visited:
				if pnode.is_leaf():
					if collapse and pnode.label[0] != "t":
						t += f'{pnode.id} [label="{pnode.id} ({len(pnode.label)})",shape=rectangle];\n'
					else:
						t += f'{pnode.id} [label="{pnode.id}: {pnode.label}",shape=rectangle];\n'
				else:
					if pnode.is_template():
						t += f'{pnode.id} [label="{pnode.id}: {pnode.label}",shape=diamond];\n'
					else:
						t += f'{pnode.id} [label="{pnode.id}: {pnode.label}"];\n'

					if len(pnode.children) > 2: # arity greater than binary
						for (b,n) in pnode.children.items():
							t += f'{pnode.id} -> {n.id} [label={b},style=dashed];\n'
					else:
						t += f'{pnode.id} -> {pnode.children[0].id} [style=dotted];\n' # take care: 0/1 opposite than dtcontrol
						t += f'{pnode.id} -> {pnode.children[1].id} [style=filled];\n'

					for (_,n) in pnode.children.items():
						(newt, newv) = gendot_rec(n, v)
						t += newt
						v |= newv

			return (t, {pnode} | v)

		s = 'digraph G {\n'
		s += gendot_rec(node)[0]

		for (i,nt) in self.template_store.items():
			s += f't{i} [label="template {i}",shape=diamond];\n'
			s += f't{i} -> {nt.id} [style=dashed];\n'
			s += gendot_rec(nt)[0]
		s += "}\n"

		with open(outputf, "w") as output:
			output.write(s)

################ node class
class DNode:
	def __init__(self, node_id, label, children=dict()):
		self.id = node_id
		self.label = label
		self.children = children # (branch, node)
		self.template_id = None # set to template_id

	def is_leaf(self):
		return not self.children

	def is_template(self):
		if self.template_id == None:
			return False
		else:
			return True

def dt2dd(dt,tdd):
	def build_rec(dt):
		if dt.is_leaf():
			alist = []
			if isinstance(dt.actual_label, list):
				for a in dt.actual_label:
					alist.append(str(a))
			else:
				alist = [str(dt.actual_label)]
			astring = str(sorted(alist))
			return tdd.find_or_add(astring,dict()) # action nodes don't have children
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
parser.add_argument('--dataset', default="exp", type=str, help='dtControl dataset (e.g., 10rooms, cartpole, helicopter, truck_trailer, traffic_30m')
parser.add_argument('--iso', type=int, default=-1, help='Factor out templates with more than K gain [default: K=infinity, i.e., no factorization]')
parser.add_argument('--tdddot', action='store_true', help='Generate DOT file for resulting template DD and open PDF')
parser.add_argument('--dtdot', action='store_true', help='Generate DOT file for DT and open PDF')

# Parse the arguments
args = parser.parse_args()

aa = AxisAlignedSplittingStrategy()
aa.priority = 1
strategies = [aa]
dt = DecisionTree(strategies, Entropy(), 'Entropy', early_stopping=False)

if os.path.isfile(args.dataset): # read datasets experiments from file
	with open(args.dataset, "r") as einp:
		experiments = [line.rstrip('\n') for line in einp]
else: # otherwise only one experiment
	experiments = [args.dataset]

ename = args.dataset.split('.')[0]
outfile = open(os.path.join(OUTPUT_DIR, f'results_{ename}.txt'), "w")
outfile.write(f"experiment\tDT\tDT inner\tDD\tDD inner\tfactor(DD)\tfactor(DD) inner\n")

for experiment in [ e for e in experiments if len(e)>2 and e[0] != "#" ]:
	print(f"------------- Starting experiment {experiment} ---------------")
	# currently timeout of 3 days
	suite = BenchmarkSuite(
	    timeout=3 * 24 * 3600,
	    output_folder=TREE_DIR,
	    save_folder=os.path.join(OUTPUT_DIR, 'saved_classifiers'),
	    output_type='dot',
	    benchmark_file=os.path.join(OUTPUT_DIR, f'benchmark_{experiment}'),
	    rerun=True,
	)
	suite.add_datasets(['dtcontrol/examples/prism', 'dtcontrol/examples/storm', 'dtcontrol/examples/cps', 'examples/tdd'], include=[experiment])
	outfile.write(f"{experiment}\t")

	print("Constructing DT...")
	time_dt = time.perf_counter()
	suite.benchmark([dt])
	time_dd = time.perf_counter()

	time_start = time.perf_counter()
	if dt.root:
		print(f'DT nodes: {dt.root.num_nodes}, DT inner nodes: {dt.root.num_inner_nodes}')
		outfile.write(f"{dt.root.num_nodes}\t{dt.root.num_inner_nodes}\t")
		print("Starting Template DDs for dtControl...")

		tdd = TDD()
		root = dt2dd(dt.root,tdd)

		ncount = tdd.nodecount(root)
		incount = tdd.nodecount(root, inner=True)
		print(f'DD nodes: {ncount[0]}, DD inner nodes: {incount[0]}, shared: {ncount[1]}')
		outfile.write(f"{ncount[0]}\t{incount[0]}\t")

		timestamp_merge_start = time.perf_counter()

		allncount = tdd.nodecount(root)[0]
		ncount = tdd.nodecount(root, inner=True)[0]
		if args.iso > -1:
			ocount = ncount + 1 # just hack to get the fixpoint computation started
			while ncount < ocount:
				ocount = ncount
				tdd.iso2template(args.iso)
				# count total number of inner nodes
				ncount = tdd.nodecount(root, inner=True)[0]
				allncount = tdd.nodecount(root)[0]
				for (_, tn) in tdd.template_store.items():
					ncount += tdd.nodecount(tn, inner=True)[0]
					allncount += tdd.nodecount(tn)[0]
				# print(f'{len(tdd.node_store)}, {allncount}, {ncount}', end=" ... ", flush=True)
		print(f'TDD nodes: {allncount}, TDD inner nodes: {ncount}')
		outfile.write(f"{allncount}\t{ncount}\n")

		name = os.path.join(TREE_DIR, "Entropy", experiment, "Entropy")
		dd_name = name + "_dd"
		if args.tdddot:
			os.makedirs(os.path.dirname(dd_name), exist_ok=True)
			tdd.to_dot(root, f"{dd_name}.dot")
			open_dot(dd_name)

		if args.dtdot:
			open_dot(name)
	else:
		outfile.write("-\n")
		print(f"{experiment} not found")

	time_end = time.perf_counter()

	print(f"finished in {time_end - time_start} seconds")

# close results txt
outfile.close()
