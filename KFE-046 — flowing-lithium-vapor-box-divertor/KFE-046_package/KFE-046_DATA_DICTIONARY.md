# Data dictionary, KFE-046

Field definitions for every data file in this package. All values are public-canon anchors, extracted verbatim
from the frozen baseline.

## data/KFE-046_gates.csv  ·  data/KFE-046_gates.json
The public flowing-lithium vapor-box divertor gate roster. One row per gate.

| Column | Type | Description |
|--------|------|-------------|
| `serial` | string | Gate serial, stable across versions (e.g. `BR-L2-A25`, `HX-14`). `BR` = breeder; `HX` = heat-exhaust; `L1` reduced-order, `L2` high-fidelity; `SX`/`CX` fuel-cycle / cross-cutting serials; a suffix letter (e.g. `HX-14b`) marks a cross-check. |
| `machine` | enum | `breeder`. |
| `layer` | string | Evidence layer / family (`L1`, `L2`, `HX`, `SX`, `CX`). |
| `domain` | string | Physics domain (`tritium-transport`, `edge`, `thermofluid`, `containment`, `coatings`, `equilibrium`, `engineering`). |
| `title` | string | The gate's question / result, in plain language. |
| `verdict` | enum | `reproduced` (re-run from frozen inputs and matched) or `deferred` (an engineering risk carried or an open next-fidelity item, named openly). |

## data/KFE-046_retention.csv
The relative steady tritium loss of the four liquid-metal candidates (gate BR-L2-A25). Drives Figure 1.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `candidate` | string | n/a | The liquid-metal candidate (`Li (pure)`, `Li62Sn38`, `PbLi`, `Sn (pure)`). |
| `rel_tritium_loss` | number | - | Steady tritium loss relative to pure lithium (pure Li = 1), from coupled FESTIM/TMAP permeation-retention modelling at 673 K. |
| `selected` | enum | n/a | `yes` for the metal selected by the down-select (lithium), `no` otherwise. |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context (why the candidate is selected or rejected). |

## data/KFE-046_ladder.csv
The peak target heat-flux ladder (gates HX-14, HX-15, BR-SX-09). Drives Figure 2.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `stage` | string | n/a | The mitigation stage (`Conventional attached`, `Super-X attached`, `Super-X + detachment`, `Flowing-Li vapor box`). |
| `peak_heat_flux_MWm2` | number | MW/m^2 | Peak target heat flux at that stage. The detachment stage is the ~10 MW/m^2 steady PFC limit the load is brought below. |
| `kind` | enum | n/a | `unmitigated`, `geometry`, `detached`, or `liquid surface`. |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context. |

## data/KFE-046_inventory.csv
The in-vessel divertor tritium inventory decision (gates BR-SX-09, BR-L2-A25). Drives Figure 3.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `metal` | enum | n/a | `Li` or `Sn`. |
| `term` | string | n/a | The inventory term (`static in-vessel trap (no extraction)`, `in-vessel inventory (in-loop extraction)`, `surface hold-up`). |
| `value_grams` | number | g | The inventory expressed in grams (log axis). The static lithium trap is ~1.3 kg (1300 g); the in-loop lithium inventory is milligram-scale; the tin surface hold-up is ~0.01 g. |
| `label` | string | n/a | The human-readable label as printed on the figure. |
| `contained` | enum | n/a | `yes` if the inventory is contained and recoverable, `no` if it permeates (tin). |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context. |

## data/KFE-046_canonical_anchors.csv
| Column | Type | Description |
|--------|------|-------------|
| `machine` | enum | `breeder`. |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (e.g. `I_p`, `q_par`, `f_rad`, `f_esc`, `t_lag_cold`). `-` if none. |
| `value` | string | Frozen public value (ranges, signs and exponents kept as written, e.g. `-0.30`, `6812`, `2.8 to 6.7`, `<3e-3`). |
| `unit` | string | Unit as written (`MA`, `T`, `m`, `MW`, `GW/m2`, `MW/m2`, `mm`, `kg`, `g`, `s`, `K`, `%`, `-` for dimensionless). |
| `gate` | string | Gate serial the value resolves to. |

## inputs/KFE-046_public_anchors.json
The frozen public-canon anchor deck the record verifies against. `require_present` lists values that MUST appear in
the paper. Grouped `design_point`, `retention_ranking`, `heat_exhaust`, `tritium_inventory`, `supporting_levers`,
`codes`; each anchor carries `value`, `unit`, and `gate`. The DOI field is the headline v2 DOI. The triangularity
value is written with a Unicode minus in the paper and is intentionally omitted from `require_present` to avoid a
false ASCII substring miss.

## figures/KFE-046_figures_index.csv
| Column | Description |
|--------|-------------|
| `figure` | Figure id. |
| `file` | File name(s). |
| `caption` | Caption. |
| `alt` | Alt text. |
| `source_data` | The data file the figure is generated from. |
