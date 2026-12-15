### Title Slide
Template Decision Diagrams for Meta Control and Explainability
Name & Date
xAI

Image: intro_roadmap.dot

# Chapter 1: Motivation
### Recap: Controller
TODO: briefly what a controller is
(e.g. the program adjusting speed for a self-driving vehicle)
### Motivation
Image: motivation.dot

**Context:** 
Cyber-Phsical systems often utilize Controllers
These Controllers are no longer created by hand. Instead they are generated using tools, in a process called "Automated Controller Synthesis".
New Requirement: Systems must be explainable.
The synthetically generated Controllers work well, but they are not explainable at all.

### Recap: Automated Controller Synthesis
Image: synthesis_pipeline.dot
Specifications + Environment --> Synthesis Engine (PRISM) --> Action List

Action List could look like this
```
(x0,y0,z0):action0
(x1,y1,z1):action1
(x2,y2,z2):action2
(x3,y3,z3):action3
...
```
i.e. for a given state s, choose an action a.

Having 10 000+ entries like this, is impossible to understand (for a human)

### Introduction: dtControl
Image: dtcontrol_into.dot

**Context:** So in an effort to increase explainability, tools like dtControl were developed.
It takes the output of a Synthesis Engine, e.g. an Action List and converts it into DT

### Explainability of DT
Improvement: More better explainablity compared to output of Synthesis Engine
Problem: Large DT is still unexplainable
*Image of gaint DT* Find a fitting experiment for this.

**Context:** While Decision Trees are much more explainable than the output of a Synthesis Engine, when the
Tree reaches a certain size, the additional explainability of the DT is also not enough.

### The solution: Template Decision Diagrams (TDD)
Image: template_definition.dot

Idea: DT contain duplicate decision logic. Factor out these duplicates into a template.
Template: like a function with parameters. 
Box Node: Usage of a template

**Context:** Similar to programming, we can identify duplicate code and factor it out into a function.
Then simply call the function multiple times.

Function definition --> Template
Function call --> Box Node
# Chapter 2: Seeing it in action
### Example: Scenario
Image1: agv_scenario.dot
Image2 (AGV): https://www.motiontech.co.uk/_next/image?url=https%3A%2F%2Fproduction-motion-static.ams3.cdn.digitaloceanspaces.com%2FAGV_Forklift_Transporting_Pallets_in_a_Warehouse_d7f290b729.png&w=3840&q=85

**Context:** You are the safety inspector for a warehouse robot (AGV).\
The warehouse robot transports and sorts packages.
Evaluate Requirement: Robot does not drive into people.

### Example: DT
Image: agv_speed_controller/Entropy.svg

**Context:** Explain generally how these DT operates. Give an example of a branch.

### Example: DT (Highlighted)
Image: agv_speed_controller/Entropy_highlighted.svg

**Context:** Identifying duplicate structures.

### Example: DT (Highlighted), What about standard DD?
Image:  *agv_speed_controller/Entropy_highlighted.svg with failing branches highlighted*

**Context:**
Standard DD: Merge subtrees only when they are 100% identical—same predicates and same leaf actions.
We have different leaf actions here.

Why They Fail Here:
    Branch 0 ends in (stop, slow, medium)
    Branch 1 ends in (stop, slow, fast)
    Branch 2 ends in (stop, medium, battery_check)
    
### Example: TDD
Image: agv_speed_controller/Entropy_dd.svg

**Context:** The resulting TDD.
This template feature is called *underspecification*. The template leaves the result open to the caller, thus we can extract the duplicate
sub-trees.

### Who decides the mode of the AGV?
The Meta Control System (A Controller that controls controllers).
*Figure 2 from paper*
* **Managing Subsystem:** Chooses the AGV's active **mode**
* **Managed Subsystem:** Executes low-level **speed & safety** control
* **Feedback Loop:** Monitors status --> adapts mode dynamically
* **Self-Adaptive System:** Controller & Meta-Controller influence each other.

**Context:** You might have noticed that the Controller changes its decision based on the mode it is currently in.
But the question arises, who decides the current active mode? --> The Meta Control System, i.e. a Controller that controls another controller.

Ship analogy: Captain (Meta Controller) makes high level decisions, while crew members (Managed Controller) concentrates on a single task).
The crew than relays important information back to the captain, which makes him adjust his decisions. This is called a self-adaptive system.

# Chapter 3: Technicalities
### How do we actually convert DT -> TDD (1)
Problem: Refactoring DT into an optimal TDD is an NP-Hard problem.
So we rely on 2 Greedy Algorithms.
1. DT -> reduced DD
Paper implement a naive heuristic:
iteratively: Factor out largest possible sub-tree
stop if there are no more duplicates to factor out.

### How do we actually convert DT -> TDD (2)
#### step-by-step explanation:
#### Phase 1
DT -> reduced DD. (Reduced DD: A DD that cannot be reduced further, i.e. without redundancy)

This is done using Post order Tree Traversal.

**Bottom up approach**
2. Perform a Post order Tree Traversal. (Post Order Traversal (1) left subtree, (2) right subtree, (3) node itself)

#### Phase 2

### Benchmark Results
Image: benchmarks_table.dot

**Context:** 
* **CPS / Control (Cyber-Physical Systems):** Controllers operating continuous physical dynamics—such as temperature regulation (`10rooms`), highway cruise control (`traffic 30m`), flight dynamics (`aircraft`), vehicle steering (`truck trailer`), and power converters (`dcdc`).
* **Planning / MDP (Markov Decision Processes):** Discrete sequential decision-making and probabilistic planning problems where an agent navigates uncertain transitions to reach a goal—such as routing (`cdrive`, `triangle-tireworld`) and scheduling (`elevators`).
* **Protocol / MDP:** Distributed communication, consensus, and mutual-exclusion algorithms modeled probabilistically to verify correctness and liveness under concurrency—such as `pnueli-zuck` (mutual exclusion).

### Limitations and Trade-Offs
- **Greedy Heuristic (`iso2template`)**
  - Optimal factorization is computationally hard (NP-hard).
  - Uses a greedy isomorphism search governed by a **gain threshold**—balancing tree compression against template complexity.

- **Not Always Applicable**
  - Requires repeated, structurally identical decision subtrees.
  - When branches are completely unique (e.g., `dcdc`, `pacman`), TDDs gracefully fall back to standard DDs (**0% overhead**).

# Chapter 4: Thoughts and alternatives
### More Explainable?
Image: explainability_metrics.dot

**Context:**
* **No Universal Metric:** Explainability lacks a single standardized definition or score.
* **Paper's Proxy (`# Nodes`):** Fewer nodes reduce visual clutter—but introduce indirection (jumping between template calls and definitions).
* **Subjective & Open:** Human comprehension depends on domain context and cognitive load $\rightarrow$ **user studies & richer metrics needed**.


**Contenxt:** Is this approach actually more explainable? There is no definitive metric to measure explainability.
In this paper the number of nodes was used as the metrics, but there are many different metrics available to use as a measure.
Ultimately explainability is also heavily subjective. So this is another area where more research is needed.

### Explaining Control Policies through Predicate Decision Diagrams
**Context:**  A paper by one of the original authors.
### dtControl2+ε: Trading Optimality for Explainability in MDPs via Decision Trees
**Context:** A completely different approach. Here we sacrifice X in order to increase explainabilty.

# Chapter 5: Finale
### What we learned today
1. We synthesise Controllers
2. Controllers are not explainable
3. We tried turning Controllers into DT.
4. Large DT are still not explainable.
5. So now we improve upon the concept of DD by turning a DT -> TDD

### Discussion
