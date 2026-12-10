# Data dictionary, KFE-025

Field definitions for every data file in this package. All values are public-canon anchors, extracted verbatim from
the frozen baseline.

## data/KFE-025_gates.csv  ·  data/KFE-025_gates.json
The public radiation-tolerance gate roster. One row per gate.

| Column | Type | Description |
|--------|------|-------------|
| `serial` | string | Gate serial, stable across versions (e.g. `BR-SX-04`). `BR` = breeder; `SX` = superconductor/materials de-risking; `SXD` = the DFT/atomistic (staged) extension; `BOM` = a bill-of-materials / conductor down-select trade; `L1` reduced-order, `L2` high-fidelity. |
| `machine` | enum | `breeder`. |
| `layer` | string | Evidence layer: `L1` reduced-order, `L2` high-fidelity. |
| `domain` | string | Physics domain (`superconductor-materials`, `centrepost-lifetime`, `neutronics`, `equilibrium`). |
| `title` | string | The gate's question / result, in plain language. |
| `verdict` | enum | `reproduced` (re-run from frozen inputs and matched) or `deferred` (a strengthening or scheduled item named openly, not yet a completed production number). |

## data/KFE-025_breakeven.csv
The two REBCO-grade break-even fluences and the frozen operational limit (gate BR-SX-04). Drives Figure 1.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `item` | string | n/a | `APC-doped`, `un-doped`, `frozen operational limit`, or `ratio (un-doped / APC)`. |
| `value` | number | 1e22 n/m2 (or `x` for the ratio) | The break-even fluence, limit, or ratio. |
| `unit` | string | n/a | `1e22 n/m2` or `x`. |
| `kind` | enum | n/a | `bar` (a grade's break-even fluence), `limit` (the frozen operational limit line), or `annotation` (the ratio). |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context. |

## data/KFE-025_partition.csv
The surviving-displacement partition by sublattice (gate BR-SX-04). Drives Figure 2.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `sublattice` | enum | n/a | `oxygen` or `cation (Y/Ba/Cu)`. |
| `share_pct` | number | % | Share of surviving lattice-displacement events on that sublattice. |
| `kind` | enum | n/a | `anchor` (a frozen public-canon value). |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context. |

## data/KFE-025_infield_margin.csv
The end-of-life in-field Ic-margin load-lines and the acceptance floor (gate BOM-03). Drives Figure 3.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `grade` | enum | n/a | `un-doped`, `APC-doped`, or `floor`. |
| `phi` | number | 1e22 n/m2 | Fast-neutron fluence at which the row applies (blank for the constant floor). |
| `margin` | number | - | In-field Ic margin at 16.84 T / 20 K (ratio of irradiated in-field current to demand). |
| `kind` | enum | n/a | `anchor` (a frozen public-canon value, the end-of-life endpoint and the floor) or `schematic` (the illustrative pristine start of the decay). |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context. |

## data/KFE-025_canonical_anchors.csv
| Column | Type | Description |
|--------|------|-------------|
| `machine` | enum | `breeder`. |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (e.g. `Phi_star_un`, `f_O`, `E_tot`, `M_un`, `tau_cp`). `-` if none. |
| `value` | string | Frozen public value (ranges and signs kept as written, e.g. `-0.30`, `-2907.082`, `1e22 n/m2`). |
| `unit` | string | Unit as written (`MA`, `T`, `m`, `K`, `Ry`, `eV`, `keV`, `1e22 n/m2`, `fpy`, `dpa/fpy`, `%`, `x` for a factor). `-` if dimensionless. |
| `gate` | string | Gate serial the value resolves to. |

## inputs/KFE-025_public_anchors.json
The frozen public-canon anchor deck the record verifies against. `require_present` lists values that MUST appear in
the paper. Grouped `design_point`, `break_even_fluence`, `displacement_partition`, `electronic_structure`,
`in_field_margin`, `lifetime`, `fleet_context`; each anchor carries `value`, `unit`, and `gate`. The DOI field is the
headline v2 DOI. The triangularity value (-0.30) and the DFT+U total energy (-2907.082 Ry) are written with a
Unicode minus in the paper and are referenced in `require_present` by their magnitude substring to avoid a false
ASCII miss.

## figures/KFE-025_figures_index.csv
| Column | Description |
|--------|-------------|
| `figure` | Figure id. |
| `file` | File name(s). |
| `caption` | Caption. |
| `alt` | Alt text. |
| `source_data` | The data file the figure is generated from. |
