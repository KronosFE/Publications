# Data dictionary, KFE-001

Field definitions for every data file in this package. All values are public-canon anchors.

## data/KFE-001_gates.csv  ·  data/KFE-001_gates.json
The public gate roster (public tier-2 clearance set). One row per gate.

| Column | Type | Description |
|--------|------|-------------|
| `serial` | string | Gate serial, stable across versions (e.g. `BR-L2-A1c`). Prefix `BR`=breeder, `BU`=burner, `KX`/shared = cross-cutting; layer and index follow. |
| `machine` | enum | `breeder` · `burner` · `shared`. |
| `layer` | string | Evidence layer: `L1` reduced-order · `L2` high-fidelity · `CX` cross-cutting · `SX`/`QS`/`SC`/`REQ`/`RB`/`ENV`/`DR`/`OUT`/`P3`/`ADJ`/`FRZ` engineering & program layers. |
| `domain` | string | Physics/engineering domain (e.g. `turbulence`, `neutronics`, `dft`, `hyperion`, `aegis`, `metrovolt`). |
| `title` | string | The gate's question, in plain language. |
| `code` | string | The code(s) that produced the result (e.g. `CGYRO`, `OpenMC`, `KRONOS_TOOLKIT`). |
| `verdict` | enum | Verdict ladder, see below. |

### Verdict ladder (`verdict`)
| Value | Meaning |
|-------|---------|
| `reproduced` | re-run from frozen inputs and matched |
| `derived` | obtained analytically from reproduced quantities |
| `revised` | updated to the current freeze |
| `estimated` | reduced-order or bounding calculation, labelled as such |
| `delivered` | a deliverable (figure, artefact) produced |
| `negative` | an honest negative finding, kept in view |
| `positive` | a positive outcome |
| `logged` | logged / in progress / not yet stamped |

## data/KFE-001_canonical_anchors.csv
| Column | Type | Description |
|--------|------|-------------|
| `machine` | enum | `breeder` · `burner` · `timeline`. |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (e.g. `Q`, `Q_E`, `I_p`, `delta`). `-` if none. |
| `value` | string | Frozen public value (ranges and ladders kept as written, e.g. `1.03-1.06`). |
| `unit` | string | Unit as written. `-` if dimensionless. |
| `gate` | string | Gate serial the value resolves to. |

## data/KFE-001_confinement_quartet.csv
| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `gate` | string | n/a | Gate serial. |
| `scale_label` | string | n/a | Scale / robustness label used in Figure 1. |
| `metric` | string | n/a | The quantity suppressed. |
| `suppression_low` | number | % | Low end of the suppression band vs the positive-triangularity twin. |
| `suppression_high` | number | % | High end of the band. |
| `conditions` | string | n/a | The conditions that make the result hold (method, mass ratio, gradient). |

## inputs/KFE-001_public_anchors.json
The frozen public-canon anchor deck the register verifies against. `require_present` lists values that
MUST appear in the paper; `forbid_present` lists internal values that must NOT. Grouped `breeder`,
`burner`, `timeline`; each anchor carries `value`, `unit`, and `gate`.

## figures/KFE-001_figures_index.csv
| Column | Description |
|--------|-------------|
| `figure` | Figure id. |
| `file` | File name(s). |
| `caption` | Caption. |
| `alt` | Alt text. |
| `source_data` | The data file the figure is generated from. |
