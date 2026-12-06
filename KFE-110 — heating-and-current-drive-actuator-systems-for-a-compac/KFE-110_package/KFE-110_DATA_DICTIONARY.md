# Data dictionary, KFE-110

Field definitions for every data file in this package. All values are public-canon anchors, extracted verbatim from the
frozen baseline.

## data/KFE-110_gates.csv  ·  data/KFE-110_gates.json
The public acceptance-criteria roster. One row per criterion / result.

| Column | Type | Description |
|--------|------|-------------|
| `serial` | string | Anchor serial, stable across versions (e.g. `BR-L1-A1`, `BR-L2-A6`, `BOM-07`, `BOM-08`, `KX-L1-A21`, `KFE-CF-BR-073`). `BR` = breeder register; `BOM` = balance-of-machine; `KX` = cross-machine reduced-order; `KFE-CF` = control-function workplan. |
| `machine` | enum | `breeder` (all anchors here serve the Hyperion breeder). |
| `domain` | string | Physics / control domain (`bootstrap-current`, `current-drive`, `power-balance`, `electron-cyclotron`, `port-budget`, `impurity-radiation`, `operating-window`, `power-control`, `mix-optimisation`, `efficiency-optimisation`, `deposition-control`, `wall-protection`, `impedance-matching`). |
| `title` | string | The criterion / result, in plain language. |
| `verdict` | enum | `frozen` (a reproduced register anchor) or `staged` (a pre-registered controller bar built to the demonstrated maturity-gate pattern, not yet measured on hardware). |

## data/KFE-110_canonical_anchors.csv
The frozen design-point and H&CD anchors.

| Column | Type | Description |
|--------|------|-------------|
| `machine` | enum | `breeder` or `cross`. |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (e.g. `I_p`, `Q`, `P_fus`, `f_bs`, `I_CD`, `gamma_CD`, `P_CD`, `f_ce`, `B_cp`). `-` if none. |
| `value` | string | Frozen public value (e.g. `9.66`, `3.076`, `85.04`, `0.155`, `8.16`, `0.331`, `118.5`, `224`, `16.84`). |
| `unit` | string | Unit as written (`MA`, `MW`, `-`, `m`, `T`, `GHz`, `MW/ppm`, `dpa/fpy`). |
| `gate` | string | Anchor serial the value resolves to. |

## data/KFE-110_current_budget.csv
The non-inductive current budget (anchors BR-L2-A6, BOM-07). Drives Figure 1 (left).

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `component` | string | n/a | Bootstrap seed, externally driven, or total plasma current. |
| `value_MA` | number | MA | Current (1.50 bootstrap, 8.16 driven, 9.66 total). |
| `kind` | enum | n/a | `bootstrap`, `driven`, or `total` (sets the bar colour). |
| `gate` | string | n/a | Anchor serial. |

## data/KFE-110_power_ledger.csv
The power ledger (anchors BR-L1-A1, BOM-07, BOM-09). Drives Figure 1 (right).

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `quantity` | string | n/a | Fusion power, gain-basis heating, or injected drive power. |
| `value_MW` | number | MW | Power (85.04 fusion, 27.6 heating, 118.5 drive). |
| `kind` | enum | n/a | `fusion`, `heating`, `drive`. |
| `basis` | string | n/a | Plain-language basis. |
| `gate` | string | n/a | Anchor serial. No economic quantity appears. |

## data/KFE-110_cd_efficiency.csv
The current-drive-efficiency relation (anchor BOM-07). Drives Figure 2.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `gamma_CD` | number | 1e20 A W^-1 m^-2 | Normalized drive efficiency (0.20 to 0.40 band). |
| `P_CD_MW` | number | MW | Injected drive power at the fixed 8.16 MA duty (P_CD = n_e20 R_0 I_CD / gamma_CD). |
| `role` | enum | n/a | `design` (0.331, 118.5 MW), `band_low`, `band`, `band_high`. |
| `note` | string | n/a | Plain-language note. |

## data/KFE-110_ech.csv
The electron-cyclotron frequency landscape (anchor BOM-08).

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `label` | string | n/a | The frequency marker (O-mode cutoff f_pe, fundamental f_ce, X-mode R-cutoff f_R, second harmonic). |
| `freq_GHz` | number | GHz | Frequency (180 cutoff, 224 fundamental, 324 R-cutoff, 448 second harmonic). |
| `kind` | enum | n/a | `cutoff` or `resonance`. |
| `note` | string | n/a | Plain-language basis. |

## data/KFE-110_radiation.csv
The impurity-radiation budget (anchor BR-L2-A29). Drives Figure 3.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `species` | string | n/a | Impurity species (tungsten, argon). |
| `L_Z_W_m3` | number | W m^3 | Cooling function at 15 keV (5.7e-32 tungsten, 1.45e-33 argon). |
| `ratio_to_argon` | number | - | Tungsten radiates a factor 39 above argon. |
| `tolerance_MW_per_ppm` | number | MW/ppm | Radiated power per ppm of core concentration (0.19 for tungsten). |
| `T_e_keV` | number | keV | Electron temperature at which L_Z is evaluated. |
| `gate` | string | n/a | Anchor serial. |

## data/KFE-110_window.csv
The admissible current window (anchor KX-L1-A21).

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `quantity` | string | n/a | Window bound, q95 bound, design point, or ceiling. |
| `value` | string | n/a | Frozen value (8.779, 9.656, 2.7, 3.3, 9.66, 3.0, 18.85). |
| `unit` | string | n/a | Unit as written (`MA`, `-`, `dpa/fpy`). |
| `gate` | string | n/a | Anchor serial. |

## data/KFE-110_complement.csv
The four-technology actuator complement (anchors BOM-07, BOM-08, BU-L2-A8).

| Column | Type | Description |
|--------|------|-------------|
| `actuator` | string | The technology (NBI, ECH/ECCD, ICRF, LHCD). |
| `role` | string | Its role in the complement. |
| `governing_physics` | string | The governing equation / mechanism. |
| `design_figure` | string | The design figure (power, count, condition). |
| `gate` | string | Anchor serial. |

## data/KFE-110_controllers.csv
The six real-time controllers and two supporting estimators (KFE-CF workplan).

| Column | Type | Description |
|--------|------|-------------|
| `controller` | string | The controller. |
| `function` | string | What it does. |
| `real_time_class` | enum | `twin` (digital-twin node), `GPU` (accelerator tier), `RT (FPGA)` (fast tier). |
| `acceptance_test` | string | The pre-registered acceptance test. |
| `serial` | string | Control-function serial. |
| `verdict` | enum | `staged` (validated in simulation, not yet on hardware). |

## inputs/KFE-110_public_anchors.json
The frozen public-canon anchor deck the record verifies against. `require_present` lists values that MUST appear in the
paper. Grouped `design_point`, `duty`, `electron_cyclotron`, `impurity`, `port`, `window`, `magnets`, `codes`; each
anchor carries `value`, `unit`, and `gate`. The DOI field is the headline v2 DOI. Generic values (the 8 T on-axis
field, the 2.5 aspect ratio, the 2.0 elongation) are too generic for a substring match and are intentionally omitted
from `require_present`.

## figures/KFE-110_figures_index.csv
| Column | Description |
|--------|-------------|
| `figure` | Figure id. |
| `file` | File name(s). |
| `caption` | Caption. |
| `alt` | Alt text. |
| `source_data` | The data file the figure is generated from. |
