# Data dictionary, KFE-032

Field definitions for every data file in this package. All values are public-canon anchors, extracted verbatim from
the frozen baseline. Breeding quantities are reported per source neutron unless a unit says otherwise.

## data/KFE-032_gates.csv  ·  data/KFE-032_gates.json
The public neutronics gate roster. One row per gate.

| Column | Type | Description |
|--------|------|-------------|
| `serial` | string | Gate serial, stable across versions (e.g. `BV-05B`). `BR` = breeder; `L1` reduced-order, `L2` high-fidelity; `A22`, `A7`, `A7b` the breeding/neutronics serials; `BV` a build-verification / resolved-geometry serial; `P3-NEUT` the independent-geometry neutronics cross-check. |
| `machine` | enum | `breeder`. |
| `layer` | string | Evidence layer: `L1` reduced-order, `L2` high-fidelity. |
| `domain` | string | Physics domain (`neutronics`, `equilibrium`). |
| `title` | string | The gate's question / result, in plain language. |
| `verdict` | enum | `reproduced` (re-run from frozen inputs and matched) or `deferred` (a strengthening or scheduled item named openly, not yet a completed production number). |

## data/KFE-032_ladder.csv
The breeding ladder across modelling fidelity and blanket recipe (serials BR-L2-A7, BR-L2-A7b, BV-05B, P3-NEUT).
Drives Figure 1.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `basis` | string | n/a | The rung: modelling basis and recipe. |
| `value` | number | - | Net TBR for a single-point rung (blank for a range or the gate row). |
| `low` | number | - | Lower bound of a range rung (blank otherwise). |
| `high` | number | - | Upper bound of a range rung (blank otherwise). |
| `kind` | enum | n/a | `point` (a single net TBR), `range` (a low-to-high band) or `gate` (the 1.05 self-sufficiency reference line). |
| `gate` | string | n/a | Gate serial. |
| `highlight` | enum | n/a | `1` for the CAD-faithful single-null rung (the conservative, build-anchored value), `0` otherwise. |
| `note` | string | n/a | Context (recipe, method). |

## data/KFE-032_port_penalty.csv
The measured cost of real ports and divertor penetrations (serial BV-05B). Drives Figure 2.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `config` | string | n/a | Configuration (`intact torus (port-free)`, `single-null (resolved ports)`, `double-null (resolved ports)`) or the `self-sufficiency gate` reference. |
| `tbr` | number | - | Net TBR for the configuration (or the 1.05 gate value). |
| `penalty` | number | - | Leakage penalty from the intact torus (blank for the reference and the gate). |
| `kind` | enum | n/a | `reference` (the port-free intact torus), `resolved` (a resolved-port configuration) or `gate` (the 1.05 line). |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context. |

## data/KFE-032_economy.csv
The per-source neutron economy, M = TBR + parasitic absorption + leakage (serial BV-05B), single-null. Drives
Figure 3.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `component` | string | n/a | The economy component (`source neutron`, `beryllium (n,2n) multiplication`, `available (M)`, `tritium breeding (net TBR)`, `parasitic absorption + leakage`). |
| `value` | number | per source neutron | The component value. |
| `kind` | enum | n/a | `source`, `gain` (the multiplier top-up), `total` (M available), `consume` (breeding) or `loss` (parasitic + leakage). |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context. |

## data/KFE-032_canonical_anchors.csv
| Column | Type | Description |
|--------|------|-------------|
| `machine` | enum | `breeder` (or `burner` for the single distinct-magnet reference row). |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (e.g. `TBR_SN`, `L_port_SN`, `M_minus_1_SN`, `V_ratio`, `S_n`). `-` if none. |
| `value` | string | Frozen public value (ranges and signs kept as written, e.g. `-0.30`, `3.02e19`). |
| `unit` | string | Unit as written (`MA`, `T`, `m`, `MW`, `MeV`, `MeV/n`, `n/s`, `%`, `s`, `MB`; `-` for a dimensionless ratio). |
| `gate` | string | Gate serial the value resolves to. |

## inputs/KFE-032_public_anchors.json
The frozen public-canon anchor deck the record verifies against. `require_present` lists values that MUST appear in
the paper. Grouped `design_point`, `self_sufficiency`, `port_penalty`, `breeding_decomposition`,
`verification_solid`, `production_run`, `breeding_ladder`; each anchor carries `value`, `unit`, and `gate`. The DOI
field is the headline v2 DOI. The triangularity value is written with a Unicode minus in the paper and is
intentionally omitted from `require_present` to avoid a false ASCII substring miss.

## figures/KFE-032_figures_index.csv
| Column | Description |
|--------|-------------|
| `figure` | Figure id. |
| `file` | File name(s). |
| `caption` | Caption. |
| `alt` | Alt text. |
| `source_data` | The data file the figure is generated from. |
