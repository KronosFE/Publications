# Data dictionary, KFE-084

Field definitions for every data file in this package. All values are public-canon anchors, extracted verbatim from the
frozen baseline. This record demonstrates a calibration-and-abstention layer on a 40,000-sample uncertainty budget; the
deferred row names the one open item (the exchangeability gate) openly.

## data/KFE-084_gates.csv  ·  data/KFE-084_gates.json
The public calibration-and-abstention gate roster. One row (object) per gate.

| Column | Type | Description |
|--------|------|-------------|
| `serial` | string | Gate serial, stable across versions (e.g. `KX-L1-A5`, `HX-03`, `KFE-CF-SH-073`, `KX-L1-A13`). `BR`/`KX`/`HX` lineage; `KFE-CF-SH-###` are the conformal/safety feature serials; `L1` reduced-order, `L2` high-fidelity/calibration; a suffix (e.g. `KX-L1-A5-burner`, `KFE-CF-SH-073-exch`) marks a sub-case or a deferred refinement. |
| `machine` | enum | `breeder` or `cross` (a cross-cutting computation/control method). |
| `layer` | string | Evidence layer / family (`L1` reduced-order, `L2` calibration/high-fidelity). |
| `domain` | string | Method domain (`equilibrium`, `uncertainty`, `sensitivity`, `calibration`, `abstention`, `safety`). |
| `title` | string | The gate's question / result, in plain language. |
| `verdict` | enum | `reproduced` (re-run from frozen inputs and matched) or `deferred` (an open refinement or a pre-registered target, named openly). |

## data/KFE-084_canonical_anchors.csv
The frozen design-point and budget/calibration/floor anchors.

| Column | Type | Description |
|--------|------|-------------|
| `machine` | enum | `breeder` or `cross`. |
| `quantity` | string | Human-readable name of the anchor. |
| `symbol` | string | Symbol used in the paper (e.g. `Q`, `beta_N`, `S1_H98`, `dev_max`). |
| `value` | string/number | The frozen value (ranges and tallies written as text, e.g. `1.34 to 8.51`, `3,000 of 3,000`). |
| `unit` | string | Physical unit (`-` for dimensionless; `%`, `MW`, `MA`, `kg/yr`, `beta_N`). |
| `gate` | string | Gate serial. |

## data/KFE-084_budget.csv
The calibrated uncertainty budget from the 40,000-sample Monte-Carlo campaign (gate KX-L1-A5). Drives Figure 1.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `quantity` | string | n/a | Figure of merit (fusion gain, fusion power, tritium production, normalised beta). |
| `symbol` | string | n/a | Symbol (`Q`, `P_fus`, `mT`, `beta_N`). |
| `P5` | number | mixed | Fifth percentile of the propagated distribution. |
| `mean` | number | mixed | Mean of the propagated distribution. |
| `P95` | number | mixed | Ninety-fifth percentile. |
| `anchor` | number | mixed | The frozen design-point anchor; blank where no single anchor applies (tritium). Always inside the P5 to P95 band. |
| `unit` | string | n/a | Physical unit (`-`, `MW`, `kg/yr`). |
| `gate` | string | n/a | Gate serial. |

## data/KFE-084_sensitivity.csv
The global sensitivity ranking of the gain budget (gates KX-L1-A5 rank correlation, HX-03 Sobol).

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `input` | string | n/a | The uncertain operating input. |
| `symbol` | string | n/a | Symbol (`H98`, `Ti0`, `fG`, `TBR_dt`, `sync_cal`). |
| `rank_corr` | number | n/a | Absolute Spearman rank correlation of the input with the fusion gain. |
| `S1` | number | n/a | First-order Sobol index on the gain variance (populated for the dominant driver). |
| `ST` | number | n/a | Total Sobol index on the gain variance (populated for the dominant driver). |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context. |

## data/KFE-084_coverage.csv
The conformal coverage calibration (gate KFE-CF-SH-073). Drives Figure 2.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `nominal` | number | n/a | Nominal coverage level `1 - alpha`. |
| `conformal_norm` | number | n/a | Empirical coverage of the normalised split-conformal wrapper; tracks nominal within the 3% band. |
| `naive_gaussian` | number | n/a | Empirical coverage of the naive Gaussian interval; under-covers in the right tail. |
| `conformal_dev_pct` | number | % | Absolute deviation of the conformal coverage from nominal, in percent; the maximum across the range is 1.0%. |
| `gate` | string | n/a | Gate serial. |

## data/KFE-084_quorum.csv
The selective-prediction risk-coverage curves for the ensemble-doubt quorum (gate KFE-CF-SH-027). Drives Figure 3.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `coverage` | number | n/a | Fraction of queries acted on (the most-confident first). |
| `single_healthy` | number | n/a | Selective risk ranked by a single healthy detector. |
| `single_fooled` | number | n/a | Selective risk when the loop trusts a single detector driven 20% over-confident; inflates sharply. |
| `quorum_clean` | number | n/a | Selective risk of the majority-of-three quorum with no corrupted channel. |
| `quorum_corrupted` | number | n/a | Selective risk of the majority quorum carrying the same corrupted channel; stays near the clean curve. |
| `gate` | string | n/a | Gate serial. |

## data/KFE-084_accept.csv
The pre-registered acceptance criteria and their demonstrated status (one row per inequality).

| Column | Type | Description |
|--------|------|-------------|
| `criterion` | string | The contract the safety layer must clear. |
| `requirement` | string | The inequality or condition required. |
| `demonstrated` | string | The demonstrated status on the frozen budget. |
| `gate` | string | Gate serial. |

## inputs/KFE-084_public_anchors.json
The frozen public-canon anchor deck used by `scripts/KFE-084_verify_canon.py`. Carries `require_present` (the public
values that must appear in the paper HTML) and the design-point, budget, sensitivity, conformal, quorum, floor and
robustness anchors, each with its gate serial. No internal values, no compute-environment hardware detail, no IP, no
financials.
