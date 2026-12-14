# My MapCSS styles

This repository contains my custom MapCSS styles. They are especially designed for use with JOSM.

## Installation

The compiled styles are published at the following URLs. Add a URL in JOSM's Map Paint Styles preferences to use the style.

| Recommended style name in JOSM | URL                                                                                      |
| ------------------------------ | ---------------------------------------------------------------------------------------- |
| Micromapping                   | https://dmfrodrigues.github.io/mapcss-styles/micromapping/micromapping.josm.mapcss       |
| Power/Unifilar                 | https://dmfrodrigues.github.io/mapcss-styles/power/unifilar/unifilar.josm.mapcss         |
| Power/E-REDES                  | https://dmfrodrigues.github.io/mapcss-styles/power/edp/edp.josm.mapcss                   |
| Power/OpenInfraMap             | https://dmfrodrigues.github.io/mapcss-styles/power/openinframap/openinframap.josm.mapcss |
| Power/EDA                      | https://dmfrodrigues.github.io/mapcss-styles/power/eda/eda.josm.mapcss                   |
| Power/EEM                      | https://dmfrodrigues.github.io/mapcss-styles/power/eem/eem.josm.mapcss                   |

## Contents

- [pdf.mapcss](pdf.mapcss) - A MapCSS style for coloring ways imported from PDFs using the JOSM pdfimport plugin.
- [micromapping/micromapping.mapcss](micromapping/micromapping.mapcss) - Enhances the default JOSM style with road lanes, markings, footways, and crossings.
- [micromapping/neukolln-custom/neukolln.mapcss](micromapping/neukolln-custom/neukolln.mapcss) - Custom street-level rendering with surfaces, trees, and kerbs.
- [power/edp/edp.mapcss](power/edp/edp.mapcss) - Power grid styling using E-REDES voltage colors.
- [power/openinframap/openinframap.mapcss](power/openinframap/openinframap.mapcss) - A standalone power grid style inspired by OpenInfraMap.
- [power/eda/eda.mapcss](power/eda/eda.mapcss) - Azores power grid styling inspired by EDA network maps, with substation diagrams.
- [power/eem/eem.mapcss](power/eem/eem.mapcss) - Power grid styling with voltage-based colors.

### Micromapping

[micromapping/micromapping.mapcss](micromapping/micromapping.mapcss)

| Before                                                   | After                                                                     |
| -------------------------------------------------------- | ------------------------------------------------------------------------- |
| ![Default JOSM rendering](micromapping/docs/default.png) | ![With Micromapping style](micromapping/docs/with-micromapping-style.png) |

This style is especially designed to enhance the micromapping experience by extending the default JOSM rendering with additional details such as road lanes, markings, footways, and crossings.

![Rendering of CREP highway in Maia, Portugal](micromapping/docs/crep-maia.png)

### Power Grid Styles

#### E-REDES / EDP

[power/edp/edp.mapcss](power/edp/edp.mapcss)

This is my favorite style to map the Portuguese power grid. It seamlessly extends the default JOSM rendering with voltage-based colors and other visual cues to accurately represent the E-REDES and EDP networks, without trying to overhaul the whole visual appearance and visual language.

| Close-up of a substation                                           | Intermediate perspective                                    |
| ------------------------------------------------------------------ | ----------------------------------------------------------- |
| ![Close-up of a substation](power/edp/docs/closeup-substation.png) | ![Intermediate perspective](power/edp/docs/perspective.png) |

| Global view                               |
| ----------------------------------------- |
| ![Global view](power/edp/docs/global.png) |

#### OpenInfraMap Inspired Style

[power/openinframap/openinframap.mapcss](power/openinframap/openinframap.mapcss)

This style is inspired by OpenInfraMap. It is meant to be used standalone (with the default JOSM style disabled). It is most interesting as a rendering, but not very useful or practical for everyday mapping tasks.

| Mid-level perspective                                     | Close perspective                                       | Closer perspective                                        |
| --------------------------------------------------------- | ------------------------------------------------------- | --------------------------------------------------------- |
| ![Mid-level perspective](power/openinframap/docs/mid.png) | ![Close perspective](power/openinframap/docs/close.png) | ![Closer perspective](power/openinframap/docs/closer.png) |

| Hydroelectric power plant                                       | Thermoelectric power plant                                        | Wind farms                                      |
| --------------------------------------------------------------- | ----------------------------------------------------------------- | ----------------------------------------------- |
| ![Hydroelectric power plant](power/openinframap/docs/hydro.png) | ![Thermoelectric power plant](power/openinframap/docs/thermo.png) | ![Wind farms](power/openinframap/docs/wind.png) |

#### Eletricidade dos Açores

[power/eda/eda.mapcss](power/eda/eda.mapcss)

This style is inspired in the style used in EDA (Eletricidade dos Açores) documents. The zoomed-out view is tuned for rendering, while the zoomed-in view is tuned for mapping technical details of substation electrical equipment.

| Terceira Island                                 | Details in Ponta Delgada                                      |
| ----------------------------------------------- | ------------------------------------------------------------- |
| ![Terceira Island](power/eda/docs/terceira.png) | ![Details in Ponta Delgada](power/eda/docs/ponta-delgada.png) |

| Close-up of Foros Substation                                         |
| -------------------------------------------------------------------- |
| ![Close-up of Foros Substation](power/eda/docs/subestacao-foros.png) |

#### Empresa de Electricidade da Madeira

[power/eem/eem.mapcss](power/eem/eem.mapcss)

This style is inspired in the style used in EEM (Empresa de Electricidade da Madeira) documents. It is very similar in philosophy to the E-REDES style, in that it is minimally intrusive, building on the default JOSM style and enhancing it with specific visual cues for power infrastructure mapping in the Madeira archipelago.

| Overview of Madeira Archipelago                                 | Close-up of Ribeira Brava                                      |
| --------------------------------------------------------------- | -------------------------------------------------------------- |
| ![Overview of Madeira Archipelago](power/eem/docs/overview.png) | ![Close-up of Ribeira Brava](power/eem/docs/ribeira-brava.png) |
