PYTHON=python3

all: \
	power/unifilar/unifilar.josm.mapcss \
	power/edp/edp.josm.mapcss \
	power/eda/eda.josm.mapcss \
	power/openinframap/openinframap.josm.mapcss

watch:
	find . -type f -name "*.mapcss" | entr make -B all

%.josm.mapcss: %.mapcss preprocess.py
	$(PYTHON) preprocess.py $< > $@
