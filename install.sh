# Artifact installation script
# Template Decision Diagrams

# clone dtControl
git clone https://gitlab.com/live-lab/software/dtcontrol.git
pip install -r requirements.txt

# put tdd.py in place
cp tdd.py dtcontrol/

# clone dtControl examples and unzip them
git clone https://gitlab.com/live-lab/software/dtcontrol-examples.git dtcontrol/examples
unzip "dtcontrol/examples/cps/*.zip" -d "dtcontrol/examples/cps"
unzip "dtcontrol/examples/storm/*.zip" -d "dtcontrol/examples/storm"