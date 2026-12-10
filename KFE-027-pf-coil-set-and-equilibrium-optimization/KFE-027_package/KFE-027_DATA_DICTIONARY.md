# Data dictionary, KFE-027

Field definitions for every data file in this package. All values are public-canon anchors, extracted verbatim from
the frozen baseline.

## data/KFE-027_gates.csv  ·  data/KFE-027_gates.json
The public equilibrium and stability gate roster. One row per gate.

| Column | Type | Description |
|--------|------|-------------|
| `serial` | string | Gate serial, stable across versions (e.g. `BR-L1-A12`). `BR` = breeder; `KX` = cross-cutting AI / surrogate; `L1` reduced-order, `L2` high-fidelity; a `-DW` suffix marks the owed direct delta-W eigenvalue solve. |
| `machine` | enum | `breeder`. |
| `layer` | string | Evidence layer: `L1` reduced-order, `L2` high-fidelity. |
| `domain` | string | Physics domain (`equilibrium`, `ideal-stability`, `surrogate`). |
| `title` | string | The gate's question / result, in plain language. |
| `verdict` | enum | `reproduced` (re-run from frozen inputs and matched) or `deferred` (a strengthening or scheduled item named openly, not yet a completed higher-fidelity solve). |

## data/KFE-027_boundary.csv
The target and converged Miller boundary parameters. Drives Figure 1 (the curves and the sixteen control points are
computed analytically from these parameters).

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `curve` | enum | n/a | `target` (the desired Miller negative-triangularity boundary) or `separatrix` (the converged free-boundary separatrix). |
| `R0` | number | m | Major radius of the Miller contour. |
| `a` | number | m | Minor radius of the Miller contour. |
| `kappa` | number | - | Elongation. |
| `delta` | number | - | Triangularity (negative). |
| `n_control` | integer | n/a | Number of isoflux control points sampled on the contour (target only; 0 for the separatrix). |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context. |

## data/KFE-027_beta_margins.csv
The normalized-beta values and the no-wall stability limits (gate BR-L2-A19). Drives Figure 2.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `case` | string | n/a | The normalized-beta case (`zero-dimensional`, `two-dimensional equilibrium`, `native profile family`) or the limit (`no-wall kink limit`, `no-wall Troyon limit`). |
| `beta_N` | number | - | The normalized beta, or the no-wall coefficient for a limit row. |
| `kind` | enum | n/a | `anchor` (a frozen normalized-beta value) or `limit` (a no-wall stability coefficient). |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context, including the margin to each limit. |

## data/KFE-027_magnets.csv
The three distinct magnet systems and their peak fields (gate BR-L1-A12). Drives Figure 3.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `system` | string | n/a | The magnet system (`PF vertical field`, `TF centrepost`, `burner plug coil`). |
| `peak_field_T` | number | T | Peak field. |
| `role` | string | n/a | The function of the magnet system. |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context; the three systems are kept rigorously distinct. |

## data/KFE-027_canonical_anchors.csv
| Column | Type | Description |
|--------|------|-------------|
| `machine` | enum | `breeder`. |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (e.g. `I_p`, `beta_p`, `delta_sep`, `q_95`, `l_i3`, `beta_N_2d`, `B_v`). `-` if none. |
| `value` | string | Frozen public value (ranges and signs kept as written, e.g. `-0.30`, `1.21e7`). |
| `unit` | string | Unit as written (`MA`, `T`, `m`, `m3`, `Pa`, `%`, `x` for a factor, `T.m`). `-` if dimensionless. |
| `gate` | string | Gate serial the value resolves to. |

## inputs/KFE-027_public_anchors.json
The frozen public-canon anchor deck the record verifies against. `require_present` lists values that MUST appear in
the paper. Grouped `design_point`, `converged_equilibrium`, `coil_set`, `stability`, `vertical_stability`,
`learned_operator`, `numerics`; each anchor carries `value`, `unit`, and `gate`. The DOI field is the headline v2
DOI. The triangularity value is written with a Unicode minus in the paper and is intentionally omitted from
`require_present` to avoid a false ASCII substring miss.

## figures/KFE-027_figures_index.csv
| Column | Description |
|--------|-------------|
| `figure` | Figure id. |
| `file` | File name(s). |
| `caption` | Caption. |
| `alt` | Alt text. |
| `source_data` | The data file the figure is generated from. |
