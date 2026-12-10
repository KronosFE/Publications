# Data dictionary, KFE-012

Field definitions for every data file in this package. All values are public-canon anchors, extracted verbatim
from the frozen baseline.

## data/KFE-012_neo_bootstrap.csv
The per-surface drift-kinetic NEO bootstrap current against the Sauter analytic value. Drives Figure 1 and Table 1.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `r_a` | number | - | Normalised minor radius r/a of the evaluation surface. |
| `j_neo_code` | number | j/B_unit | NEO drift-kinetic parallel bootstrap current, code units. |
| `j_sauter_code` | number | j/B_unit | Sauter analytic parallel bootstrap current, code units. |
| `neo_to_sauter` | number | - | Ratio NEO / Sauter (the headline). |
| `nu_1` | number | - | NEO normalised electron collision frequency nu_ee/(c_s/a). |
| `f_t` | number | - | NEO-computed trapped-particle fraction; blank where not reported. |
| `gate` | string | n/a | Gate serial (BR-L2-A16). |

## data/KFE-012_model_bracket.csv
The analytic-model comparison at r/a = 0.6. Drives Figure 2.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `model` | string | n/a | Model name (Hirshman-Hinton banana limit, NEO, modified-Sauter, Koh, Sauter). |
| `j_bootstrap_code` | number | j/B_unit | Parallel bootstrap current at r/a 0.6, code units. |
| `role` | string | n/a | The model's role in the bracket. |
| `gate` | string | n/a | Gate serial (BR-L2-A16). |

## data/KFE-012_impurity_cooling.csv
The ADAS collisional-radiative cooling functions and the tungsten radiated-power headroom. Drives Figure 3.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `species` | string | n/a | Impurity species (tungsten, argon). |
| `L_z_W_m3_15keV` | number | W.m3 | Cooling function at the 15 keV core. |
| `mean_charge` | number | - | Mean charge <Z> (tungsten only). |
| `sensitivity_MW_per_ppm` | number | MW/ppm | Radiated-power sensitivity per ppm of the species (tungsten). |
| `tolerable_ppm` | number | ppm | Concentration ceiling that keeps the add-on acceptable (tungsten). |
| `addon_MW_at_ceiling` | number | MW | Radiated-power add-on at the ceiling (tungsten). |
| `gate` | string | n/a | Gate serial (BR-L2-A29). |
| `note` | string | n/a | Context. |

## data/KFE-012_gates.csv  ·  data/KFE-012_gates.json
The public neoclassical gate roster for this study. One row per gate.

| Column | Type | Description |
|--------|------|-------------|
| `serial` | string | Gate serial, stable across versions (e.g. `BR-L2-A16`). `BR` = breeder. |
| `machine` | enum | `breeder`. |
| `layer` | string | Evidence layer: `L1` reduced-order · `L2` high-fidelity. |
| `domain` | string | Physics domain (`transport`, `reduced-order`, `anchor`). |
| `title` | string | The gate's question / result, in plain language. |
| `verdict` | enum | `reproduced` (re-run from frozen inputs and matched) or `deferred` (a strengthening item named openly, not yet a completed production number). |

## data/KFE-012_canonical_anchors.csv
| Column | Type | Description |
|--------|------|-------------|
| `machine` | enum | `breeder`. |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (e.g. `I_p`, `f_t_06`, `L_z_W`). `-` if none. |
| `value` | string | Frozen public value (ranges kept as written). |
| `unit` | string | Unit as written (`W.m3` = watt metre-cubed, `MW/ppm`, `j/B_unit` = code-unit current). `-` if dimensionless. |
| `gate` | string | Gate serial the value resolves to. |

## inputs/KFE-012_public_anchors.json
The frozen public-canon anchor deck the record verifies against. `require_present` lists values that MUST appear
in the paper. Grouped `design_point`, `bootstrap`, `trapped_fraction`, `poloidal_flow`, `impurity_screening`;
each anchor carries its gate. The DOI field is the headline v2 DOI.

## figures/KFE-012_figures_index.csv
| Column | Description |
|--------|------|
| `figure` | Figure id. |
| `file` | File name(s). |
| `caption` | Caption. |
| `alt` | Alt text. |
| `source_data` | The data file the figure is generated from. |
