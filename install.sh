# Artifact installation script
# Template Decision Diagrams (uv version)

# clone dtControl
git clone https://gitlab.com/live-lab/software/dtcontrol.git

# Install dependencies from pyproject.toml / uv.lock into the project environment
uv sync

# put tdd.py in place (deprecated)
#cp tdd.py dtcontrol/

# clone dtControl examples and unzip them
git clone https://gitlab.com/live-lab/software/dtcontrol-examples.git dtcontrol/examples
unzip "dtcontrol/examples/cps/*.zip" -d "dtcontrol/examples/cps"
unzip "dtcontrol/examples/storm/*.zip" -d "dtcontrol/examples/storm"
