PYTHON=python3

all: \
	power/unifilar/unifilar.josm.mapcss \
	power/eda/eda.josm.mapcss

watch:
	find . -type f -name "*.mapcss" | entr make all

%.josm.mapcss: %.mapcss preprocess.py
	$(PYTHON) preprocess.py $< > $@
