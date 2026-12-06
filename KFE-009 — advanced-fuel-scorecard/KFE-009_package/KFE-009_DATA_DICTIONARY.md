# Data dictionary, KFE-009

Field definitions for every data file in this package. All Kronos operating values are public-canon anchors;
the competitive fuel grades are public reaction physics.

## data/KFE-009_canonical_anchors.csv
| Column | Type | Description |
|--------|------|-------------|
| `machine` | enum | `burner` · `breeder` · `fuel` (fuel-physics constant). |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (e.g. `Q_E`, `f_n`, `phi_DT`). `-` if none. |
| `value` | string | Frozen public value (scientific notation kept as written, e.g. `8.95e-22`). |
| `unit` | string | Unit as written. `-` if dimensionless. |
| `basis` | string | The computational basis or register gate the value resolves to. |

## data/KFE-009_reactivity_ladder.csv
| Column | Type | Description |
|--------|------|-------------|
| `fuel` | enum | `D-T` · `D-D` · `D-3He` · `p-11B`. |
| `relative_to_DT` | number | Maxwellian reactivity as a fraction of the D–T rate (log-axis value in Figure 1). |
| `precision` | enum | `exact` (reference) · `quantitative` · `bound` · `qualitative` (schematic placement). |
| `note` | string | The anchor or bound behind the value. |

## data/KFE-009_neutron_fraction.csv
| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `fuel` | enum | n/a | The fuel. |
| `f_n_percent` | number | % | Intrinsic neutron fraction of fusion power. |
| `derivation` | string | n/a | How the value follows from the neutron-fraction functional. |

## data/KFE-009_branch_power.csv
| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `channel` | string | n/a | Reaction channel of the burner's four-branch balance (`total` row is the sum). |
| `power_MW` | number | MW | Fusion power carried by the channel at the frozen design point. |
| `phi_neutron` | number | - | Two-body neutron-energy branching ratio (0 for channels that make no neutron). |
| `neutron_power_MW` | number | MW | Neutron power = `power_MW` × `phi_neutron`. |
| `note` | string | n/a | Channel description. |

## data/KFE-009_mix_optimization.csv
| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `x_he3_fraction` | number | - | Helium-3 fuel-ion fraction x = n_³He/(n_D+n_³He). |
| `Q_E` | number | - | Engineering gain at that mix. |
| `f_n_percent` | number | % | Neutron fraction at that mix. |
| `note` | string | n/a | Marks the optimum and the frozen design point. |

## data/KFE-009_scorecard.csv
The seven-axis fuel scorecard. One row per axis; one column per fuel, with the graded value.

## inputs/KFE-009_public_anchors.json
The frozen public-canon anchor deck the record verifies against. `require_present` lists values that MUST
appear in the paper. Grouped `burner`, `breeder`, `fuel_physics`, `timeline`; each anchor carries `value`,
`unit`, and `basis` (or `gate`). No forbidden internal values are enumerated here; that enumeration lives only
in the build-time firewall sweep.

## figures/KFE-009_figures_index.csv
| Column | Description |
|--------|-------------|
| `figure` | Figure id. |
| `file` | File name(s). |
| `caption` | Caption. |
| `alt` | Alt text. |
| `source_data` | The data file the figure is generated from. |
