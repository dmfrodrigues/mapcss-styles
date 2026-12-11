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
ARROW_SYMBOLS_DIR = micromapping/neukolln-custom/mapstyle/symbols/traffic_signs
ARROW_SYMBOLS = \
	$(ARROW_SYMBOLS_DIR)/arrows/forward/left;through.svg \
	$(ARROW_SYMBOLS_DIR)/arrows/forward/left.svg \
	$(ARROW_SYMBOLS_DIR)/arrows/forward/merge_to_left.svg \
	$(ARROW_SYMBOLS_DIR)/arrows/forward/merge_to_right.svg \
	$(ARROW_SYMBOLS_DIR)/arrows/forward/right.svg \
	$(ARROW_SYMBOLS_DIR)/arrows/forward/through.svg \
	$(ARROW_SYMBOLS_DIR)/arrows/forward/through;right.svg \
	$(ARROW_SYMBOLS_DIR)/arrows/backward/left;through.svg \
	$(ARROW_SYMBOLS_DIR)/arrows/backward/left.svg \
	$(ARROW_SYMBOLS_DIR)/arrows/backward/merge_to_left.svg \
	$(ARROW_SYMBOLS_DIR)/arrows/backward/merge_to_right.svg \
	$(ARROW_SYMBOLS_DIR)/arrows/backward/right.svg \
	$(ARROW_SYMBOLS_DIR)/arrows/backward/through.svg \
	$(ARROW_SYMBOLS_DIR)/arrows/backward/through;right.svg \
	$(ARROW_SYMBOLS_DIR)/road_marking/bus.svg

all: \
	power/unifilar/unifilar.josm.mapcss \
	power/edp/edp.josm.mapcss \
	power/eda/eda.josm.mapcss \
	power/eem/eem.josm.mapcss \
	power/openinframap/openinframap.josm.mapcss \
	micromapping/neukolln-custom/lanes_and_roadmarks.josm.mapcss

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

micromapping/neukolln-custom/lanes_and_roadmarks.josm.mapcss: \
	micromapping/neukolln-custom/lanes_and_roadmarks.mapcss \
	common/pixel_per_metre.mapcss \
	common/zoom.mapcss \
	$(subst ;,\;,$(ARROW_SYMBOLS)) \
	preprocess.py
	$(PYTHON) preprocess.py "$<" > "$@"
