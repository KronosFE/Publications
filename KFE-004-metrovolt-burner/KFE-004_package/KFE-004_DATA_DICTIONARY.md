# Data dictionary, KFE-004

Field definitions for every data file in this package. All values are public-canon anchors.

## data/KFE-004_canonical_anchors.csv
| Column | Type | Description |
|--------|------|-------------|
| `machine` | enum | `burner` for this record. |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (e.g. `Q_E`, `phi_i`, `f_n`, `n_p/n_c`). `-` if none. |
| `value` | string | Frozen public value (ranges and ladders kept as written, e.g. `0.49/0.70/0.85`). |
| `unit` | string | Unit as written. `-` if dimensionless. |
| `gate` | string | Gate serial the value resolves to in the De-Risking Register. |

## data/KFE-004_design_point.csv
The frozen design point (gates BU-L1-A1, BU-L1-A10, BU-L2-A5, KX-L1-A5-BU). Columns: `quantity`, `symbol`,
`value`, `unit`, `serial`. Every value is a frozen register anchor.

## data/KFE-004_power_balance.csv
The design-point power balance and the net-electric length ladder (gates BU-L1-A10, KX-L1-A9). Columns:
`term`, `symbol`, `value`, `unit`, `note`. Percentages are of the fusion power except where noted.

## data/KFE-004_product_metrics.csv
The data-center product metrics, each tagged robust or conditional on the plug gate (gates MV-L1-A1/A3/A4/A7,
BU-CX-*, KX-L1-A9). Columns: `metric`, `value`, `unit`, `serial`, `plug_dependence`.

## data/KFE-004_source_to_chip.csv  (drives Figure 1)
| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `path` | string | n/a | Delivery path label. |
| `delivery_efficiency_pct` | number | % | Source-to-chip delivered efficiency. |
| `stages` | string | n/a | Number of power-conversion stages. |
| `note` | string | n/a | Short note. |
| `gate` | string | n/a | Gate serial. |

## data/KFE-004_fuel_neutron.csv  (drives Figure 2)
| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `fuel` | string | n/a | Fuel / configuration label. |
| `neutron_fraction_pct` | number | % | Neutron share of total fusion power. |
| `note` | string | n/a | Short physics note. |
| `gate` | string | n/a | Gate serial (where applicable). |

## data/KFE-004_mirror_record.csv  (drives Figure 3)
| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `machine` | string | n/a | Device or the MetroVolt requirement. |
| `plug_potential_kV` | number | kV | Demonstrated (or required) ion-confining potential. |
| `class` | enum | n/a | `demonstrated` or `requirement`. |
| `note` | string | n/a | Short note. |

## data/KFE-004_pue_pathway.csv  (drives Figure 4)
| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `step` | number | n/a | Waterfall step index. |
| `label` | string | n/a | Lever name. |
| `pue_after` | number | - | Power-usage effectiveness after this lever. |
| `delta` | number | - | Change in PUE from this lever. |
| `note` | string | n/a | Short note. |

## data/KFE-004_sla_reliability.csv
The service-level-agreement tiers and the fleet reliability model (gates MV-L1-A4, MV-CX-22). Columns:
`configuration`, `metric`, `value`, `unit`, `note`.

## inputs/KFE-004_public_anchors.json
The frozen public-canon anchor deck the record verifies against. `require_present` lists values that MUST
appear in the paper. Each anchor carries `value`, `unit`, and `gate`. The deck ships no forbidden-value list;
forbidden-value enforcement lives in the build-time internal sweep only.

## figures/KFE-004_figures_index.csv
| Column | Description |
|--------|-------------|
| `figure` | Figure id. |
| `file` | File name(s). |
| `caption` | Caption. |
| `alt` | Alt text. |
| `source_data` | The data file the figure is generated from. |
