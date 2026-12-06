# Data dictionary, KFE-020

Field definitions for every data file in this package. All values are public-canon anchors, extracted verbatim
from the frozen baseline.

## data/KFE-020_gates.csv  ·  data/KFE-020_gates.json
The public gate roster for the rotation, flow-shear and error-field-correction study. One row per gate.

| Column | Type | Description |
|--------|------|-------------|
| `serial` | string | Gate serial, stable across versions (e.g. `BR-L2-A19`). `BR` = breeder; `CX` = limit/extension case; `BV` = vertical; `CF` = control feature; `-RW` suffix = owed resistive-wall solve; `-FS` suffix = flow-shear sub-gate. |
| `machine` | enum | `breeder`. |
| `layer` | string | Evidence layer: `L2` high-fidelity, `CF` control feature. |
| `domain` | string | Physics domain (`ideal-stability`, `neoclassical`, `flow-shear`, `error-field`, `vertical-stability`, `control`, `disruption`). |
| `title` | string | The gate's question / result, in plain language. |
| `verdict` | enum | `reproduced` (re-run from frozen inputs and matched) or `deferred` (a strengthening item named openly, not yet a completed production number). |

## data/KFE-020_margins.csv
The ideal-MHD margins at the frozen design point. Drives Figure 1.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `gate` | string | n/a | Gate serial. |
| `mode` | string | n/a | Ideal-MHD mode / limit (Troyon, external kink, Mercier, ballooning). |
| `metric` | string | n/a | The quantity tested (beta_N, D_M, alpha). |
| `operating` | number | - | The operating value (for beta-based limits, the operating or band-edge beta_N). |
| `limit` | number | - | The no-wall ideal limit (for beta-based modes). |
| `margin_low` | number | x | Low end of the margin factor (limit / operating). |
| `margin_high` | number | x | High end of the margin factor. |
| `status` | string | n/a | `met`, `binding`, or `stable`. |
| `conditions` | string | n/a | The conditions that make the result hold. |

## data/KFE-020_bootstrap.csv
The first-principles drift-kinetic bootstrap current versus the Sauter closure (gate BR-L2-A16). Drives Figure 2.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `gate` | string | n/a | Gate serial. |
| `r_a` | number | - | Normalized minor radius r/a. |
| `jpar_neo` | number | e n_e c_s | Parallel bootstrap current from NEO (full Fokker-Planck, kinetic electrons). |
| `jpar_sauter` | number | e n_e c_s | Parallel bootstrap current from the Sauter analytic closure. |
| `neo_sauter_ratio` | number | - | The NEO/Sauter ratio (0.811-0.873 in the banana regime). |
| `nu_star_e` | number | - | Electron collisionality (banana regime ~ 0.012). |
| `note` | string | n/a | Context, including the analytic bracket models at r/a 0.6. |

## data/KFE-020_error_field.csv
The 2/1 error-field tolerance stack (gate BR-CX-33). Drives Figure 3.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `gate` | string | n/a | Gate serial. |
| `assembly_mm` | number | mm | Coil-assembly positioning tolerance. |
| `b_r_intrinsic` | number | - | Intrinsic resonant 2/1 field normalized to B_T, from the tolerance stack b_r ~ k(delta_r/R_0), k ~ 0.5. |
| `b_th` | number | - | The 2/1 locked-mode penetration threshold (density-field scaling), ~ 9.8e-4. |
| `margin` | number | x | The tolerance margin b_th / b_r. |
| `note` | string | n/a | Context. |

## data/KFE-020_vertical.csv
The axisymmetric vertical mode and closed-loop arrest parameters (gate BV-03).

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `gate` | string | n/a | Gate serial. |
| `quantity` | string | n/a | Human-readable quantity name. |
| `symbol` | string | n/a | Symbol as written (e.g. `gamma_tau_w`, `K_p`, `pole_fast`). |
| `value` | string | - | Frozen public value (signs kept as written). |
| `unit` | string | n/a | Unit as written (`ms`, `1/s`, `V/m`, `MVA`). `-` if dimensionless. |
| `note` | string | n/a | Context. |

## data/KFE-020_canonical_anchors.csv
| Column | Type | Description |
|--------|------|-------------|
| `machine` | enum | `breeder`. |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (e.g. `beta_N`, `q_95`, `gamma_tau_w`, `b_th`). `-` if none. |
| `value` | string | Frozen public value (ranges and signs kept as written, e.g. `-0.30`, `9.8e-4`). |
| `unit` | string | Unit as written (`T`, `MA`, `m`, `ms`, `%`, `x` for a factor, `1/s`, `V/m`, `MVA`). `-` if dimensionless. |
| `gate` | string | Gate serial the value resolves to. |

## inputs/KFE-020_public_anchors.json
The frozen public-canon anchor deck the record verifies against. `require_present` lists values that MUST appear
in the paper. Grouped `design_point`, `stability_base`, `bootstrap`, `flow_shear`, `error_field`, `vertical`,
`disruption`, `control_layer`; each anchor carries `value`, `unit`, and `gate`. The DOI field is the headline v2
DOI. The triangularity value is written with a Unicode minus in the paper, so `require_present` carries the
unsigned substring `0.30` to avoid a false ASCII miss.

## figures/KFE-020_figures_index.csv
| Column | Description |
|--------|-------------|
| `figure` | Figure id. |
| `file` | File name(s). |
| `caption` | Caption. |
| `alt` | Alt text. |
| `source_data` | The data file the figure is generated from. |
