# Data dictionary, KFE-003

Field definitions for every data file in this package. All values are public-canon anchors.

## data/KFE-003_canonical_anchors.csv
| Column | Type | Description |
|--------|------|-------------|
| `machine` | enum | `burner` for this record. |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (e.g. `Q_E`, `phi_d`, `f_n`, `n_p/n_c`). `-` if none. |
| `value` | string | Frozen public value (ranges and ladders kept as written, e.g. `0.49/0.70/0.85`). |
| `unit` | string | Unit as written. `-` if dimensionless. |
| `gate` | string | Gate serial the value resolves to in the De-Risking Register. |

## data/KFE-003_design_point.csv
The frozen design point (gates BU-L1-A1, BU-L1-A10, BU-L2-A5). Columns: `quantity`, `symbol`, `value`,
`unit`, `serial`. Every value is a frozen register anchor.

## data/KFE-003_power_balance.csv
The design-point power balance (gate BU-L1-A10). Columns: `term`, `symbol`, `value`, `unit`, `note`.
Percentages are of the fusion power except where noted.

## data/KFE-003_fuel_neutron.csv  (drives Figure 1)
| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `fuel` | string | n/a | Fuel / configuration label. |
| `neutron_fraction_pct` | number | % | Neutron share of total fusion power. |
| `note` | string | n/a | Short physics note. |
| `gate` | string | n/a | Gate serial (where applicable). |

## data/KFE-003_mirror_record.csv  (drives Figure 2)
| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `machine` | string | n/a | Device or the Aegis requirement. |
| `plug_potential_keV` | number | keV | Demonstrated (or required) ion-confining potential. |
| `class` | enum | n/a | `demonstrated` or `requirement`. |
| `note` | string | n/a | Short note. |

## data/KFE-003_converter_ladder.csv  (drives Figure 3)
| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `label` | string | n/a | Ladder rung. |
| `eta` | number | - | Direct-converter module efficiency. |
| `Q_E` | number | - | Engineering gain; canon anchor at eta 0.70; other rungs derived from the published linear relation. |
| `class` | enum | n/a | `canon`, `declared`, or `derived`. |
| `note` | string | n/a | Short note. |

## data/KFE-003_availability.csv  (drives Figure 4)
| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `tier` | string | n/a | Redundancy tier label. |
| `redundancy` | string | n/a | Redundancy rule (e.g. `N=4`). |
| `availability_pct` | number | % | Steady-state availability. |
| `cf_p10` | number | % | P10 of the fleet capacity-factor spread. |
| `cf_p90` | number | % | P90 of the fleet capacity-factor spread. |
| `gate` | string | n/a | Gate serial. |

## inputs/KFE-003_public_anchors.json
The frozen public-canon anchor deck the record verifies against. `require_present` lists values that MUST
appear in the paper; `forbidden_internal` lists internal values that must NOT. Each anchor carries `value`,
`unit`, and `gate`.

## figures/KFE-003_figures_index.csv
| Column | Description |
|--------|-------------|
| `figure` | Figure id. |
| `file` | File name(s). |
| `caption` | Caption. |
| `alt` | Alt text. |
| `source_data` | The data file the figure is generated from. |
