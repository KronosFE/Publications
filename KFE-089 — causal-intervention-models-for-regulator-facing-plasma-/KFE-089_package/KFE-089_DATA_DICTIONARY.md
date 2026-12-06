# Data dictionary, KFE-089

Field definitions for every data file in this package. All values are public-canon anchors, extracted verbatim from the
frozen baseline.

## data/KFE-089_gates.csv  ·  data/KFE-089_gates.json
The public acceptance-criteria roster. One row per criterion / result.

| Column | Type | Description |
|--------|------|-------------|
| `serial` | string | Anchor serial, stable across versions (e.g. `KX-L1-A13`, `KX-L1-A11`, `KX-L1-A12`, `KX-L1-A20`, `KX-L1-A5`). `KX` = cross-machine reduced-order. |
| `machine` | enum | `breeder` (all anchors here serve the Hyperion breeder). |
| `domain` | string | The causal/control domain (`certified-intervention`, `intervention-selection`, `differentiable-mechanism`, `attributable-estimate`, `cross-implementation`, `population-attribution`, `ensemble-calibration`, `per-decision-explanation`, `safety-bow-tie`, `maturity-gated-authority`, `assurance-grade-extension`). |
| `title` | string | The criterion / result, in plain language. |
| `verdict` | enum | `reproduced` (demonstrated on frozen inputs), `constructed` (built on a demonstrated object), or `deferred` (an acceptance-gated target with a named retirement test). |

## data/KFE-089_canonical_anchors.csv
The frozen design-point and causal-and-explanatory anchors.

| Column | Type | Description |
|--------|------|-------------|
| `machine` | enum | `breeder` or `cross`. |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (e.g. `I_p`, `Q`, `P_fus`, `betaN_max`, `u_lo`, `h_min`, `RMS_psi`, `AUC_fused`, `S1_H98`). `-` if none. |
| `value` | string | Frozen public value (e.g. `9.66`, `3.076`, `85.04`, `16.84`, `3.500`, `4.200`, `0.139`, `0.980`, `0.885`). |
| `unit` | string | Unit as written (`MA`, `-`, `MW`, `m`, `T`, `%`, `ms`, `s`, `x`, `MJ`). |
| `gate` | string | Anchor serial the value resolves to. |

## data/KFE-089_clamp.csv
The certified intervention (anchor KX-L1-A13). Drives Figure 1.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `policy` | string | n/a | The policy (`unclamped greedy (u=1.25)` or `certified do(u) clamp`). |
| `max_betaN` | number | - | Peak normalised pressure reached over the 100-decision sequence (4.200 unclamped, 3.500 clamped). |
| `crossings_of_100` | number | - | Number of the 100 decisions that cross the safety barrier (50 unclamped, 0 clamped). |
| `h_min` | number | - | Minimum barrier value h(x) = betaN_max - betaN over the sequence (-0.700 unclamped, +0.000 clamped). |
| `window` | string | - | The certified action window the clamp selects within (`1.061 to 1.250`), or `none`. |
| `gate` | string | n/a | Anchor serial. |

## data/KFE-089_barrier.csv
The barrier-margin comparison over the full sequence (anchor KX-L1-A13).

| Column | Type | Description |
|--------|------|-------------|
| `quantity` | string | The barrier quantity (minimum barrier value, safety barrier, peak normalised pressure, barrier crossings). |
| `unclamped` | string | Value for the unclamped greedy loop. |
| `clamped` | string | Value for the certified clamp. |
| `note` | string | Plain-language note on the quantity. |
| `gate` | string | Anchor serial. |

## data/KFE-089_equilibrium.csv
The differentiable equilibrium mechanism the explanations are read from (anchor KX-L1-A11).

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `metric` | string | n/a | The error quantity (RMS flux error, acceptance target, prior attempt, Grad-Shafranov operator residual, maximum error). |
| `value_percent` | number | % | Error as a percentage of flux range (0.139 achieved, 1.0 target, 1.79 prior, 0.32 residual, 4.39 max). |
| `kind` | enum | n/a | `achieved`, `target`, `prior`, `consistency`, `max` (sets the bar colour). |
| `gate` | string | n/a | Anchor serial. |

## data/KFE-089_detection.csv
The attributable graph-network state estimator (anchors KX-L1-A12, KX-L1-A20). Drives Figure 3.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `detector` | string | n/a | The detector (fibre-Bragg strain-rate, magnetization, learned GNN, fused). |
| `AUC` | number | - | Area under the ROC (0.917, 0.977, 0.980, 0.992). |
| `TPR_at_1pct_FPR` | number | - | True-positive rate at a 1 percent false-positive rate (0.350, 0.683, 0.729, 0.852). |
| `kind` | enum | n/a | `single`, `learned`, or `fused`. |
| `gate` | string | n/a | Anchor serial. |

## data/KFE-089_sobol.csv
The population-level causal attribution (anchor KX-L1-A5). Drives Figure 2.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `input` | string | n/a | The input variable (confinement factor H_98, core ion temperature T_i0, D-T breeding ratio). |
| `output` | string | n/a | The output whose variance is decomposed (breeder gain Q, tritium output). |
| `S1` | number | - | First-order Sobol index (0.885, 0.116, 0.628). |
| `ST` | number | - | Total-order Sobol index (0.905, 0.184, 0.685); the gap S_T - S1 bounds the interaction effects. |
| `role` | string | n/a | `governor` or `secondary`. |
| `gate` | string | n/a | Anchor serial. |

## data/KFE-089_posterior.csv
The calibrated 40,000-sample ensemble the attribution is computed on (anchor KX-L1-A5).

| Column | Type | Description |
|--------|------|-------------|
| `parameter` | string | The envelope quantity (samples, mean gain, 5th/95th percentiles, frozen anchor gain, confinement posterior mean and spread, Monte-Carlo standard error). |
| `value` | string | Frozen value (40000, 3.847, 1.34, 8.51, 3.076, 1.007, 0.030, below 1). |
| `unit` | string | Unit as written (`-`, `% of mean`). |
| `note` | string | Plain-language note. |
| `gate` | string | Anchor serial. |

## inputs/KFE-089_public_anchors.json
The frozen public-canon anchor deck the record verifies against. `require_present` lists values that MUST appear in the
paper. Grouped `design_point`, `certified_intervention`, `equilibrium_mechanism`, `attributable_estimate`,
`population_attribution`, `uncertainty`, `magnets`, `codes`; each anchor carries `value`, `unit`, and `gate`. The DOI
field is the headline v2 DOI. Generic values (the 40,000-sample envelope, the 1 percent target, the 8 T on-axis field)
are too generic for a substring match and are intentionally omitted from `require_present`.

## figures/KFE-089_figures_index.csv
| Column | Description |
|--------|-------------|
| `figure` | Figure id. |
| `file` | File name(s). |
| `caption` | Caption. |
| `alt` | Alt text. |
| `source_data` | The data file the figure is generated from. |
