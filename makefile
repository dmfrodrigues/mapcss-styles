
PYTHON=python3

%.josm.mapcss: %.mapcss preprocess.py
	$(PYTHON) preprocess.py $< > $@
