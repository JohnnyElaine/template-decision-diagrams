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
The Python script (`dtcontrol/tdd.py`) supports the following options:
- `--dataset experiment`: load the experiment(s):
  - if `experiment` is a prefix of a dtControl experiment, that experiment is run
  - if `experiment` is a filename, all listed prefixes are executed in a row
- `--tree-file path`: load a custom decision tree from a JSON file (e.g., `input/dt/agv_speed_controller.json`) instead of a dtControl benchmark dataset
- `--iso K`: factor out templates that achieve at least `K` savings in the inner-node count measure
- `--dtdot`: export a `.dot` file of the dtControl-learned DT, render it to PDF, and open it (requires `graphviz`)
- `--dtdot-hl`: export a `.dot` file of the DT with isomorphic template subtrees highlighted, render it to PDF, and open it (requires `graphviz`)
- `--tdddot`: export a `.dot` file of the resulting hierarchical Template DD, render it to PDF, and open it (requires `graphviz`)
- `--slides`: generate presentation-ready figures (DT, highlighted DT, and TDD) from the input tree
- `--legend`: include a legend explaining node types, edge styles, and color coding in generated figures
- `--show-ids`: display internal node IDs on diagram nodes (useful for step-by-step walkthroughs and debugging)

## How to Use for Presentation

### Export Benchmark Diagrams as PDFs
Generate all 3 PDF files (DT, highlighted DT, and TDD) for the `triangle-tireworld.9` experiment:
```bash
uv run python dtcontrol/tdd.py --dataset triangle-tireworld.9 --iso 0 --dtdot --dtdot-hl --tdddot
```

Generate the DT PDF for the `rectangle-tireworld.11` experiment:
```bash
uv run python dtcontrol/tdd.py --dataset rectangle-tireworld.11 --iso 0 --dtdot
```

### Create DT / Highlighted DT / TDD Slides from JSON
Introduction to TDD:
```bash
uv run python dtcontrol/tdd.py --tree-file input/dt/agv_speed_controller.json --iso 0 --slides
```

Meta Controller:
```bash
uv run python dtcontrol/tdd.py --tree-file input/dt/agv_meta_controller.json --iso 0 --slides --legend
```

Worked Example (corresponds to the `.dot` files in `input/other/worked_example/`):
```bash
uv run python dtcontrol/tdd.py --tree-file input/dt/ev_charger_woked_example.json --iso 0 --slides --show-ids
```

### Conceptual Figures for Slides
Render a single `.dot` file to SVG or PDF:
```bash
dot -Tsvg intro_roadmap.dot -o intro_roadmap.svg
dot -Tpdf intro_roadmap.dot -o intro_roadmap.pdf
```

Render all conceptual figures to SVG at once:
```bash
bash input/other/render_all_svg.sh
```

### Full Step-by-Step Worked Example
Render all step-by-step worked-example figures to SVG:
```bash
bash input/other/worked_example/render_all_svg.sh
```
