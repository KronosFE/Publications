# Data dictionary, KFE-095

Field definitions for every data file in this package. All values are public-canon anchors, extracted verbatim from the
frozen baseline.

## data/KFE-095_canonical_anchors.csv
The frozen design-point and campaign anchors for both machines.

| Column | Type | Description |
|--------|------|-------------|
| `machine` | enum | `breeder`, `burner`, or `cross` (campaign-level). |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (e.g. `I_p`, `Q`, `P_fus`, `Q_E`, `f_n`, `B_cp`, `B_plug`). |
| `value` | string | Frozen public value (e.g. `9.66`, `3.076`, `85.04`, `16.84`, `1.318`, `5.44`, `26.49`). |
| `unit` | string | Unit as written (`MA`, `-`, `MW`, `m`, `T`, `%`). |
| `gate` | string | Anchor serial the value resolves to. |

## data/KFE-095_mc_summary.csv
The global Monte-Carlo summary, 40,000 samples per machine (anchors KX-L1-A5, KX-L1-A5-BU). Drives Figure 1 and the
results table.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `machine` | enum | n/a | `breeder` or `burner`. |
| `quantity` | string | n/a | The quantity of interest. |
| `symbol` | string | n/a | Symbol as written. |
| `anchor` | number | per quantity | Frozen design anchor; `-` where the quantity has no single anchor. |
| `mean` | number | per quantity | Ensemble mean over 40,000 samples. |
| `std` | number | per quantity | Ensemble standard deviation. |
| `p5` | number | per quantity | 5th percentile. |
| `p95` | number | per quantity | 95th percentile. |
| `unit` | string | n/a | Unit as written (`-`, `MW`, `kg/yr`, `%`, `keV`). |
| `gate` | string | n/a | Anchor serial. |

## data/KFE-095_sensitivity.csv
The variance-based and correlation drivers per machine (anchors HX-03, HX-05, KX-L1-A5, KX-L1-A5-BU). Drives Figure 2 and
the drivers table.

| Column | Type | Description |
|--------|------|-------------|
| `machine` | enum | `breeder` or `burner`. |
| `driver` | string | The uncertain input (confinement multiplier, core beta, plug density ratio, ion temperature). |
| `symbol` | string | Symbol as written (`H98`, `beta_c`, `n_plug`, `T_i`, `T_i0`). |
| `measure` | string | The sensitivity measure (first-order Sobol S1, total-effect Sobol ST, Saltelli reconstruction, Pearson r). |
| `value` | number | The index or correlation value. |
| `gate` | string | Anchor serial. |

## data/KFE-095_priors.csv
The input priors as explicit marginals (Table of priors). Breeder priors are truncated Gaussians; burner priors are
uniform over the qualified operating band.

| Column | Type | Description |
|--------|------|-------------|
| `machine` | enum | `breeder` or `burner`. |
| `input` | string | The uncertain input. |
| `symbol` | string | Symbol as written. |
| `distribution` | enum | `truncated Gaussian` or `uniform`. |
| `center_or_spread` | string | The marginal parameters (N(mu,sigma) or U[low,high]). |
| `low` | number | Lower truncation / support bound. |
| `high` | number | Upper truncation / support bound. |
| `unit` | string | Unit as written. |

## data/KFE-095_convergence.csv
The Monte-Carlo convergence traces (anchors KX-L1-A5-BU, HX-03). Drives Figure 3. Long form.

| Column | Type | Description |
|--------|------|-------------|
| `estimator` | enum | `QE_running_mean` (running burner engineering-gain mean) or `S1_Hf_running` (running Saltelli first-order Sobol estimate of the breeder confinement multiplier). |
| `n_samples` | integer | Sample count (direct ensemble N for the mean; Saltelli base-sample count N_b for the Sobol index). |
| `value` | number | The running estimate at that sample count. |

## data/KFE-095_gates.csv  ·  data/KFE-095_gates.json
The public results roster. One row per result / criterion.

| Column | Type | Description |
|--------|------|-------------|
| `serial` | string | Anchor serial, stable across versions (`KX-L1-A5`, `KX-L1-A5-BU`, `HX-03`, `HX-05`, `AG-DR-02`, `FREEZE-CONF`, `BU-L2-A6`). `KX` = cross-machine reduced-order; `HX` = sensitivity upgrade; `AG-DR` = net-power derisking; `BU` = burner-specific. |
| `machine` | enum | `breeder`, `burner`, or `cross`. |
| `domain` | string | Result domain (`uncertainty-quantification`, `global-sensitivity`, `verification`, `net-power`, `transport`). |
| `title` | string | The result, in plain language. |
| `verdict` | enum | `reproduced` (demonstrated on the regenerable ensembles) or `deferred` (a carried-open analysis that bounds the honest caveat). |

## inputs/KFE-095_public_anchors.json
The frozen public-canon anchor deck the record verifies against. `require_present` lists values that MUST appear in the
paper. Grouped `design_point_breeder`, `design_point_burner`, `breeder_ensemble`, `burner_ensemble`, `sensitivity`,
`verification`, `honest_gate`, `magnets`, `codes`; each anchor carries `value`, `unit`, and `gate`. The DOI field is the
headline v2 DOI. Generic values (the 40,000-sample ensemble size, the two independent ensembles, the 8 T on-axis field)
are too generic for a substring match and are intentionally omitted from `require_present`.

## figures/KFE-095_figures_index.csv
| Column | Description |
|--------|-------------|
| `figure` | Figure id. |
| `file` | File name(s). |
| `caption` | Caption. |
| `alt` | Alt text. |
| `source_data` | The data file the figure is generated from. |
