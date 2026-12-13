### Title Slide
Template Decision Diagrams for Meta Control and Explainability
Name & Date
# Chapter 1: Motivation
### Recap: Controller
TODO: briefly what a controller is
(e.g. the program adjusting speed for a self-driving vehicle)
### Motivation
**Context:** 
Requirement: Systems must be explainable.
Problem: Controllers are no longer created by hand. 
Instead they are generated using tools, in a process called "Automated Controller Synthesis".
The synthetically generated Controllers work well, but they are not explainable at all.

### Recap: Automated Controller Synthesis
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
Action List -> DT

**Context:** So in an effort to increase explainability, tools like dtControl were developed.
It takes the output of a Synthesis Engine, e.g. an Action List and converts it into DT

### Explainability of DT
Improvement: More better explainablity compared to output of Synthesis Engine
Problem: Large DT is still unexplainable
*Image of gaint DT*

**Context:** While Decision Trees are much more explainable than the output of a Synthesis Engine, when the
Tree reaches a certain size, the additional explainability of the DT is also not enough.

### The solution: Template Decision Diagrams (TDD)
Idea: DT contain duplicate sub-branches. Factor out these duplicates into a template.
Template: like a function with parameters.
*Template showcase*

**Context:** Similar to programming, we can identify duplicate code and factor it out into a function.
Then simply call the function multiple times.
# Chapter 2: Seeing it in action
### Example: Scenario
**Context:** You are the safety inspector for a warehouse robot (AGV).\
The warehouse robot transports and sorts packages.
Evaluate Requirement: Robot does not drive into people.
### Example: DT
agv_speed_controller/Entropy.pdf
### Example: DT (Highlighted)
agv_speed_controller/Entropy_highlighted.pdf
### Example: TDD
agv_speed_controller/Entropy_dd.pdf
### Example: TDD, Why is a standard DD not enough
*agv_speed_controller/Entropy_dd.pdf with failing branches highlighted*

Standard DD: Merge subtrees only when they are 100% identical—same predicates and same leaf actions.

Why They Fail Here:
    Branch 0 ends in (stop, slow, medium)
    Branch 1 ends in (stop, slow, fast)
    Branch 2 ends in (stop, medium, battery_check)

This template feature is called *underspecification*. The template leaves the result open to the caller.

### Who decides the mode of the AGV?
The Meta-Controller

### Recap: Meta Controller
TODO: Evaluate if we need this.
Explain what meta controller is. (Ship analogy, Captain make major decisions, while crew member concentrates on a single task)
*Figure from paper*
# Chapter 3: Technicalities
### How do we actually convert DT -> TDD
Technical Background. Explain the algorithm.

Perhaps give a step by step example. (We can use the PDFs from before and annotate them)

### Benchmark Results
Only include most relevant.
### Limitations and Trade-Offs
**Greedy Heuristic (iso2template):** Finding optimal template factorizations is computationally hard; dtControl uses a greedy isomorphism heuristic controlled by the gain threshold (--iso K).

**TDD not always possible:** As seen with the benchmark, some DTs have no templates to extract.

# Chapter X: Adjacent research (Optional if we have enough time )
### Explaining Control Policies through Predicate Decision Diagrams
**Context:**  A paper by one of the original authors.
### dtControl2+ε: Trading Optimality for Explainability in MDPs via Decision Trees
**Context:** A completely different approach. Here we sacrifice X in order to increase explainabilty.

### Conclusions
We synthesise Controllers
Controllers are not explainable
We tried turning Controllers into DT.
Large DT are still not explainable.
So now we improve upon the concept of DD by turning a DT -> TDD
