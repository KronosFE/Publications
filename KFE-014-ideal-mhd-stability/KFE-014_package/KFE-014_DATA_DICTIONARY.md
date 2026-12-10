# Data dictionary, KFE-014

Field definitions for every data file in this package. All values are public-canon anchors, extracted verbatim
from the frozen baseline.

## data/KFE-014_gates.csv  ·  data/KFE-014_gates.json
The public stability gate roster for the equilibrium-and-ideal-stability study. One row per gate.

| Column | Type | Description |
|--------|------|-------------|
| `serial` | string | Gate serial, stable across versions (e.g. `BR-L1-A12`). `BR` = breeder; `HX` = cross-check / verification; `BV` = vertical; `CX` = limit/extension case; `KX` = KODEX surrogate; `-RW` suffix = owed resistive-wall solve. |
| `machine` | enum | `breeder`. |
| `layer` | string | Evidence layer: `L1` reduced-order · `L2` high-fidelity. |
| `domain` | string | Physics domain (`equilibrium`, `convergence`, `ideal-stability`, `vertical-stability`, `surrogate`). |
| `title` | string | The gate's question / result, in plain language. |
| `verdict` | enum | `reproduced` (re-run from frozen inputs and matched) or `deferred` (a strengthening item named openly, not yet a completed production number). |

## data/KFE-014_margins.csv
The ideal-MHD margins at the frozen design point. Drives Figure 1.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `gate` | string | n/a | Gate serial. |
| `mode` | string | n/a | Ideal-MHD mode / limit (Troyon, external kink, Mercier, ballooning). |
| `metric` | string | n/a | The quantity tested (beta_N, D_I, alpha). |
| `operating` | number | - | The operating value (for beta-based limits, the operating or band-edge beta_N). |
| `limit` | number | - | The no-wall ideal limit (for beta-based modes). |
| `margin_low` | number | x | Low end of the margin factor (limit / operating). |
| `margin_high` | number | x | High end of the margin factor. |
| `status` | string | n/a | `met`, `binding`, or `stable`. |
| `conditions` | string | n/a | The conditions that make the result hold. |

## data/KFE-014_vertical.csv
The open-loop axisymmetric vertical growth as a function of elongation (gates BV-03, BR-CX-06). Drives Figure 2.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `gate` | string | n/a | Gate serial. |
| `kappa` | number | - | Elongation. |
| `gamma_tau_w` | number | - | Open-loop vertical growth, the product of growth rate and wall resistive time. The value `999` marks the ideal-wall divergence at the critical elongation (growth unbounded). |
| `note` | string | n/a | Context. |

## data/KFE-014_grid_convergence.csv
The Richardson grid-convergence sequence (gate HX-06). Drives Figure 3.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `mesh` | string | n/a | `coarse`, `medium`, `fine`, or `extrapolated`. |
| `N` | string | - | Mesh size per side (129/257/513), or `inf` for the continuum. |
| `h_norm` | number | - | Mesh spacing normalized to the coarse mesh (1.0 coarse, 0 continuum). |
| `metric_beta_N` | number | - | The integral equilibrium metric (normalized beta) at that mesh. |
| `note` | string | n/a | Context. |

## data/KFE-014_canonical_anchors.csv
| Column | Type | Description |
|--------|------|-------------|
| `machine` | enum | `breeder`. |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (e.g. `beta_N`, `q_95`, `gamma_tau_w`, `kappa_c`). `-` if none. |
| `value` | string | Frozen public value (ranges and signs kept as written, e.g. `-0.30`, `1.15`). |
| `unit` | string | Unit as written (`T`, `MA`, `m`, `ms`, `%`, `x` for a factor, `1/s`, `V/m`). `-` if dimensionless. |
| `gate` | string | Gate serial the value resolves to. |

## inputs/KFE-014_public_anchors.json
The frozen public-canon anchor deck the record verifies against. `require_present` lists values that MUST appear
in the paper. Grouped `design_point`, `equilibrium`, `grid_convergence`, `margins`, `vertical`, `surrogate`; each
anchor carries `value`, `unit`, and `gate`. The DOI field is the headline v2 DOI. The triangularity value is
written with a Unicode minus in the paper and is intentionally omitted from `require_present` to avoid a false
ASCII substring miss.

## figures/KFE-014_figures_index.csv
| Column | Description |
|--------|-------------|
| `figure` | Figure id. |
| `file` | File name(s). |
| `caption` | Caption. |
| `alt` | Alt text. |
| `source_data` | The data file the figure is generated from. |
