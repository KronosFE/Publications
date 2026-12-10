# Data dictionary, KFE-090

Every data file is public-safe: frozen public-canon anchors with their serials, no internal basis strings, no
compute-environment hardware detail, no financials. All values are held exactly to the frozen baseline.

### data/KFE-090_canonical_anchors.csv
The design point and the headline operations metrics.
| Column | Type | Units | Description |
|--------|------|-------|-------------|
| machine | text | - | breeder, burner, or cross (cross-cutting) |
| quantity | text | - | human-readable name of the anchor |
| symbol | text | - | symbol used in the paper |
| value | number/text | see unit | frozen anchor value (ratios such as 19/19 are text) |
| unit | text | - | physical unit or dimensionless marker |
| gate | text | - | register serial that freezes the value |

### data/KFE-090_gate.csv
The frozen-anchor reproduction matrix: 19 anchors by 3 environments, every cell a pass.
| Column | Type | Units | Description |
|--------|------|-------|-------------|
| anchor | text | - | the frozen anchor being reproduced |
| machine | text | - | breeder, burner, or cross |
| in_house_HPC | text | - | reproduction status on the in-house HPC node (pass) |
| GPU_HPC_campaign | text | - | reproduction status on the GPU HPC campaign (pass) |
| cold_reproduction | text | - | reproduction status in the cold-reproduction environment built from the manifest (pass) |
| gate | text | - | register serial (KX-L1-A10 engine, KX-L1-A6 formal V&V) |

### data/KFE-090_pinn.csv
Drives Figure 2: the equilibrium-surrogate accuracy and consistency.
| Column | Type | Units | Description |
|--------|------|-------|-------------|
| metric | text | - | prior attempt, acceptance target, delivered RMS error, or operator residual |
| value_percent | number | % | value as a percentage of the flux range |
| kind | text | - | prior / target / achieved / consistency (controls the figure colour) |
| gate | text | - | register serial (KX-L1-A11) |

### data/KFE-090_auc.csv
Drives Figure 3: weak-fault detection.
| Column | Type | Units | Description |
|--------|------|-------|-------------|
| detector | text | - | strain-rate, magnetization, learned ensemble, or matched-filter fusion ceiling |
| AUC | number | - | area under the receiver-operating characteristic |
| TPR_at_1pct_FPR | number | - | true-positive rate at a 1 percent false-positive rate |
| kind | text | - | single / ensemble / ceiling (controls the figure highlight) |
| gate | text | - | register serial (KX-L1-A12) |

### data/KFE-090_components.csv
Drives Figure 1: the component acceptance scorecard.
| Column | Type | Units | Description |
|--------|------|-------|-------------|
| component | text | - | the MLOps component that feeds the gate |
| metric | text | - | its headline demonstrated metric |
| acceptance | number | - | acceptance fraction (1.0 = full pass) for the bar length |
| gate | text | - | register serial |

### data/KFE-090_calibration.csv
The ABC-calibrated confinement posterior and the bound-limited Bayesian-optimisation corner.
| Column | Type | Units | Description |
|--------|------|-------|-------------|
| quantity | text | - | the quantity (gain, fusion power, posterior mean/sd, evaluations, ESS) |
| anchor | number | see unit | the ratified anchor value |
| bo_corner | number/text | see unit | the Bayesian-optimisation corner value, where applicable (a bound-limited artifact) |
| unit | text | - | unit |
| gate | text | - | register serial (KX-L1-A14) |
| note | text | - | short explanation |

### data/KFE-090_gates.csv  /  data/KFE-090_gates.json
The public acceptance roster rendered in the sortable table.
| Field | Type | Description |
|-------|------|-------------|
| serial | text | register serial or roadmap marker |
| domain | text | the discipline the row belongs to |
| component | text | the component / result |
| result | text | the demonstrated anchor and its acceptance test |
| verdict | text | `reproduced` (demonstrated / constructed) or `deferred` (artifact / roadmap) |

### inputs/KFE-090_public_anchors.json
The frozen public-canon anchor deck: `require_present` is the list of substrings the canon checker asserts are present in
the paper HTML; `design_point`, `gate`, `surrogate`, `detection`, `calibration`, `magnets` and `codes` carry the anchors
with values, units and serials; `deferred_items` records the honest gate; `related_kronos_papers` lists the interlinked
Dec 2026 Edition DOIs.

### figures/KFE-090_figures_index.csv
| Column | Type | Description |
|--------|------|-------------|
| figure | text | figure id (fig1, fig2, fig3) |
| file | text | output file stem and formats |
| caption | text | figure caption |
| alt | text | long-form alt text |
| source_data | text | the CSV the figure is generated from |
