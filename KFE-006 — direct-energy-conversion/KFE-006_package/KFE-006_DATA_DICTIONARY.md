# Data dictionary, KFE-006

Field definitions for every data file in this package. All values are public-canon anchors.

## data/KFE-006_canonical_anchors.csv
| Column | Type | Description |
|--------|------|-------------|
| `machine` | enum | `burner` for this record. |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (e.g. `Q_E`, `P_ax`, `eta_dec`, `f_dir`). `-` if none. |
| `value` | string | Frozen public value (ranges and ladders kept as written, e.g. `0.49/0.70/0.85`). |
| `unit` | string | Unit as written. `-` if dimensionless. |
| `gate` | string | Gate serial the value resolves to in the De-Risking Register. |

## data/KFE-006_design_point.csv
The frozen design point (gates BU-L1-A1, BU-L1-A10). Columns: `quantity`, `symbol`, `value`, `unit`,
`serial`. Every value is a frozen register anchor.

## data/KFE-006_power_balance.csv
The design-point power-balance chain from fusion source to net electric (gate BU-L1-A10). Columns: `term`,
`symbol`, `value`, `unit`, `note`. The 440 m design unit is booked at the Moir–Barr design converter
efficiency η_dec = 0.70.

## data/KFE-006_charged_feedstock.csv  (drives Figure 1)
| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `channel` | string | n/a | Charged (direct-convertible) or neutron (shielded). |
| `power_MW` | number | MW | Power in the channel. |
| `fraction_pct` | number | % | Share of total fusion power. |
| `role` | string | n/a | Short physics note. |
| `gate` | string | n/a | Gate serial. |

## data/KFE-006_axial_split.csv  (drives Figure 2)
| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `channel` | string | n/a | Electron/thermal or directed-ion channel. |
| `share_pct` | number | % | Share of the thermalized axial loss at the operating point. |
| `note` | string | n/a | Short note. |
| `gate` | string | n/a | Gate serial. |

## data/KFE-006_converter_ladder.csv  (drives Figure 3)
| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `rung` | string | n/a | Ladder rung. |
| `eta` | number | - | Direct-converter module efficiency. |
| `basis` | string | n/a | Where the rung comes from. |
| `class` | enum | n/a | `anchor`, `canon`, `declared`, or `reproduced`. |

## inputs/KFE-006_public_anchors.json
The frozen public-canon anchor deck the record verifies against. `require_present` lists values that MUST
appear in the paper. Each anchor carries `value`, `unit`, and `gate`. No forbidden-value list is shipped; the
internal firewall sweep lives in the build system only.

## figures/KFE-006_figures_index.csv
| Column | Description |
|--------|-------------|
| `figure` | Figure id. |
| `file` | File name(s). |
| `caption` | Caption. |
| `alt` | Alt text. |
| `source_data` | The data file the figure is generated from. |
