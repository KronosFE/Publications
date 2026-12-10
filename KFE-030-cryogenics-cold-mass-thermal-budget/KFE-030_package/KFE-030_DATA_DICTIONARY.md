# Data dictionary, KFE-030

Field definitions for every data file in this package. All values are public-canon anchors, extracted verbatim
from the frozen baseline.

## data/KFE-030_gates.csv  ·  data/KFE-030_gates.json
The public cold-mass / cryogenics gate roster. One row per gate.

| Column | Type | Description |
|--------|------|-------------|
| `serial` | string | Gate serial, stable across versions (e.g. `BR-CX-22`). `BR` = breeder; `CX` = cross-cutting limit / extension case; `BV` = thermal-hydraulic / balance-of-plant; `QS` = a quench-and-stress program serial; `L1` reduced-order, `L2` high-fidelity. |
| `machine` | enum | `breeder`. |
| `layer` | string | Evidence layer: `L1` reduced-order, `L2` high-fidelity. |
| `domain` | string | Physics domain (`cryogenics`, `quench`, `structural`, `neutronics`, `thermal-hydraulics`, `equilibrium`). |
| `title` | string | The gate's question / result, in plain language. |
| `verdict` | enum | `reproduced` (re-run from frozen inputs and matched) or `deferred` (a strengthening or scheduled item named openly, not yet a completed production number). |

## data/KFE-030_budget.csv
The centrepost thermal budget by conductor choice (gate BR-CX-22). Drives Figure 1.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `option` | string | n/a | Conductor choice (`fully resistive`, `hybrid (resistive innermost)`, `fully HTS (REBCO)`). |
| `value` | number | MW | Thermal burden. |
| `unit` | string | n/a | `MW`. |
| `kind` | enum | n/a | `burden` (a centrepost thermal burden). |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context. |

## data/KFE-030_refrigeration.csv
The refrigeration figure of merit by temperature stage (gate BR-CX-22). Drives Figure 2.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `stage` | string | n/a | Temperature stage (`4.5 K cold mass`, `20 K shield`, `80 K shield`). |
| `T_c_K` | number | K | Stage temperature. |
| `carnot_cop` | number | - | Carnot coefficient of performance T_c / (T_h - T_c) with T_h = 300 K. |
| `ideal_penalty_WperW` | number | W/W | Ideal wall-plug power per watt lifted, (T_h / T_c - 1). |
| `real_penalty_WperW` | number | W/W | Real plant specific input power at efficiency fraction 0.25. |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context. |

## data/KFE-030_quench.csv
The cryogenic-structural stress curve and the quench detection operating points (gates QS-09, QS-11). Drives
Figure 3.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `kind` | enum | n/a | `stress` (a point on the combined thermal-plus-EM von Mises curve versus hot-spot temperature) or `limit` (the structural allowable). |
| `T_hot_K` | number | K | Quench hot-spot temperature (blank for the limit row). |
| `sigma_vM_MPa` | number | MPa | Combined thermal + electromagnetic von Mises stress. |
| `SF` | number | - | Safety factor against the 800 MPa allowable (blank where not an operating point). |
| `t_det_s` | number | s | Detection time for the marked operating point (blank for the EM floor and the limit). |
| `label` | string | n/a | Context for the marked points. |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context. |

## data/KFE-030_canonical_anchors.csv
| Column | Type | Description |
|--------|------|-------------|
| `machine` | enum | `breeder` (or `burner` for the single distinct-magnet reference row). |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (e.g. `P_Omega`, `Q_cryo`, `v_NZ`, `T_hot`, `K_IC`). `-` if none. |
| `value` | string | Frozen public value (ranges and signs kept as written, e.g. `-0.30`, `1e-3`). |
| `unit` | string | Unit as written (`MA`, `T`, `m`, `MW`, `W/W`, `cm/s`, `ms`, `s`, `K`, `MPa`, `mm`, `kg`, `kg/s`, `nOhm cm2`, `%`, `x` for a factor, `GJ`). `-` if dimensionless. |
| `gate` | string | Gate serial the value resolves to. |

## inputs/KFE-030_public_anchors.json
The frozen public-canon anchor deck the record verifies against. `require_present` lists values that MUST appear in
the paper. Grouped `design_point`, `conductor_choice`, `cold_mass_budget`, `refrigeration`, `quench`, `relief`,
`structure`; each anchor carries `value`, `unit`, and `gate`. The DOI field is the headline v2 DOI. The
triangularity value is written with a Unicode minus in the paper and is intentionally omitted from
`require_present` to avoid a false ASCII substring miss.

## figures/KFE-030_figures_index.csv
| Column | Description |
|--------|-------------|
| `figure` | Figure id. |
| `file` | File name(s). |
| `caption` | Caption. |
| `alt` | Alt text. |
| `source_data` | The data file the figure is generated from. |
