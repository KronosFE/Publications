# Data dictionary, KFE-039

Field definitions for every data file in this package. All values are public-canon anchors, extracted verbatim
from the frozen baseline.

## data/KFE-039_gates.csv  ·  data/KFE-039_gates.json
The public blanket / neutron-multiplier down-select gate roster. One row per gate.

| Column | Type | Description |
|--------|------|-------------|
| `serial` | string | Gate serial, stable across versions (e.g. `BR-L2-A7`). `BR` = breeder; `L1` reduced-order, `L2` high-fidelity; `A#` an analysis serial; `SX` a systems/thermal serial; `V` / `BV` a balance-of-vessel serial; `OUT-#` an export/output-scale re-run; `HX-02` the radial-budget and coverage gate. |
| `machine` | enum | `breeder`. |
| `layer` | string | Evidence layer: `L1` reduced-order, `L2` high-fidelity. |
| `domain` | string | Physics domain (`neutronics`, `fuel-cycle`, `thermal-hydraulics`, `equilibrium`). |
| `title` | string | The gate's question / result, in plain language. |
| `verdict` | enum | `reproduced` (re-run from frozen inputs and matched) or `deferred` (a strengthening or scheduled item named openly, not yet a completed production number). |

## data/KFE-039_ladder.csv
The one-dimensional net TBR by blanket and neutron-multiplier concept (gates BR-L2-A7, BR-L2-A11h, BR-L2-A7u) plus
the self-sufficiency bar and the resolved three-dimensional CAD points. Drives Figure 1.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `concept` | string | n/a | Blanket / multiplier concept, the self-sufficiency bar, or a resolved three-dimensional CAD point. |
| `order` | integer | n/a | Ordinal position along the ladder (blank for the bar and resolved rows). |
| `tbr_1d` | number | - | One-dimensional net tritium breeding ratio (or the bar value, or the resolved three-dimensional value). |
| `kind` | enum | n/a | `concept` (a ladder point), `bar` (the self-sufficiency bar) or `resolved` (an as-drawn three-dimensional CAD point). |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context. |

## data/KFE-039_breeder_form.csv
The breeder-form down-select: thermal-hydraulics, the tritium-retention ladder, the permeation-barrier ladder and
the heat-removal loops (gates BR-SX-15, BR-SX-03, BV-06). Drives Figure 2.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `axis` | enum | n/a | `thermal` (peak structure temperature), `barrier` (tritium-retention orders of magnitude relative to lithium), `barrier_prf` (permeation-reduction-factor ladder) or `loop` (heat-removal loop). |
| `item` | string | n/a | The candidate breeder form, coating, or loop. |
| `value` | string | mixed | The frozen value (degC for thermal, orders of magnitude for barrier, PRF for coatings, MW for loops; a material name where no number applies). |
| `unit` | string | n/a | `degC`, `orders`, `PRF`, or `MW`. |
| `verdict` | enum | n/a | `pass`, `limit`, `over-limit` (thermal) or `best`, `mid`, `worst`, `coating`, `loop`. |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context. |

## data/KFE-039_coverage.csv
The coverage discount and the honest three-dimensional resolution (gate HX-02, BR-L1-A5). Drives Figure 3.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `recipe` | string | n/a | Blanket recipe (`literal packed`, `solid-Be lever`, `advanced stack`) or a resolved three-dimensional CAD point. |
| `tbr_1d` | number | - | One-dimensional net TBR of the recipe (blank for a resolved row). |
| `net_at_fcov087` | number | - | Device-integrated net TBR at the nominal coverage fraction f_cov = 0.87 (equals 0.87 times tbr_1d), or the resolved three-dimensional value. |
| `fcov_for_tbr105` | number | - | Breeding coverage fraction the recipe needs to reach the 1.05 self-sufficiency value (blank for a resolved row). |
| `kind` | enum | n/a | `lever` (a one-dimensional recipe scaled by coverage) or `resolved` (an as-drawn three-dimensional CAD point with coverage folded in). |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context. |

## data/KFE-039_canonical_anchors.csv
| Column | Type | Description |
|--------|------|-------------|
| `machine` | enum | `breeder`. |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (e.g. `TBR_ref`, `Lambda_out`, `m_burn`, `T_Li`, `f_cov`). `-` if none. |
| `value` | string | Frozen public value (ranges and signs kept as written, e.g. `-0.30`, `6.999e14`, `9.6-11.8`). |
| `unit` | string | Unit as written (`MA`, `T`, `m`, `MW`, `kg-T/fpy`, `kg`, `yr`, `fpy`, `cm`, `degC`, `MW/m2`, `kg/s`, `vol%`, `%`, `orders`, `h`, `1/s`, `1/cm2/s`, `-` for dimensionless). |
| `gate` | string | Gate serial the value resolves to. |

## inputs/KFE-039_public_anchors.json
The frozen public-canon anchor deck the record verifies against. `require_present` lists values that MUST appear in
the paper. Grouped `design_point`, `neutron_economy`, `tbr_ladder`, `self_sufficiency`, `cross_library`,
`fuel_cycle`, `breeder_form`, `loops`; each anchor carries `value`, `unit`, and `gate`. The DOI field is the headline
v2 DOI. The triangularity value is written with a Unicode minus in the paper and is intentionally omitted from
`require_present` to avoid a false ASCII substring miss.

## figures/KFE-039_figures_index.csv
| Column | Description |
|--------|-------------|
| `figure` | Figure id. |
| `file` | File name(s). |
| `caption` | Caption. |
| `alt` | Alt text. |
| `source_data` | The data file the figure is generated from. |
