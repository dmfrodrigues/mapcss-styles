PYTHON=python3

POWER_COMMON = power/common.mapcss power/circuits.mapcss common/zoom.mapcss
UNIFILAR = \
	power/unifilar/unifilar.mapcss \
	power/unifilar/transformer.svg \
	power/unifilar/transformer_winding_delta.svg \
	power/unifilar/transformer_winding_star.svg \
	power/unifilar/transformer_winding_ground_solid.svg \
	power/unifilar/transformer_winding_ground_resistive.svg \
	power/unifilar/shunt_capacitor.svg \
	power/unifilar/power_switch.svg \
	power/unifilar/generator.svg
ARROW_SYMBOLS_DIR = micromapping/strassenraumkarte-neukoelln/mapstyle/symbols/traffic_signs/arrows
ARROW_SYMBOLS = \
	$(ARROW_SYMBOLS_DIR)/left;through.svg \
	$(ARROW_SYMBOLS_DIR)/left.svg \
	$(ARROW_SYMBOLS_DIR)/merge_to_left.svg \
	$(ARROW_SYMBOLS_DIR)/merge_to_right.svg \
	$(ARROW_SYMBOLS_DIR)/right.svg \
	$(ARROW_SYMBOLS_DIR)/through.svg \
	$(ARROW_SYMBOLS_DIR)/through;right.svg \
	micromapping/custom-assets/bus.svg

all: \
	power/unifilar/unifilar.josm.mapcss \
	power/edp/edp.josm.mapcss \
	power/eda/eda.josm.mapcss \
	power/eem/eem.josm.mapcss \
	power/openinframap/openinframap.josm.mapcss \
	micromapping/micromapping.josm.mapcss

watch:
	find . \( -name .git -o -name .venv -o -name __pycache__ \) -prune -o -type f ! -name '*.josm.mapcss' ! -name '*.josm.mapcss.*' -print | entr -n make -B all

power/unifilar/unifilar.josm.mapcss: \
	$(UNIFILAR) \
	preprocess.py
	$(PYTHON) preprocess.py "$<" > "$@"

power/edp/edp.josm.mapcss: \
	power/edp/edp.mapcss \
	power/power.mapcss \
	power/busbar.mapcss \
	common/pixel_per_metre.mapcss \
	$(POWER_COMMON) \
	preprocess.py
	$(PYTHON) preprocess.py "$<" > "$@"

power/eda/eda.josm.mapcss: \
	power/eda/eda.mapcss \
	power/eda/power_switch_remote.svg \
	power/power.mapcss \
	power/busbar.mapcss \
	common/pixel_per_metre.mapcss \
	$(POWER_COMMON) \
	$(UNIFILAR) \
	preprocess.py
	$(PYTHON) preprocess.py "$<" > "$@"

power/eem/eem.josm.mapcss: \
	power/eem/eem.mapcss \
	power/power.mapcss \
	power/busbar.mapcss \
	common/pixel_per_metre.mapcss \
	$(POWER_COMMON) \
	preprocess.py
	$(PYTHON) preprocess.py "$<" > "$@"

power/openinframap/openinframap.josm.mapcss: \
	power/openinframap/openinframap.mapcss \
	$(POWER_COMMON) \
	preprocess.py
	$(PYTHON) preprocess.py "$<" > "$@"

micromapping/micromapping.josm.mapcss: \
	micromapping/micromapping.mapcss \
	micromapping/lanes_and_roadmarks.mapcss \
	common/pixel_per_metre.mapcss \
	common/zoom.mapcss \
	$(subst ;,\;,$(ARROW_SYMBOLS)) \
	preprocess.py
	$(PYTHON) preprocess.py "$<" > "$@"
