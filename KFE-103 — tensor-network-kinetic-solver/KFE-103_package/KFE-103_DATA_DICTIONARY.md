# Data dictionary, KFE-103

Field definitions for every data file in this package. All values are public-canon anchors, extracted verbatim from the
frozen baseline (gate KX-L1-A16).

## data/KFE-103_rank_error.csv
The central dataset: the low-rank compression of the 1D1V BGK distribution against bond dimension. Drives Figure 1.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `chi` | number | - | Bond dimension (retained Schmidt rank) of the tensor-train / matrix-product-state truncation. |
| `err_f` | number | - | Relative-L2 error of the distribution f against the dense reference at that bond dimension. |
| `err_density` | number | - | Relative-L2 error of the density moment n = integral f dv. |
| `err_temperature` | number | - | Relative-L2 error of the temperature moment T. |
| `storage_ratio` | number | - | Storage of the low-rank factors relative to the dense grid, chi(N_x+N_v+1)/(N_x N_v). |
| `regime` | enum | - | `coarse` (chi <= 2), `clean` (the clean-decay window 3 to 16), or `floor` (double-precision floor, chi >= 24). |

## data/KFE-103_singular_spectrum.csv
The normalized Schmidt (singular-value) spectrum of the converged distribution. Drives Figure 2.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `index` | number | - | Schmidt index r (1 is the leading mode). |
| `sigma_ratio` | number | - | Normalized singular value sigma_r / sigma_1 across the position-velocity cut. |

## data/KFE-103_entropy.csv
The Schmidt entanglement entropy and the first-mode weight against retained bond dimension. Drives the Figure 2 inset.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `chi` | number | - | Retained bond dimension. |
| `entropy_nats` | number | nats | Schmidt entanglement entropy S = -sum p_r ln p_r, with p_r = sigma_r^2 / sum sigma^2; saturates below 0.1 nats. |
| `p1_weight` | number | - | Probability weight p_1 of the leading Schmidt mode; above 0.98 at convergence. |

## data/KFE-103_dim_scaling.csv
The exact dense and tensor-train storage and per-step arithmetic counts against phase-space dimension, at N = 64,
chi = 8, streaming operator bond w = d + 1. A derived, exact formula evaluation (not a measured solve). Drives Figure 3.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `d` | number | - | Phase-space dimension. |
| `dense_storage` | number | real numbers | Dense grid storage N^d. |
| `tt_storage` | number | real numbers | Tensor-train storage dN chi^2. |
| `dense_ops` | number | operations | Dense per-step arithmetic, order N^d. |
| `tt_ops` | number | operations | Compressed per-step arithmetic, dN w^2 chi^2 + dN chi^3 with w = d + 1. |

## data/KFE-103_canonical_anchors.csv
| Column | Type | Description |
|--------|------|-------------|
| `machine` | enum | `method` (numerical-methods anchor), `breeder` (Hyperion design point), or `burner` (companion mirror burner). |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (e.g. `eps_chi8`, `chi`, `mem_ratio`, `S`, `p1`, `N_x`). `-` if none. |
| `value` | string | Frozen public value (scientific notation and signs kept as written, e.g. `2.9e-6`, `0.19`, `1.34`, `-0.30`). |
| `unit` | string | Unit as written (`MW`, `MA`, `T`, `m`, `nats`). `-` if dimensionless. |
| `gate` | string | Gate serial the value resolves to (`KX-L1-A16` for the method anchors; `register` for the design point). |

## data/KFE-103_gates.csv  ·  data/KFE-103_gates.json
The public acceptance-criteria roster for the single frozen gate KX-L1-A16. One row per criterion.

| Column | Type | Description |
|--------|------|-------------|
| `serial` | string | Gate serial (`KX-L1-A16` for every row; the one frozen anchor behind this record). |
| `machine` | enum | `cross-cutting` (a numerical-methods module serving both product lines). |
| `layer` | string | Evidence layer (`L1` design/anchor level). |
| `domain` | string | The acceptance criterion (`exponential-decay`, `engineering-accuracy`, `storage-economy`, `moment-fidelity`, `machine-floor`, `bounded-entropy`, `in-manifold-solver`, `dimensional-crossover`, `collisionless-rank-growth`, `higher-dimensional-cost`). |
| `title` | string | The criterion's result, in plain language. |
| `verdict` | enum | `reproduced` (re-run from frozen inputs and matched) or `deferred` (an honestly named scope limit or carried risk, not a completed demonstration beyond the collision-dominated anchor). |

## inputs/KFE-103_public_anchors.json
The frozen public-canon anchor deck the record verifies against. `require_present` lists values that MUST appear in the
paper HTML (checked by `scripts/KFE-103_verify_canon.py`). Grouped `method`, `design_point`, `burner`, `codes`; each
anchor carries `value`, `unit`, and `gate`. The DOI field is the headline v2 DOI. The triangularity value is written
with a Unicode minus in the paper and is intentionally omitted from `require_present` to avoid a false ASCII substring
miss.

## figures/KFE-103_figures_index.csv
| Column | Description |
|--------|-------------|
| `figure` | Figure id. |
| `file` | File name(s). |
| `caption` | Caption. |
| `alt` | Alt text. |
| `source_data` | The data file the figure is generated from. |
