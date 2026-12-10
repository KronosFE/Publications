# Data dictionary, KFE-018

Field definitions for every data file in this package. All values are public-canon anchors, extracted verbatim
from the frozen baseline.

## data/KFE-018_gates.csv  ·  data/KFE-018_gates.json
The public current-sustainment gate roster. One row per gate.

| Column | Type | Description |
|--------|------|-------------|
| `serial` | string | Gate serial, stable across versions (e.g. `BR-L2-A16`). `BR` = breeder; `CX` = limit/extension or cross-cutting case; `-FP` suffix = owed full-profile drift-kinetic solve. |
| `machine` | enum | `breeder`. |
| `layer` | string | Evidence layer: `L1` reduced-order · `L2` high-fidelity. |
| `domain` | string | Physics domain (`design-point`, `bootstrap`, `bootstrap-first-principles`, `current-balance`, `transport`). |
| `title` | string | The gate's question / result, in plain language. |
| `verdict` | enum | `reproduced` (re-run from frozen inputs and matched), `derived` (a closed-form consequence of the reproduced anchors), or `deferred` (a strengthening item named openly, not yet a completed production number). |

## data/KFE-018_current_balance.csv
The global steady-state current balance (gates BR-L2-A6, BR-CX-07). Drives Figure 1.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `component` | enum | n/a | `bootstrap` (self-generated), `driven` (external non-inductive), or `total`. |
| `current_MA` | number | MA | The component current (1.50 + 8.16 = 9.66 MA). |
| `fraction` | number | - | Fraction of the total plasma current. |
| `note` | string | n/a | Context. |

## data/KFE-018_bootstrap_profile.csv
The first-principles bootstrap current by flux surface (gate BR-L2-A16). Drives Figure 2.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `r_over_a` | number | - | Normalised minor radius of the flux surface. |
| `nu_star_e` | number | - | Electron collisionality (banana regime throughout). |
| `j_neo_MA_m2` | number | MA m^-2 | Bootstrap parallel current density j_par/B_unit from the NEO drift-kinetic solve (B_unit about 16 T). |
| `j_sauter_MA_m2` | number | MA m^-2 | The same quantity from the Sauter closure. |
| `neo_over_sauter` | number | - | Ratio of NEO to Sauter (NEO sits below Sauter at low collisionality). |
| `f_t` | number | - | Effective trapped fraction at the local inverse aspect ratio. |
| `note` | string | n/a | Context. |

## data/KFE-018_power_sensitivity.csv
Required non-inductive drive power versus bootstrap fraction at fixed aggregate efficiency (gate BR-CX-07). Drives
Figure 3.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `f_bs` | number | - | Bootstrap fraction (the frozen Sauter value 0.155 and the two plausible band edges 0.075 and 0.282). |
| `P_CD_MW` | number | MW | Required drive power P_CD = n_e20 R_0 I_p (1 - f_bs) / gamma_eff; higher at lower bootstrap. |
| `band` | string | n/a | `frozen`, `crude-NEO-low`, or `peaked-pressure-high`. |
| `note` | string | n/a | Context. |

## data/KFE-018_canonical_anchors.csv
| Column | Type | Description |
|--------|------|-------------|
| `machine` | enum | `breeder`. |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (e.g. `f_bs`, `gamma_eff`, `Psi_p`, `tau_ramp`). `-` if none. |
| `value` | string | Frozen public value (ranges and signs kept as written, e.g. `-0.30`, `4.0e20`). |
| `unit` | string | Unit as written (`MA`, `MW`, `T`, `m`, `s`, `%`, `keV`, `GHz`, `uH`, `Wb`). `-` if dimensionless. |
| `gate` | string | Gate serial the value resolves to. |

## inputs/KFE-018_public_anchors.json
The frozen public-canon anchor deck the record verifies against. `require_present` lists values that MUST appear
in the paper. Grouped `design_point`, `current_balance`, `bootstrap_first_principles`, `drive_mix`,
`solenoid_free_ramp`, `sensitivity`, `deferred_strengthening`; each anchor carries `value`, `unit`, and `gate`.
The DOI field is the headline v2 DOI. The triangularity value is written with a Unicode minus in the paper and is
intentionally omitted from `require_present` to avoid a false ASCII substring miss.

## figures/KFE-018_figures_index.csv
| Column | Description |
|--------|-------------|
| `figure` | Figure id. |
| `file` | File name(s). |
| `caption` | Caption. |
| `alt` | Alt text. |
| `source_data` | The data file the figure is generated from. |
