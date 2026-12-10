# Data dictionary, KFE-029

Field definitions for every data file in this package. All values are public-canon anchors, extracted verbatim from
the frozen baseline.

## data/KFE-029_gates.csv  ·  data/KFE-029_gates.json
The public structural gate roster. One row per gate.

| Column | Type | Description |
|--------|------|-------------|
| `serial` | string | Gate serial, stable across versions (e.g. `QS-14`, `P3-FEA-01`). `QS` = quench-and-stress / structural-mechanics case; `P3-FEA` = a high-fidelity real-CAD finite-element analysis; `SC-BR` = superconductor / breeder conductor mechanics; `HX` = analytic magnet-mechanics envelope; `BU` = burner line; `BR-SX` = breeder integrity synthesis; `BV` = breeder vessel / balance-of-vessel. |
| `machine` | enum | `breeder` or `burner` (the plug coil is the burner magnet). |
| `layer` | string | Evidence layer: `L1` reduced-order / analytic, `L2` high-fidelity finite element. |
| `domain` | string | Structural domain (`electromagnetic`, `thermomechanical`, `support-preload`, `disruption`, `magnet-integration`, `fracture`, `structural-FEA`, `conductor-mechanics`, `analytic-envelope`, `plug-coil`, `integrity-synthesis`, `vessel-3D-FEA`). |
| `title` | string | The gate's result, in plain language. |
| `verdict` | enum | `reproduced` (re-run from frozen inputs and matched) or `deferred` (a strengthening or scheduled item named openly, not yet a completed production number). |

## data/KFE-029_loadcases.csv
The centrepost structural load cases against the 800 MPa allowable. Drives Figure 1.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `load_case` | string | n/a | The load case. |
| `governing_quantity` | string | n/a | The quantity that qualifies the case (von Mises, magnetic pressure, hoop strain). |
| `value` | number | see `unit` | The frozen value. |
| `unit` | string | n/a | `MPa` (stress / pressure) or `%` (strain). |
| `safety_factor` | number | x | Allowable divided by the governing stress, or the strain margin; blank where not applicable. |
| `allowable` | number | MPa | The structural allowable (800 MPa); blank for a strain case. |
| `regime` | enum | n/a | `membrane`, `transient`, or `highest-fidelity`. |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context. |

## data/KFE-029_hierarchy.csv
The faulted mechanical loads on the support (gates QS-14, BV-02, this work). Drives Figure 2.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `load` | string | n/a | The faulted mechanical load. |
| `value` | number | MN | The force magnitude. |
| `unit` | string | n/a | `MN`. |
| `regime` | enum | n/a | `design-basis`, `faulted`, or `confirming` (the three-dimensional envelope the confirming analysis carries). |
| `gate` | string | n/a | Gate serial (`this-work` for the design-basis seismic estimate). |
| `note` | string | n/a | Context. |

## data/KFE-029_fracture.csv
The leak-before-break critical-flaw curve and the inspection threshold (gate QS-16). Drives Figure 3.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `quantity` | enum | n/a | `critical_flaw` (a point on the a_c(stress) curve) or `inspection_threshold` (the 2 mm detectable-flaw line). |
| `stress_MPa` | number | MPa | Remote stress at which the critical flaw applies (blank for the constant inspection threshold). |
| `a_c_mm` | number | mm | Critical flaw size, or the inspection threshold. |
| `kind` | enum | n/a | `anchor` (a frozen public-canon value) or `curve` (a point on the a_c proportional to stress^-2 scaling). |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context. |

## data/KFE-029_canonical_anchors.csv
| Column | Type | Description |
|--------|------|-------------|
| `machine` | enum | `breeder` or `burner`. |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (e.g. `sigma_vM`, `p_mag`, `I_halo`, `K_IC`, `a_c`). `-` if none. |
| `value` | string | Frozen public value (ranges and signs kept as written, e.g. `-0.30`, `7-19`, `1e8`). |
| `unit` | string | Unit as written (`MA`, `T`, `m`, `MPa`, `MN`, `ms`, `mm`, `%`, `K`, `x` for a factor). `-` if dimensionless. |
| `gate` | string | Gate serial the value resolves to. |

## inputs/KFE-029_public_anchors.json
The frozen public-canon anchor deck the record verifies against. `require_present` lists values that MUST appear in
the paper. Grouped `design_point`, `electromagnetic`, `thermomechanical`, `real_cad_fea`, `disruption`, `seismic`,
`fracture`, `two_distinct_magnets`; each anchor carries `value`, `unit`, and `gate`. The DOI field is the headline
v2 DOI. The triangularity value is written with a Unicode minus in the paper and is intentionally omitted from
`require_present` to avoid a false ASCII substring miss.

## figures/KFE-029_figures_index.csv
| Column | Description |
|--------|-------------|
| `figure` | Figure id. |
| `file` | File name(s). |
| `caption` | Caption. |
| `alt` | Alt text. |
| `source_data` | The data file the figure is generated from. |
