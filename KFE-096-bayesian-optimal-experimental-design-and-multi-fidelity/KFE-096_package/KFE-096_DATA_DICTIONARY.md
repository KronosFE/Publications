# Data dictionary, KFE-096

Field definitions for every data file in this package. All values are public-canon anchors, extracted verbatim from the
frozen baseline.

## data/KFE-096_gates.csv  ·  data/KFE-096_gates.json
The public acceptance-criteria roster. One row per criterion / result.

| Column | Type | Description |
|--------|------|-------------|
| `serial` | string | Anchor serial (e.g. `KX-L1-A14`, `KX-L1-A14-BU`, `KX-L1-A15`, or `limitations`). `KX` = cross-machine reduced-order campaign entry; `-BU` = the burner addendum. |
| `machine` | enum | `breeder` (anchored to the Hyperion breeder) or `cross` (a cross-cutting / burner-transfer property). |
| `domain` | string | Result area (`surrogate-bo`, `calibration`, `exploration-edge`, `oed-acceptance`, `multifidelity-acceptance`, `calibration-robustness`, `burner-transfer`, `two-magnets`, `single-parameter`). |
| `title` | string | The criterion / result, in plain language. |
| `verdict` | enum | `reproduced` (demonstrated on frozen kernels) or `deferred` (an acceptance-gated / engineering-sequence item). |

## data/KFE-096_canonical_anchors.csv
The frozen design-point and design-system anchors.

| Column | Type | Description |
|--------|------|-------------|
| `machine` | enum | `breeder` or `cross`. |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (e.g. `I_p`, `Q`, `P_fus`, `f_G`, `T_i0`, `H_98`, `H_98_post`, `N_eff`, `Q_edge`, `Q_E`, `B_cp`, `B_plug`). |
| `value` | string | Frozen public value (e.g. `9.66`, `3.076`, `85.04`, `0.25 to 0.35`, `1.007`, `0.030`, `26`, `8.32`, `61`, `1.318`, `16.84`, `26.49`). |
| `unit` | string | Unit as written (`MA`, `-`, `MW`, `keV`, `T`, `%`). |
| `gate` | string | Anchor serial the value resolves to. |

## data/KFE-096_bo_convergence.csv
The surrogate-accelerated Bayesian optimisation trace (anchor KX-L1-A14). Drives Figure 1. One row per evaluation over
the 200-evaluation expected-improvement search.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `step` | number | n/a | Evaluation index, 0 to 199. |
| `gain_sampled` | number | - | Fusion gain Q sampled at the evaluation; expected-improvement acquisition explores the whole envelope. The ratified anchor Q = 3.076 appears among the samples. |
| `running_best` | number | - | Running-best gain; rises quickly and plateaus at the bound-limited envelope-edge optimum Q = 8.32. |

## data/KFE-096_calibration.csv
The Bayesian calibration posterior over the confinement multiplier (anchor KX-L1-A14). Drives Figure 2.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `H98` | number | - | Confinement-multiplier grid over the uniform prior support 0.90 to 1.10. |
| `prior_density` | number | - | Uniform prior density (constant 5.0 over the support). |
| `posterior_density` | number | - | Posterior density from a single 5 percent gain observation; peaks at the posterior mean 1.007 with standard deviation 0.030, bracketing the truth 1.0. |

## data/KFE-096_oed_vs_random.csv
The OED acceptance test: running-best gain against evaluation under information-driven versus random selection (anchor
KX-L1-A14), mean over 12 replicates with 10 to 90th-percentile bands.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `evaluation` | number | - | Evaluation index, 1 to 60. |
| `ei_mean` | number | - | Mean running-best gain under expected-improvement (information-driven) selection. |
| `ei_lo`, `ei_hi` | number | - | 10th and 90th percentile band for information-driven selection. |
| `random_mean` | number | - | Mean running-best gain under random selection. |
| `random_lo`, `random_hi` | number | - | 10th and 90th percentile band for random selection. |

## data/KFE-096_multifidelity.csv
The multi-fidelity acceptance test (anchor KX-L1-A14). Drives Figure 3.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `hf_equiv_cost` | number | units | Cumulative high-fidelity-equivalent cost, one nonlinear-gyrokinetic evaluation as the unit. |
| `single_fidelity_best` | number | - | Best gain found by the single-fidelity (gyrokinetics-only) search. |
| `multifidelity_best` | number | - | Best gain found by the fused reduced-order-plus-gyrokinetic search; reaches the target optimum Q = 8.32 at a small fraction of the single-fidelity spend. |

## data/KFE-096_calibration_noise.csv
The calibration-robustness sweep (anchor KX-L1-A14).

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `noise_percent` | number | % | Gain-observation noise level. |
| `posterior_sd` | number | - | Posterior standard deviation of H_98; grows with noise. At the frozen 5 percent operating noise it is 0.030. |
| `effective_sample_size` | number | - | Effective sample size of the 200 evaluations; falls as noise grows. At 5 percent it is 26. |

## data/KFE-096_burner_transfer.csv
The transfer of the Bayesian kernel to the D-3He tandem-mirror burner (anchor KX-L1-A14-BU).

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `evaluation` | number | - | Evaluation index, 1 to 200 (40 initial design points, including the anchor, then 160 expected-improvement evaluations). |
| `QE_sampled` | number | - | Engineering gain Q_E sampled at the evaluation; the ratified anchor Q_E = 1.318 appears among the samples. |
| `QE_running_best` | number | - | Running-best engineering gain; confirms Q_E = 1.318 as the operating point while the unconstrained search locates a modestly higher edge value. |

## data/KFE-096_architecture.csv
The Bayesian design architecture: the demonstrated kernel and the two layers built to it.

| Column | Type | Description |
|--------|------|-------------|
| `layer` | string | The demonstrated kernel (surrogate BO + calibration) or a layer built on it (OED acquisition loop, multi-fidelity fusion layer). |
| `acceptance_test` | string | The explicit, falsifiable acceptance test for the layer. |
| `status` | string | demonstrated, or demonstrated in simulation. |
| `gate` | string | The register serial(s) the layer resolves to. |

## inputs/KFE-096_public_anchors.json
The frozen public-canon anchor deck the record verifies against. `require_present` lists values that MUST appear in the
paper. Grouped `design_point`, `envelope`, `optimiser`, `calibration`, `burner`, `magnets`, `codes`; each anchor carries
`value`, `unit`, and `gate`. The DOI field is the headline v2 DOI. Generic scalars (the envelope box edges, the 15 keV /
1.0 anchor coordinates, the 12-replicate ensemble) are too generic for a reliable substring match and are lightly
represented in `require_present`.

## figures/KFE-096_figures_index.csv
| Column | Description |
|--------|-------------|
| `figure` | Figure id. |
| `file` | File name(s). |
| `caption` | Caption. |
| `alt` | Alt text. |
| `source_data` | The data file the figure is generated from. |
