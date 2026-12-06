# Data dictionary, KFE-040

Field definitions for every data file in this package. All values are public-canon anchors, extracted verbatim from
the frozen baseline.

## data/KFE-040_gates.csv  ·  data/KFE-040_gates.json
The public tritium fuel-cycle / breeding-ladder gate roster. One row per gate.

| Column | Type | Description |
|--------|------|-------------|
| `serial` | string | Gate serial, stable across versions (e.g. `BR-L2-A7`). `BR` = breeder; `L1` reduced-order, `L2` high-fidelity; `A#` an analysis serial; `OUT-#` an export/output-scale re-run; `KX` a toolkit regression; `H-G1` the honest build-and-qualify gate. |
| `machine` | enum | `breeder`. |
| `layer` | string | Evidence layer: `L1` reduced-order, `L2` high-fidelity. |
| `domain` | string | Physics domain (`neutronics`, `fuel-cycle`, `equilibrium`, `materials`, `verification`, `qualification`). |
| `title` | string | The gate's question / result, in plain language. |
| `verdict` | enum | `reproduced` (re-run from frozen inputs and matched) or `deferred` (a strengthening or scheduled item named openly, not yet a completed production number). |

## data/KFE-040_ladder.csv
The confirmed breeding ladder (gates BR-L2-A7, BR-OUT-1, BR-L2-A11h). Drives Figure 1.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `rung` | string | n/a | Blanket rung, a required-TBR threshold, or a surplus-bar endpoint. |
| `order` | integer | n/a | Ordinal position of the rung along the multiplier-setting ladder (blank for threshold/bar rows). |
| `net_tbr` | number | - | Net tritium breeding ratio of the rung (or the TBR at a threshold / surplus-bar). |
| `surplus_kgT_yr` | number | kg-T/yr | Per-unit surplus S = (TBR - 1) times the burn rate 4.769 kg-T/fpy (blank for threshold rows). |
| `t2_yr` | number | yr | Fleet doubling time T2 = I_0 ln2 / S (compound) at I_0 = 4.77 kg-T (blank where not applicable). |
| `tlin_yr` | number | yr | Linear doubling time I_0 / S (blank where not applicable). |
| `vs_req` | string | n/a | Placement against the required TBR: `below`, `below (self-sustaining)`, or `above (growth)`. |
| `kind` | enum | n/a | `rung` (a blanket rung), `threshold` (a required-TBR line), or `bar` (a surplus-bar endpoint). |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context. |

## data/KFE-040_doubling.csv
Start-up inventory and doubling time (gates BR-L1-A6, BR-OUT-1). Drives Figure 2.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `rung` | string | n/a | Blanket rung. |
| `net_tbr` | number | - | Net tritium breeding ratio of the rung. |
| `surplus_kgT_yr` | number | kg-T/yr | Per-unit surplus of the rung. |
| `t2_compound_yr` | number | yr | Fleet doubling time T2 = I_0 ln2 / S at I_0 = 4.77 kg-T. |
| `tlin_yr` | number | yr | Linear doubling time I_0 / S. |
| `startup_tau_eff_yr` | number | yr | Effective fill time tau_eff for the start-up charge. |
| `startup_kgT` | number | kg-T | Start-up charge I_start = Lambda_T tau_eff at that fill time. |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context. |

## data/KFE-040_fleet.csv
Per unit versus fleet, the 4 kg-T/yr target (gate BR-OUT-1). Drives Figure 3.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `scenario` | string | n/a | Fleet scenario (single/two advanced units, four/five solid-beryllium units) or the national-scale target. |
| `per_unit_surplus_kgT_yr` | number | kg-T/yr | Per-unit surplus of the units in the scenario (blank for the target row). |
| `units` | integer | n/a | Number of units in the scenario (blank for the target row). |
| `fleet_export_kgT_yr` | number | kg-T/yr | Fleet tritium export, units times per-unit surplus (blank for the target row). |
| `reaches_target` | string | n/a | Whether the scenario reaches the 4 kg-T/yr target (`yes`, `no`, `low side`, `high side`). |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context. |

## data/KFE-040_canonical_anchors.csv
| Column | Type | Description |
|--------|------|-------------|
| `machine` | enum | `breeder`. |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (e.g. `Lambda_T`, `TBR_adv`, `S_solidBe`, `I_0`, `TBR_req_growth`). `-` if none. |
| `value` | string | Frozen public value (ranges and signs kept as written, e.g. `-0.30`, `3.02e19`). |
| `unit` | string | Unit as written (`MA`, `T`, `m`, `MW`, `MeV`, `kg-T/fpy`, `kg-T/yr`, `kg-T`, `yr`, `fpy`, `cm`, `1/s`, `1/yr`, `dpa/fpy`, `-` for dimensionless). |
| `gate` | string | Gate serial the value resolves to. |

## inputs/KFE-040_public_anchors.json
The frozen public-canon anchor deck the record verifies against. `require_present` lists values that MUST appear in
the paper. Grouped `design_point`, `burn_and_cycle`, `ladder`, `required_tbr`, `startup_and_doubling`, `uplift`,
`nogo`, `fleet_and_he3`, `neutronics`; each anchor carries `value`, `unit`, and `gate`. The DOI field is the headline
v2 DOI. The triangularity value is written with a Unicode minus in the paper and is intentionally omitted from
`require_present` to avoid a false ASCII substring miss.

## figures/KFE-040_figures_index.csv
| Column | Description |
|--------|-------------|
| `figure` | Figure id. |
| `file` | File name(s). |
| `caption` | Caption. |
| `alt` | Alt text. |
| `source_data` | The data file the figure is generated from. |
