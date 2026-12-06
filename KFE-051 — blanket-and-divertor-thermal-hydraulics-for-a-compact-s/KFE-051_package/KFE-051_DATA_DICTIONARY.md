# Data dictionary, KFE-051

Field definitions for every data file in this package. All values are public-canon anchors, extracted verbatim
from the frozen baseline.

## data/KFE-051_gates.csv  ·  data/KFE-051_gates.json
The public thermal-hydraulic gate roster. One row per gate.

| Column | Type | Description |
|--------|------|-------------|
| `serial` | string | Gate serial, stable across versions (e.g. `BR-L1-A9`, `BR-SX-15`). `BR` = breeder; `HX` = cross-check / reduced-order engine; `BV` = coolant / thermofluid; `P3` = thermal-hydraulics. |
| `machine` | enum | `breeder`. |
| `layer` | string | Evidence layer: `L1` reduced-order / anchor; `L2` high-fidelity or portfolio solve. |
| `domain` | string | Physics domain (`reduced-order`, `neutronics`, `thermal`, `edge`, `portfolio`). |
| `title` | string | The gate's question / result, in plain language. |
| `verdict` | enum | `reproduced` (re-run from frozen inputs and matched) or `deferred` (a strengthening item named openly, not yet a completed production number). |

## data/KFE-051_canonical_anchors.csv
| Column | Type | Description |
|--------|------|-------------|
| `machine` | enum | `breeder`. |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (e.g. `P_th`, `mdot`, `q_par`). `-` if none. |
| `value` | string | Frozen public value (ranges and scans kept as written, e.g. `14.4/5.3/1.05`). |
| `unit` | string | Unit as written (`MW`, `GW/m2`, `kg/s`, `K`, `C`, `mm`, `%`). `-` if dimensionless. |
| `gate` | string | Gate serial the value resolves to. |

## data/KFE-051_power_balance.csv
The closed blanket coolant balance for Figure 1 (gate BR-L1-A9; nuclear heating BR-L1-A5). One row per term.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `step` | number | n/a | Ordinal (1 = nuclear heating ... 5 = coolant removal). |
| `label` | string | n/a | Human-readable term name. |
| `value_MW` | number | MW | Thermal power in megawatts. |
| `kind` | enum | n/a | `contribution` (stacks into P_th), `total` (the recoverable P_th), or `removal` (the coolant removal check). |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context. |

## data/KFE-051_cascade.csv
The divertor mitigation cascade for Figure 2 (gate BR-L2-A11-SUM). One row per stacked lever.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `step` | number | n/a | Ordinal (1 = conventional single null ... 4 = plus snowflake). |
| `lever` | string | n/a | The cumulative divertor configuration. |
| `argon_seed_pct` | number | % | Required core argon seed fraction. |
| `seed_label` | string | n/a | The value as written (e.g. `about 2.5%`). |
| `term_acted_on` | string | n/a | The governing term the lever reduces (`f_rad`, `f_x`, `P_SOL split`). |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context. |

## data/KFE-051_decay_heat.csv
The walk-away decay-heat transient for Figure 3 (gate BR-L1-A9). One row per sampled time.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `time_s` | number | s | Time after shutdown. |
| `time_label` | string | n/a | Human-readable time. |
| `decay_heat_MW` | number | MW | Decay heat along the fitted power law P_d(t) = 0.95 (t/1s)^-0.203 MW. |
| `anchor` | enum | n/a | `frozen` (a frozen register anchor, at 1 s and 1 day) or `fit` (a power-law sample between them). |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context. |

## data/KFE-051_firstwall.csv
The first-wall peak-temperature options (gate BR-SX-15). One row per blanket variant.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `option` | number | n/a | Ordinal. |
| `blanket_variant` | string | n/a | The cooling option. |
| `peak_temperature_C` | string | C | Peak structure temperature (or `below 710` where the gate holds it). |
| `material_limit_C` | number | C | The material temperature limit. |
| `margin_C` | string | C | Margin below the limit (`positive` where the gate holds it). |
| `channel_gate_mm` | number | mm | The controlling coolant-channel-depth gate (blank where not applicable). |
| `structure` | string | n/a | Structural material (RAFM). |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context. |

## data/KFE-051_solver_chain.csv
The per-stage solver chain (the methods table).

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `governing_stage` | string | n/a | The governing stage of the heat path. |
| `production_code` | string | n/a | The production code that solves it. |
| `role` | string | n/a | The code's role / library. |
| `gate` | string | n/a | Gate serial. |
| `key_number` | string | n/a | The headline result the stage produces. |
| `note` | string | n/a | Context. |

## inputs/KFE-051_public_anchors.json
The frozen public-canon anchor deck the record verifies against. `require_present` lists values that MUST
appear in the paper. Grouped `design_point`, `coolant_balance`, `neutron_source`, `first_wall`,
`parallel_exhaust`, `mitigation_cascade`, `detachment_scan`, `second_path_flowing_lithium`, `pumping_trade`,
`walk_away`, `sensitivity`, `open_confirmation`; each anchor carries `value`, `unit`, and `gate`. The DOI
field is the headline v2 DOI.

## figures/KFE-051_figures_index.csv
| Column | Description |
|--------|-------------|
| `figure` | Figure id. |
| `file` | File name(s). |
| `caption` | Caption. |
| `alt` | Alt text. |
| `source_data` | The data file the figure is generated from. |
