# Artifact: Template Decision Diagrams

This repository contains the implementation and reproducibility instructions for the submission

*C. Dubslaff, V. Klös, and J. Päßler:*
*Template Decision Diagrams for Meta Control and Explainability*

Please download *artifact.zip* to have a single file containing all the sources.

## Installing and Running the Experiments
The following steps have to be done prior to run the template DD experiments.
While described for linux systems, they could be established for other
operating systems as well with some basic computer science knowledge. 

### Installation
The `install.sh` lists the commands to be executed. Run `bash install.sh` to
clone dtControl, unzip the experiments (≈1 GB download, ≈14 GB unzipped), 
and install the python package dependencies. In case you wish to have a virtual
environment, please create and activate it beforehand, e.g., by
```
python -m venv .venv 
source .venv/bin/activate
```
Note that on some linux machines `python` might be replaced by `python3` and
that the virtual environment functionality is only supported if virtualenv is
installed.

### Running Experiments
The experiments where divided into two parts. The first part comprises
experiments usually running within seconds, the second part those that take
longer (minutes to hours).
- For all experiments that run within less than 20 seconds, run
    ```
    uv run python dtcontrol/tdd.py --iso 0 --dataset small_experiments.txt
    ```
- For experiments that take more than 3 minutes, run
    ```
    uv run python dtcontrol/tdd.py --iso 0 --dataset large_experiments.txt
    ```
- For single experiments, such as `10rooms`, run    
    ```
    uv run python dtcontrol/tdd.py --iso 0 --dataset 10rooms
    ```

Results are printed and written in a file `results_*_experiments.txt` with *
standing for the dataset name.

## Command Options
The python script supports the following options
- `--dataset experiment`: load the experiment(s):
    - if `experiment` is a prefix of a dtControl experiment, this is run
    - if `experiment` is a filename, all the prefixes are executed in a row
- `--iso K`: factor out templates that gain at least `K` savings in the inner nodes measure
- `--dtdot`: exports a dot file of the dtControl learnt DT,
    translates it towards a pdf and opens it (requires `graphviz`)
- `--tdddot`: exports a dot file of the resulting hierarchical DD (with templates),
    translates it towards a pdf and opens it (requires `graphviz`)

## How to use for presentatioin
1. DT
```
uv run python tdd.py --iso 0 --dtdot --dataset <name>
```
2. DT, mark nodes that will be refactored 
```
uv run python tdd.py --iso 0 --dtdot --highlight-dt-templates --dataset <name> 
```
3. TDD
```
uv run python tdd.py --iso 0 --tdddot --dataset <name>
```

### Create custom slides
```
uv run python tdd.py --tree-file slide_example.json --iso 0 --slides
```
