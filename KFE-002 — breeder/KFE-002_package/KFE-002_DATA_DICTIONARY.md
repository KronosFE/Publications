# Data dictionary, KFE-002

Field definitions for every data file in this package. All values are public-canon anchors.

## data/KFE-002_gates.csv  ·  data/KFE-002_gates.json
The public breeder gate roster (32 gates). One row per gate.

| Column | Type | Description |
|--------|------|-------------|
| `serial` | string | Gate serial, stable across versions (e.g. `BR-L2-A1c`). `BR` = breeder; `OUT` = platform output; `REG` = register cross-reference. |
| `machine` | enum | `breeder`. |
| `layer` | string | Evidence layer: `L1` reduced-order · `L2` high-fidelity · `OUT` platform output · `REG` register cross-reference. |
| `domain` | string | Physics/engineering domain (e.g. `reduced-order`, `transport`, `equilibrium`, `neutronics`, `tritium`, `fast-ion`, `disruptions`, `divertor`, `isotope`, `neutrons`, `fuelcycle`). |
| `title` | string | The gate's question, in plain language. |
| `verdict` | enum | `reproduced` (re-run from frozen inputs and matched) or `estimated` (reduced-order or bounding calculation, labelled as such). |

## data/KFE-002_canonical_anchors.csv
| Column | Type | Description |
|--------|------|-------------|
| `machine` | enum | `breeder` · `timeline`. |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (e.g. `Q`, `I_p`, `delta`, `TBR`). `-` if none. |
| `value` | string | Frozen public value (ranges and ladders kept as written, e.g. `0.358-0.410`). |
| `unit` | string | Unit as written. `-` if dimensionless. |
| `gate` | string | Gate serial the value resolves to. |

## data/KFE-002_breeding_ladder.csv
| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `config` | string | n/a | Blanket configuration label. |
| `description` | string | n/a | What the configuration is. |
| `net_TBR` | number | - | Net tritium breeding ratio on the 14.06 MeV spectrum. |
| `surplus_kg_T_yr` | number | kg-T/yr | Per-unit net tritium surplus, (TBR−1)·Λ_T. |
| `gate` | string | n/a | Gate serial. |

## data/KFE-002_nt_confinement.csv
| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `gate` | string | n/a | Gate serial. |
| `scale_label` | string | n/a | Scale / robustness label used in Figure 1. |
| `metric` | string | n/a | The quantity suppressed. |
| `suppression_low` | number | % | Low end of the suppression band vs the positive-triangularity twin. |
| `suppression_high` | number | % | High end of the band. |
| `conditions` | string | n/a | The conditions that make the result hold (method, mass ratio, gradient). |

## inputs/KFE-002_public_anchors.json
The frozen public-canon anchor deck the record verifies against. `require_present` lists values that MUST
appear in the paper; `forbid_present` lists internal values that must NOT. Grouped `breeder`, `timeline`;
each anchor carries `value`, `unit`, and `gate`.

## figures/KFE-002_figures_index.csv
| Column | Description |
|--------|-------------|
| `figure` | Figure id. |
| `file` | File name(s). |
| `caption` | Caption. |
| `alt` | Alt text. |
| `source_data` | The data file the figure is generated from. |
