# Data dictionary, KFE-087

Field definitions for every data file in this package. All values are public-canon anchors, extracted verbatim from the
frozen baseline. The transfer, ROC, coverage and fleet series are the frozen outputs of the deterministic synthetic study
(seed 20260726) that demonstrates the transfer mechanism.

## data/KFE-087_gates.csv  ·  data/KFE-087_gates.json
The acceptance-criteria and basis roster. One row per criterion or grounded basis.

| Column | Type | Description |
|--------|------|-------------|
| `serial` | string | Register serial, stable across versions. `KX-L1-A7` = the nine-device extrapolation ledger and the design-point canon; `KFE-CF-SH-178` = the transfer bridge and its acceptance contract (gate, rollback, lineage); `KFE-CF-SH-050` = cross-machine source post-diction; `A.9.24` = the federated-fleet roadmap item. |
| `machine` | enum | `cross-cutting` (the transfer bridge and its basis) or `fleet` (the forward-path federated layer). |
| `criterion` | string | The acceptance-criterion tag (`A1`-`A6`) where the row is one of the pre-registered inequalities, else `-`. |
| `domain` | string | Result domain (`transfer-gain`, `conformal-coverage`, `gated-promotion`, `rollback`, `lineage`, `authority-cap`, `multi-device-basis`, `source-postdiction`, `federated-learning`, `on-machine-gain`). |
| `title` | string | The result, in plain language. |
| `verdict` | enum | `reproduced` (a register-grounded value re-run and matched, or a governance guarantee in place now), `demonstrated` (a frozen result of the deterministic synthetic study), or `deferred` (a pre-registered acceptance target or forward-path item named openly). |

## data/KFE-087_transfer.csv
The deterministic synthetic transfer study: held-out target AUC against the number of labelled target shots. Drives
Figure 1.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `n_t` | number | shots | Number of labelled target shots the model is fine-tuned on (log axis). |
| `from_scratch` | number | - | Held-out target AUC of the from-scratch (target-only) model. |
| `transfer` | number | - | Held-out target AUC of the transfer (pre-train plus fine-tune) model. |
| `published_gain` | number | AUC | The frozen headline transfer gain as reported (rounded independently of the two-decimal AUCs; +0.05 at n_t = 5). |

## data/KFE-087_roc.csv
The target receiver-operating characteristic at the n_t = 12 cold-start budget for three models. Synthetic illustrative curve points
whose trapezoid areas equal the learning-curve AUCs at n_t = 12 (transfer 0.75, from-scratch 0.72, source-only 0.66).

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `fpr` | number | - | False-positive rate. |
| `transfer_tpr` | number | - | True-positive rate of the transfer model (area 0.75). |
| `scratch_tpr` | number | - | True-positive rate of the from-scratch model (area 0.72). |
| `source_tpr` | number | - | True-positive rate of the source-only model applied with no fine-tuning (area 0.66). |
| `note` | string | - | Marks the curves as synthetic (first row). |

## data/KFE-087_coverage.csv
The coverage calibration on the shifted target. Drives Figure 2.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `nominal` | number | - | Nominal coverage level 1 - alpha. |
| `raw_cov` | number | - | Empirical coverage of the raw transferred model (under-covers off its calibration distribution). |
| `conformal_cov` | number | - | Empirical coverage after split-conformal recalibration under covariate shift (mean absolute miscoverage about 1 percent). |

## data/KFE-087_devices.csv
The source machines, the ledger edge and the breeder in two dimensionless planes. Published overview values for the
sources; the breeder point is the frozen configuration-22021 canon.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `machine` | string | n/a | `TCV`, `DIII-D`, `NSTX`, `ledger_edge`, or `Hyperion_breeder`. |
| `aspect_ratio` | number | - | Aspect ratio A = R_0 / a; `-` for the ledger edge. |
| `kappa_max` | number | - | Maximum elongation; `-` for the ledger edge. |
| `B0_T` | number | T | Representative or maximum toroidal field. |
| `Ip_MA` | number | MA | Representative or maximum plasma current. |
| `kind` | enum | n/a | `source`, `envelope` (the nine-device ledger edge), or `target`. |
| `note` | string | n/a | Context. |

## data/KFE-087_ledger.csv
The frozen extrapolation ledger (register anchor KX-L1-A7). Drives Figure 3.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `quantity` | string | n/a | The ledger quantity (`field_extrapolation`, `current_extrapolation`, `density_extrapolation`, `ratio_min/max/mean/sd`, `scaling_scatter`, `tau_E`). |
| `value` | number | varies | The frozen value. |
| `unit` | string | n/a | `x` (reach factor), `-` (dimensionless ratio), `%` (scatter), `s` (confinement time). |
| `kind` | enum | n/a | `reach` (breeder beyond the ledger edge), `postdiction` (the nine-device confinement ratio), `reference`, or `target`. |
| `note` | string | n/a | Context. |

## data/KFE-087_fleet.csv
The federated-fleet forward path (register roadmap A.9.24): held-out new-unit disruption-warning AUC against the number of
contributing units.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `units` | number | - | Number of contributing fleet units m. |
| `federated` | number | - | New-unit AUC for federated averaging that shares only model updates (0.76 at one unit to 0.83 at four). |
| `centralised` | number | - | New-unit AUC for the privacy-costly centralised baseline that pools raw shots (0.80 at four units). |
| `single` | number | - | New-unit AUC for a single-unit baseline (flat at 0.76). |

## data/KFE-087_canonical_anchors.csv
| Column | Type | Description |
|--------|------|-------------|
| `machine` | enum | `breeder`, `cross` (the distinct burner magnet), or `study` (the deterministic-study metadata). |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (e.g. `I_p`, `B_cp`, `r_Ip`, `auc_transfer_5`, `tau_E`). `-` if none. |
| `value` | string | Frozen public value (scientific notation and signs kept as written, e.g. `9.66`, `16.84`, `-0.30`, `1.48`, `0.68`, `22021`, `20260726`). |
| `unit` | string | Unit as written (`MA`, `MW`, `T`, `m`, `s`, `x`, `AUC`, `%`). `-` if dimensionless. |
| `gate` | string | Register serial the value resolves to. |

## inputs/KFE-087_public_anchors.json
The frozen public-canon anchor deck the record verifies against. `require_present` lists values that MUST appear in the
paper. Grouped `design_point`, `source_machines`, `ledger`, `transfer_study`, `roc`, `coverage`, `fleet`, `governance`,
`magnets`, `codes`, `deferred_items`; each anchor carries `value`, `unit`, and `gate`. The DOI field is the headline v2
DOI. The triangularity value is written with a Unicode minus in the paper and is intentionally omitted from
`require_present` to avoid a false ASCII substring miss.

## figures/KFE-087_figures_index.csv
| Column | Description |
|--------|-------------|
| `figure` | Figure id. |
| `file` | File name(s). |
| `caption` | Caption. |
| `alt` | Alt text. |
| `source_data` | The data file the figure is generated from. |
