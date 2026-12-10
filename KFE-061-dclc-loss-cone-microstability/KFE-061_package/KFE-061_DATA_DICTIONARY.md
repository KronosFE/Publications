# Data dictionary, KFE-061

Field definitions for every data file in this package. All values are public-canon anchors, extracted verbatim from the
frozen baseline.

## data/KFE-061_gates.csv  ·  data/KFE-061_gates.json
The public plug-microstability gate roster. One row per gate.

| Column | Type | Description |
|--------|------|-------------|
| `serial` | string | Gate serial, stable across versions (e.g. `BU-L2-A5`, `BU-L2-A7`, `AG-CX-03`). `BU` = burner; `AG` = Aegis housing; `CX` marks a cross-check (PIC) serial; `L1` reduced-order, `L2` higher-fidelity kinetic. |
| `machine` | enum | `burner`. |
| `layer` | string | Evidence layer / family (`L1`, `L2`). |
| `domain` | string | Physics domain (`microstability`, `kinetics`, `transport`, `plug-potential`, `power-balance`). |
| `title` | string | The gate's question / result, in plain language. |
| `verdict` | enum | `reproduced` (re-run from frozen inputs and matched) or `deferred` (the open or managed item, named openly: the on-knee marginal pass, the gradient input, the residual AIC branch, and the separate plug-potential gate). |

## data/KFE-061_canonical_anchors.csv
The frozen plug operating point and derived microstability quantities (anchors BU-L2-A5/A7).

| Column | Type | Description |
|--------|------|-------------|
| `machine` | enum | `burner`. |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (e.g. `B`, `n_i`, `T_perp`, `R_m`, `theta_LC`, `beta_perp`, `rho_i`, `(L_n/rho_i)_c`). |
| `value` | string | Frozen public value (exponents and ranges kept as written, e.g. `17`, `4.16e21`, `90`, `4.61`, `27.76`, `0.52`, `25.3`). |
| `unit` | string | Unit as written (`-`, `T`, `m^-3`, `keV`, `MHz`, `deg`, `mm`, `cm`, `%`). |
| `gate` | string | Gate serial the value resolves to. |

## data/KFE-061_boundary.csv
The DCLC marginal-stability boundary (gate BU-L2-A5). Drives Figure 1. One row per plug-edge gradient scale.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `Ln_over_rho_i` | number | - | Plug-edge density-gradient scale in ion gyroradii (16, 20, 24, 25, 25.3, 26, 30, 50, 80). |
| `f_crit_pct` | number | % | Critical warm-ion fraction returning marginal stability at that gradient; the smallest fill that clears DCLC. |
| `gamma_bare_over_wci` | number | - | Bare-drive peak growth γ_max(f_w = 0)/Ω_ci (undriven plug). Blank at the design-knee row 25.3. |
| `gamma_design_over_wci` | number | - | Peak growth at the 6.25% design fill, γ_max/Ω_ci; falls to zero for L_n/ρ_i ≥ 26, with an on-knee residual 0.034 at the demanding gradient L_n/ρ_i ≈ 25. |
| `status` | enum | n/a | `unstable`, `residual`, `design-fill-crosses` (the knee at 25.3), or `stable`. |
| `gate` | string | n/a | Gate serial. |

## data/KFE-061_aic.csv
The residual-AIC sweep (gate BU-L2-A7 / AG-CX-07). Drives Figure 2. DCLC collapses with the warm fill at the demanding
gradient (L_n/ρ_i ≈ 25, tied to the boundary table); the AIC branch stays flat.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `f_w_pct` | number | % | Warm-ion fill fraction swept in the PIC runs (0, 3, 6.25, 10). |
| `dclc_gamma_over_wci` | number | - | DCLC growth γ/Ω_ci at that fill (at the demanding gradient): 0.432 undriven, 0.034 at the design fill, quenched by 10%. |
| `aic_gamma_over_wci` | number | - | AIC growth γ/Ω_ci: flat at 0.037 across the whole sweep (R² ≥ 0.987); a warm fill does not remove it. |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context. |

## data/KFE-061_stabilizer.csv
The energetic kinetic-stabilizer sweep (gate AG-CX-03). Drives Figure 3. Monotonic quench of the AIC residual with the
energetic-stabilizer fraction.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `f_s` | number | - | Energetic near-isotropic stabilizer fraction (0.00, 0.15, 0.30, 0.45). |
| `aic_gamma_over_wci` | number | - | AIC growth γ/Ω_ci: 0.037 → 0.024 → 0.011 → 0.000 (suppressed). The endpoints and steps are frozen anchors. |
| `amp_ratio_thermal` | number | x | Saturated fluctuation amplitude in units of the thermal level. The endpoints 145× (f_s = 0) and 3× (f_s = 0.45) are frozen anchors; the intermediate values (48×, 13×) are illustrative of the monotone decline. |
| `status` | enum | n/a | `residual`, `falling`, or `suppressed`. |
| `gate` | string | n/a | Gate serial. |

## data/KFE-061_verification.csv
The convergence and cross-code verification ledger (methodology; anchors BU-L2-A5/A7).

| Column | Type | Description |
|--------|------|-------------|
| `test` | string | The verification test (analytic reproduction, velocity-grid convergence, PIC cell-size and particle-count convergence, cross-code DCLC threshold and AIC residual). |
| `quantity` | string | The quantity checked. |
| `result` | string | The pass result (e.g. analytic ≤ 1.2e-6; grid < 0.3%; cross-code 5.9% reproduces 6.25% = 1/16). |
| `gate` | string | Gate serial. |

## inputs/KFE-061_public_anchors.json
The frozen public-canon anchor deck the record verifies against. `require_present` lists values that MUST appear in the
paper. Grouped `plug_operating_point`, `dclc_boundary`, `aic_residual`, `kinetic_stabilizer`, `cross_code`,
`burner_context`, `codes`; each anchor carries `value`, `unit`, and `gate`. The DOI field is the headline v2 DOI. The
plug density ratio 16, the mirror-throat field 17 T, the warm-fill temperature 9 keV and the thermal gyroradius 3.6 mm
are too generic for a substring match and are intentionally omitted from `require_present`.

## figures/KFE-061_figures_index.csv
| Column | Description |
|--------|-------------|
| `figure` | Figure id. |
| `file` | File name(s). |
| `caption` | Caption. |
| `alt` | Alt text. |
| `source_data` | The data file the figure is generated from. |
