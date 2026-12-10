# Data dictionary, KFE-008

Field definitions for every data file in this package. All values are public-canon anchors.

## data/KFE-008_gates.csv  -  data/KFE-008_gates.json
The public platform gate roster (9 gates). One row per gate.

| Column | Type | Description |
|--------|------|-------------|
| `serial` | string | Gate serial, stable across versions (e.g. `BR-OUT-4`, `KX-L1-A21-BU`). `BR` = breeder; `OUT` = platform output; `BU` / `KX` / `MV` = burner, control, MetroVolt. |
| `machine` | enum | `breeder` or `burner`. |
| `domain` | string | Physics/engineering domain (e.g. `tritium`, `isotope`, `fuelcycle`, `reduced-order`, `control`, `radiation`, `uq`, `application`, `metrovolt`). |
| `title` | string | The gate's question, in plain language. |
| `verdict` | enum | `reproduced` (re-run from frozen inputs and matched). |

## data/KFE-008_canonical_anchors.csv
| Column | Type | Description |
|--------|------|-------------|
| `machine` | enum | `breeder` - `flywheel` - `burner` - `timeline`. |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (e.g. `Q`, `Q_E`, `tau`, `n_p/n_c`). `-` if none. |
| `value` | string | Frozen public value (ranges and compound values kept as written, e.g. `45-192`, `49.5 K at 0.27`). |
| `unit` | string | Unit as written. `-` if dimensionless. |
| `gate` | string | Gate serial the value resolves to. |

## data/KFE-008_breeding_ladder.csv
| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `config` | string | n/a | Blanket configuration label. |
| `description` | string | n/a | What the configuration is (the coverage-lever row records all three f_cov points). |
| `net_TBR` | number | - | Net tritium breeding ratio on the 14.06 MeV spectrum (the plotted value; the coverage row plots its 0.92 point 1.215). |
| `gate` | string | n/a | Gate serial. |

## data/KFE-008_flywheel.csv
The per-unit tritium surplus law, (TBR_net - 1) x 4.78 kg-T/yr burn, at the manuscript's explicit breeding
points. Tritium half-life 12.32 yr, e-folding time tau = 17.8 yr (header comment row).

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `tbr_net` | number | - | Net tritium breeding ratio. |
| `tritium_surplus_kg_T_yr` | number | kg-T/yr | Per-unit net tritium surplus that charges the flywheel. |
| `gate` | string | n/a | Gate serial. |

## data/KFE-008_fleet_ratio.csv
Breeders required per burner to supply a burner's helium-3 demand (170.2 kg/fpy) from the equilibrium
flywheel. The `1.42` row (`85`) is approximate, as stated in the paper.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `tbr_net` | number | - | Breeder net tritium breeding ratio. |
| `breeders_per_burner` | number | - | Breeders needed to fuel one burner from indigenous decay. |
| `gate` | string | n/a | Gate serial. |

## inputs/KFE-008_public_anchors.json
The frozen public-canon anchor deck the record verifies against. `require_present` lists values that MUST
appear in the paper. Grouped `breeder`, `flywheel`, `burner`, `timeline`; each anchor carries `value`,
`unit`, and `gate`. No forbidden-value list is shipped (forbidden-value enforcement lives only in the
build-time internal firewall sweep).

## figures/KFE-008_figures_index.csv
| Column | Description |
|--------|-------------|
| `figure` | Figure id (the package figures correspond to the paper's Figure 2 breeding ladder and Figure 4 fleet ratio). |
| `file` | File name(s). |
| `caption` | Caption. |
| `alt` | Alt text. |
| `source_data` | The data file the figure is generated from. |
