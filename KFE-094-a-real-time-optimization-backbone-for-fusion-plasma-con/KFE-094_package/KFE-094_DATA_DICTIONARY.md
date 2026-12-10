# Data dictionary, KFE-094

Field definitions for every data file in this package. All values are public-canon anchors, extracted verbatim from the
frozen baseline.

## data/KFE-094_gates.csv  ·  data/KFE-094_gates.json
The public acceptance-criteria roster. One row per criterion / result.

| Column | Type | Description |
|--------|------|-------------|
| `serial` | string | Anchor or productization serial (e.g. `KX-L1-A13`, `KX-L1-A16`, `KX-L1-A21`, `SH-184`, `KFE-CF-BR-112`, `KFE-CF-SH-184`, or `limitations`). `KX` = cross-machine reduced-order; `SH` = subsystem-hardening; `KFE-CF` = control-and-firmware productization. |
| `machine` | enum | `breeder` (anchored to the Hyperion breeder) or `cross` (a cross-cutting substrate property). |
| `domain` | string | Engine / topic (`certified-qp`, `forward-invariance`, `reduced-basis`, `real-time-speedup`, `adjoint-sensitivity`, `setpoint-window`, `tritium-floor`, `hard-real-time`, `within-period-gate`, `reduced-model`, `scalar-to-multivariable`). |
| `title` | string | The criterion / result, in plain language. |
| `verdict` | enum | `reproduced` (demonstrated on frozen kernels, or a demonstrated architectural property) or `deferred` (an acceptance-gated / engineering-sequence item). |

## data/KFE-094_canonical_anchors.csv
The frozen design-point and backbone anchors.

| Column | Type | Description |
|--------|------|-------------|
| `machine` | enum | `breeder` or `cross`. |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (e.g. `I_p`, `Q`, `P_fus`, `betaN_max`, `eps_8`, `rho_8`, `I_p_lo`, `q95_max`, `B_cp`, `B_plug`). `-` if none. |
| `value` | string | Frozen public value (e.g. `9.66`, `3.076`, `85.04`, `3.5`, `4.20`, `3.500`, `2.9e-6`, `0.1875`, `8.779`, `9.656`, `18.85`, `16.84`, `26.49`). |
| `unit` | string | Unit as written (`MA`, `-`, `MW`, `m`, `T`, `s^-1`, `MJ`, `s`, `x`, `dpa fpy^-1`, `kg yr^-1`, `%`). |
| `gate` | string | Anchor serial the value resolves to. |

## data/KFE-094_cbf_clamp.csv
The certified control-barrier QP clamp trace (anchor KX-L1-A13). Drives Figure 1. One row per control step over the
100-step, 10 ms/step horizon; a transient disturbance ramp drives the normalised beta up and recedes.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `step` | number | n/a | Control step index, 0 to 99 (10 ms each). |
| `betaN_unclamped` | number | - | Normalised beta of the unclamped greedy (u = 1.25) loop; peaks at 4.20, above the 3.5 ceiling on 50 steps. |
| `betaN_clamped` | number | - | Normalised beta of the CBF-clamped loop; held at a maximum 3.500, never above the ceiling. |
| `barrier_unclamped` | number | - | Barrier value 3.5 - betaN for the unclamped loop; goes negative. |
| `barrier_clamped` | number | - | Barrier value for the clamped loop; stays non-negative (minimum +0.000), the discrete confirmation of forward invariance. |
| `u_clamped` | number | - | Clamp command; a bounded, non-saturating band in [1.06, 1.25] that never reaches the 0.5 floor. |

## data/KFE-094_reduced_basis.csv
The reduced-basis (POD-Galerkin) convergence on the 128x64 Bhatnagar-Gross-Krook problem (anchor KX-L1-A16). Drives
Figure 2.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `rank` | number | - | Retained POD rank r (4, 8, 16). |
| `rel_error` | number | - | Schmidt-Eckart-Young-Mirsky-optimal relative error (4.7e-3, 2.9e-6, 2.2e-10). |
| `storage_fraction` | number | - | Low-rank storage fraction rho_r = r(m+n+1)/mn with m = 128, n = 64; the rank-8 fraction is 0.1885 (the source headline rounds to 0.1875 ~ 0.19). |

## data/KFE-094_setpoint_window.csv
The coupled setpoint window scan (anchor KX-L1-A21). Drives Figure 3.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `I_p_MA` | number | MA | Plasma current grid. |
| `q95` | number | - | Edge safety factor q95(I_p) = K / I_p, with K set so q95 = 3.3 at the 8.779 MA lower edge. |
| `dpa_rate` | number | dpa/fpy | Centrepost displacement-damage rate D(I_p) = 18.85 (I_p / 9.656)^3; meets its 18.85 ceiling at the upper edge. |
| `tritium_rate_kg_yr` | number | kg/yr | Tritium production; minimum 3.17 across the window, above the 1.87 floor (non-binding). |
| `feasible` | enum | n/a | 1 inside the admissible window [8.779, 9.656] MA, 0 outside. |

## data/KFE-094_adjoint_check.csv
The adjoint-sensitivity verification (anchors SH-032, SH-184).

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `fd_step` | number | - | Finite-difference step size (1e-14 to 1e-1). |
| `fd_error` | number | - | Finite-difference gradient error = truncation O(step) + round-off O(eps_mach/step); minimised near 1e-8. |
| `adjoint_error` | number | - | Adjoint (reverse-mode) gradient error, exact to machine precision (flat ~1e-12), far below the 1e-3 acceptance gate. |

## data/KFE-094_latency_budget.csv
The eight-layer control-stack timing matrix (hard design budgets, not measured latencies).

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `operation` | string | n/a | The control operation. |
| `layer` | string | n/a | The stack layer(s) it occupies (L0 to L7). |
| `budget` | string | n/a | The hard design budget, as written. |
| `budget_seconds` | number | s | The budget in seconds, for plotting / ordering. |
| `enforced_by` | string | n/a | What enforces the budget (FPGA edge, synchronised gate, hard real-time boundary, GPU twin, offline HPC). |

## data/KFE-094_backbone.csv
The four productized backbone components.

| Column | Type | Description |
|--------|------|-------------|
| `component` | string | The productized engine (real-time QP solver, reduced-basis solver, setpoint-optimization service, adjoint-sensitivity engine). |
| `built_to_kernel` | string | The demonstrated kernel and its register serial. |
| `serial` | string | The productization serial (KFE-CF-BR-112, KFE-CF-SH-183, KFE-CF-SH-186, KFE-CF-SH-184). |
| `acceptance_test` | string | The within-period acceptance test the engine must pass before it is granted control authority. |

## inputs/KFE-094_public_anchors.json
The frozen public-canon anchor deck the record verifies against. `require_present` lists values that MUST appear in the
paper. Grouped `design_point`, `cbf_qp`, `reduced_basis`, `adjoint`, `setpoint`, `stack`, `magnets`, `codes`; each
anchor carries `value`, `unit`, and `gate`. The DOI field is the headline v2 DOI. Generic values (the 128x64 BGK grid,
the 100-step horizon, the alpha = 2.0 gain and the 8 T on-axis field) are too generic for a substring match and are
intentionally omitted from `require_present`.

## figures/KFE-094_figures_index.csv
| Column | Description |
|--------|-------------|
| `figure` | Figure id. |
| `file` | File name(s). |
| `caption` | Caption. |
| `alt` | Alt text. |
| `source_data` | The data file the figure is generated from. |
