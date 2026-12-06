# Data dictionary, KFE-038

Field definitions for every data file in this package. All values are public-canon anchors, extracted verbatim from
the frozen baseline.

## data/KFE-038_gates.csv  ·  data/KFE-038_gates.json
The public neutron-multiplier / activation gate roster. One row per gate.

| Column | Type | Description |
|--------|------|-------------|
| `serial` | string | Gate serial, stable across versions (e.g. `BR-L2-A7`). `BR` = breeder; `L1` reduced-order, `L2` high-fidelity; `A#` an analysis serial, with sub-serial suffixes (`A7u` the advanced ceiling, `A7d` the coupled-depletion extension); `BV-#` a verification / post-diction serial. |
| `machine` | enum | `breeder`. |
| `layer` | string | Evidence layer: `L1` reduced-order, `L2` high-fidelity. |
| `domain` | string | Physics domain (`neutronics`, `activation`, `equilibrium`). |
| `title` | string | The gate's question / result, in plain language. |
| `verdict` | enum | `reproduced` (re-run from frozen inputs and matched) or `deferred` (a strengthening or scheduled item named openly, not yet a completed production number). |

## data/KFE-038_ranking.csv
The net TBR by neutron-multiplier material at the closing configuration (gate BR-L2-A7). Drives Figure 1.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `multiplier` | string | n/a | Multiplier material (`beryllium`, `Be12Ti`, `FLiBe`, `PbLi`, `lead`). |
| `concept` | string | n/a | The physical form and multiplying reaction. |
| `net_tbr` | number | - | Net tritium breeding ratio with that multiplier in the breeder zone. |
| `err` | number | - | Monte-Carlo standard deviation on the net TBR. |
| `closes` | enum | n/a | `yes` if net TBR >= 1 (closes tritium) or `no`. |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context. |

## data/KFE-038_ladder.csv
The breeding ladder from an as-drawn deficit to the canonical anchor (gate BR-L2-A7u). Drives Figure 2.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `step` | string | n/a | Blanket build step, or the gate / ceiling band endpoints. |
| `order` | integer | n/a | Ordinal position of the build step along the ladder (blank for band rows). |
| `tbr` | number | - | Net tritium breeding ratio at that build step (or the band value). |
| `kind` | enum | n/a | `recipe` (a build step point) or `band` (the self-sufficiency gate or the design ceiling). |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context. |

## data/KFE-038_activation.csv
The breeder-zone activation and decay-heat history after two full-power years (gate BR-L2-A7). Drives Figure 3.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `cooling_time` | string | n/a | Cooling-time label (`shutdown`, `1 s`, `1 d`, `1 y`, `100 y`). |
| `t_seconds` | number | s | Cooling time in seconds (0 at shutdown). |
| `specific_activity_Bq_kg` | number | Bq/kg | Breeder-zone specific activity at that cooling time (blank where not sampled). |
| `decay_heat_W_kg` | number | W/kg | Breeder-zone decay heat at that cooling time. |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context. |

## data/KFE-038_canonical_anchors.csv
| Column | Type | Description |
|--------|------|-------------|
| `machine` | enum | `breeder` (or `burner` for a distinct-machine reference row). |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (e.g. `TBR_be`, `f_cov`, `WDR_C`, `L_be`). `-` if none. |
| `value` | string | Frozen public value (ranges and signs kept as written, e.g. `-0.30`, `1.83e14`). |
| `unit` | string | Unit as written (`MW`, `MA`, `T`, `m`, `MeV`, `Bq/kg`, `W/kg`, `fpy`, `kg-T/fpy`, `yr`, `appm/fpy`, `%`, `-` for dimensionless). |
| `gate` | string | Gate serial the value resolves to. |

## inputs/KFE-038_public_anchors.json
The frozen public-canon anchor deck the record verifies against. `require_present` lists values that MUST appear in
the paper. Grouped `design_point`, `multiplier_ranking`, `library_robustness`, `threshold_physics`,
`neutron_economy`, `breeding_ladder`, `centrepost_dual_role`, `activation`, `surplus_and_fleet`, `verification`;
each anchor carries `value`, `unit`, and `gate`. The DOI field is the headline v2 DOI. The triangularity value is
written with a Unicode minus in the paper and is intentionally omitted from `require_present` to avoid a false ASCII
substring miss.

## figures/KFE-038_figures_index.csv
| Column | Description |
|--------|-------------|
| `figure` | Figure id. |
| `file` | File name(s). |
| `caption` | Caption. |
| `alt` | Alt text. |
| `source_data` | The data file the figure is generated from. |
