# Data dictionary, KFE-010

Field definitions for every data file in this package. All values are public-canon anchors.

## data/KFE-010_canonical_anchors.csv
| Column | Type | Description |
|--------|------|-------------|
| `machine` | enum | `breeder` - `isotope` - `materials` - `trade` - `ledger` - `timeline`. |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (e.g. `Q`, `S_n`, `A_sat`, `sigma_bar`). `-` if none. |
| `value` | string | Frozen public value (scientific notation kept as written, e.g. `3.01e19`). |
| `unit` | string | Unit as written. `-` if dimensionless. |
| `gate` | string | Gate serial the value resolves to. |

## data/KFE-010_mo99_buildup.csv
Drives Figure 1, the molybdenum-99 activity build-up A(t) = A_sat (1 - e^-lambda t).
| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `t_days` | number | days | Irradiation time (`999` denotes the saturation ceiling). |
| `activity_fraction` | number | - | Activity as a fraction of saturation. |
| `activity_Ci` | number | Ci | Activity per 100 g natural Mo. |
| `note` | string | n/a | Row annotation (e.g. the 14-day end-of-bombardment anchor). |

## data/KFE-010_flux_scaling.csv
Drives Figure 2, the linear dependence of saturation activity on source flux.
| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `source` | string | n/a | Source class (accelerator d-Li or breeder first wall). |
| `flux_low` | number | n/cm^2/s | Low end of the first-wall-equivalent fast flux band. |
| `flux_high` | number | n/cm^2/s | High end (equal to low for the single breeder anchor). |
| `unit` | string | n/a | Flux unit. |
| `note` | string | n/a | Context note. |
| `gate` | string | n/a | Gate serial (`context` for the literature comparator). |

## data/KFE-010_materials_capability.csv
Drives Figure 3, the materials-qualification capability ratios.
| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `metric` | string | n/a | The capability metric. |
| `ratio` | number | x | Ratio relative to the named reference. |
| `reference` | string | n/a | The comparator facility. |
| `unit` | string | n/a | `x` (dimensionless ratio). |
| `note` | string | n/a | What the ratio compares. |
| `gate` | string | n/a | Closure criterion (`H-C3`). |

## data/KFE-010_source_trade.csv
Drives Figure 4, the source-strength / centrepost-life trade.
| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `point` | string | n/a | `origin` - `design` - `peak`. |
| `S_n` | number | n/s | Whole-device source strength. |
| `wall_load` | number | MW/m^2 | Neutron wall load (collinear with S_n). |
| `dpa_fpy` | number | dpa/fpy | First-wall displacement rate. |
| `label` | string | n/a | Point annotation. |
| `gate` | string | n/a | Gate serial. |

## data/KFE-010_gates.csv - data/KFE-010_gates.json
The four validator gates this record cites.
| Column | Type | Description |
|--------|------|-------------|
| `serial` | string | Gate serial, stable across versions (`BR` = breeder; `OUT` = platform output). |
| `machine` | enum | `breeder`. |
| `domain` | string | Physics/engineering domain (`neutronics`, `tritium`, `thermal`, `isotope`). |
| `title` | string | The gate's question, in plain language. |
| `verdict` | enum | `reproduced` (re-run from frozen inputs and matched). |
| `validator_url` | string | Live-recompute card URL in the Kronos validator registry. |

## inputs/KFE-010_public_anchors.json
The frozen public-canon anchor deck the record verifies against. `require_present` lists values that MUST
appear in the paper. Grouped `source`, `isotope`, `materials_qualification`, `source_trade`, `ledger`,
`timeline`; each anchor carries `value`, `unit`, and `gate`.

## figures/KFE-010_figures_index.csv
| Column | Description |
|--------|-------------|
| `figure` | Figure id. |
| `file` | File name(s). |
| `caption` | Caption. |
| `alt` | Alt text. |
| `source_data` | The data file the figure is generated from. |
