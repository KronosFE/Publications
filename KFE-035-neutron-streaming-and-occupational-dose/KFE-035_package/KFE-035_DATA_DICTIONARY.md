# Data dictionary, KFE-035

Field definitions for every data file in this package. All values are public-canon anchors, extracted verbatim
from the frozen baseline.

## data/KFE-035_gates.csv  ·  data/KFE-035_gates.json
The public neutron-streaming / occupational-dose gate roster. One row per gate.

| Column | Type | Description |
|--------|------|-------------|
| `serial` | string | Gate serial, stable across versions (e.g. `BR-L1-A5`). `BR` = breeder; `BV` = balance-of-plant / full-3-D verification; `BOM` = port/bill-of-materials streaming budget; `KX` = photon / radiation channel; `OUT` = output source term; `L1` reduced-order, `L2` high-fidelity. The lettered sub-serial `BR-L2-A23b` is the per-position staging of `BR-L2-A23`. |
| `machine` | enum | `breeder`. |
| `layer` | string | Evidence layer: `L1` reduced-order, `L2` high-fidelity. |
| `domain` | string | Physics domain (`neutronics`, `radiation`, `equilibrium`). |
| `title` | string | The gate's question / result, in plain language. |
| `verdict` | enum | `reproduced` (re-run from frozen inputs and matched) or `deferred` (a strengthening or scheduled item named openly, not yet a completed production number). |

## data/KFE-035_tbr.csv
The net tritium breeding ratio across geometric fidelity. Drives Figure 1.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `label` | string | n/a | Fidelity stage (`CAD-faithful DAGMC`, `frozen recipe`, `with ports double-null`, `with ports single-null`, `realistic arbiter`) or a reference line (`design floor`, `self-sufficiency`). |
| `value` | number | - | Net tritium breeding ratio. |
| `sigma` | number | - | Statistical uncertainty where reported (CAD-faithful DAGMC only). |
| `kind` | enum | n/a | `result` (a computed breeding ratio), `arbiter` (the pre-ports arbiter), or `reference` (a floor / self-sufficiency line). |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context. |

## data/KFE-035_streaming.csv
The analytic duct-streaming transmission versus aspect ratio. Drives Figure 2.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `L_over_a` | number | - | Duct aspect ratio L/a. |
| `T_LOS` | number | - | Line-of-sight transmission a^2/(a^2 + L^2). |
| `T_straight` | number | - | Straight-duct total, line of sight plus a single-albedo wall-scatter floor (albedo alpha = 0.05). |
| `T_dogleg` | number | - | Dog-leg transmission (alpha a / (L/2))^2, the line of sight broken. |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context. |

## data/KFE-035_activation.csv
The rigorous-two-step specific-activity inventory versus cooling time, by zone. Drives Figure 3.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `zone` | enum | n/a | `first wall` (3 cm Eurofer-97) or `breeder zone` (50 cm Eurofer / Be / Li4SiO4 at 90% Li-6). |
| `t_days` | number | days | Cooling time (shutdown written as 0.001 d for the log axis). |
| `t_label` | string | n/a | Human-readable cooling time (`shutdown`, `1 d`, `100 d`, `1 y`, `100 y`). |
| `activity_Bqkg` | number | Bq/kg | Specific activity. |
| `decay_heat_Wkg` | number | W/kg | Decay heat where reported (blank otherwise). |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Dominant nuclides / context. |

## data/KFE-035_balance.csv
The closed three-dimensional neutron and power balance (BR-OUT-3, BR-L1-A5, KX-L1-A3).

| Column | Type | Description |
|--------|------|-------------|
| `quantity` | string | Human-readable quantity name. |
| `value` | string | Frozen public value (scientific notation kept as written, e.g. `3.009e19`). |
| `unit` | string | Unit as written (`1/s`, `MW`, `n/cm2/s`, `-`). |
| `gate` | string | Gate serial. |
| `note` | string | Context. |

## data/KFE-035_ports.csv
The port budget and the streaming mitigations (BOM-06, register).

| Column | Type | Description |
|--------|------|-------------|
| `quantity` | string | Human-readable quantity name. |
| `value` | string | Frozen public value (signs kept, e.g. `-0.4`). |
| `unit` | string | Unit as written (`m2`, `%`, `cm`, `x`, `m`). |
| `gate` | string | Gate serial. |
| `note` | string | Context. |

## data/KFE-035_canonical_anchors.csv
| Column | Type | Description |
|--------|------|-------------|
| `machine` | enum | `breeder`. |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (e.g. `S_n`, `L_f`, `TBR_sn`, `A_fw_0`, `CR_C`). `-` if none. |
| `value` | string | Frozen public value (ranges and signs kept as written, e.g. `-0.30`, `2.64e14`). |
| `unit` | string | Unit as written (`MA`, `T`, `m`, `MW`, `n/cm2/s`, `Bq/kg`, `W/kg`, `m2`, `%`, `cm`, `x`, `MW/m2`, `1/s`). `-` if dimensionless. |
| `gate` | string | Gate serial the value resolves to. |

## inputs/KFE-035_public_anchors.json
The frozen public-canon anchor deck the record verifies against. `require_present` lists values that MUST appear in
the paper. Grouped `design_point`, `neutron_balance`, `breeding_fidelity`, `port_budget`, `streaming_mitigation`,
`activation_dose`, `waste_class`, `deferred_strengthening`; each anchor carries `value`, `unit`, and `gate`. The DOI
field is the headline v2 DOI. The triangularity value is written with a Unicode minus in the paper and is
intentionally omitted from `require_present` to avoid a false ASCII substring miss.

## figures/KFE-035_figures_index.csv
| Column | Description |
|--------|-------------|
| `figure` | Figure id. |
| `file` | File name(s). |
| `caption` | Caption. |
| `alt` | Alt text. |
| `source_data` | The data file the figure is generated from. |
