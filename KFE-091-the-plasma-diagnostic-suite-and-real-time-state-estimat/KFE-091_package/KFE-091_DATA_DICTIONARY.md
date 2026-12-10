# Data dictionary, KFE-091

Field definitions for every data file in this package. All values are public-canon anchors, extracted verbatim from the
frozen baseline.

## data/KFE-091_gates.csv  ·  data/KFE-091_gates.json
The public acceptance-criteria roster. One row per criterion / result.

| Column | Type | Description |
|--------|------|-------------|
| `serial` | string | Anchor serial, stable across versions (e.g. `KX-L1-A12`, `KX-L1-A20`, `KX-L1-A22`, `AG-CX-30`, `SH-037`, `SH-040`, `SH-043`, `SH-094`, `SH-107`..`SH-110`, `BR-71`). `KX` = cross-machine reduced-order; `AG` = aggregate/surrogate; `SH` = subsystem-hardening; `BR` = breeder. |
| `machine` | enum | `breeder` (all suite anchors here serve the Hyperion breeder). |
| `domain` | string | Physics domain (`state-estimation`, `precursor-detection`, `precursor-lead-time`, `observability`, `quantum-sensing`, `epistemic-gating`, `temporal-fusion`, `radiation-retention`, `physical-inversion`). |
| `title` | string | The criterion / result, in plain language. |
| `verdict` | enum | `reproduced` (demonstrated on frozen twin-synthetic inputs, or constructed on a demonstrated machinery) or `deferred` (an acceptance-gated target with a named retirement test). |

## data/KFE-091_canonical_anchors.csv
The frozen design-point and estimation anchors.

| Column | Type | Description |
|--------|------|-------------|
| `machine` | enum | `breeder` or `cross`. |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (e.g. `I_p`, `Q`, `P_fus`, `R_0`, `delta`, `B_cp`, `AUC_fused`, `NRMSE`, `R2`, `deltaB`, `t_warn`). `-` if none. |
| `value` | string | Frozen public value (e.g. `9.66`, `3.076`, `85.04`, `16.84`, `0.980`, `0.992`, `0.396`, `0.86`, `47.2`, `0.189`). |
| `unit` | string | Unit as written (`MA`, `-`, `MW`, `m`, `T`, `ms`, `s`, `x`, `pT Hz^-1/2`, `kHz`, `GHz/T`). |
| `gate` | string | Anchor serial the value resolves to. |

## data/KFE-091_diagnostics.csv
The diagnostic suite, one row per channel.

| Column | Type | Description |
|--------|------|-------------|
| `channel` | string | The diagnostic (magnetics, Thomson scattering, interferometry, ECE radiometry, bolometry, neutron camera, fast-ion tracker, in-winding NV-diamond). |
| `constrains` | string | The forward observable / state the channel constrains. |
| `rate_layer` | string | The sampling rate and real-time layer (L1 sensor, L2 feature, L3 estimator). |
| `gate` | string | Anchor serial or staged-analyzer serial. |

## data/KFE-091_auc.csv
The precursor detector and reconstruction performance (anchors KX-L1-A12, KX-L1-A20). Drives Figure 1 and Table 3.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `detector` | string | n/a | The detector (fibre-Bragg strain-rate, magnetization, graph-NN reconstructor, fused). |
| `AUC` | number | - | Area under the ROC (0.921, 0.976, 0.980, 0.992). |
| `TPR_at_1pct_FPR` | number | - | True-positive rate at a 1 percent false-positive rate (0.372, 0.671, fused 0.857; `-` where not reported). |
| `TPR_at_0p1pct_FPR` | number | - | True-positive rate at a 0.1 percent false-positive rate (0.135, 0.386, fused 0.597; `-` where not reported). |
| `kind` | enum | n/a | `single`, `learned`, or `fused`. |
| `gate` | string | n/a | Anchor serial. |

## data/KFE-091_observability.csv
The observability saturation curve (anchor AG-CX-30). Drives Figure 2.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `n_diagnostics` | number | - | Number of diagnostics in the set. |
| `mean_R2` | number | - | Mean coefficient of determination of the reduced internal state; the frozen anchor is 0.86 at six diagnostics. |
| `is_anchor` | enum | n/a | `1` for the frozen anchor row (six diagnostics), `0` for the illustrative saturation points. |
| `gate` | string | n/a | Anchor serial. |

## data/KFE-091_dropout.csv
The graceful-degradation curve under seeded sensor loss (anchor KX-L1-A12).

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `channels_dropped` | number | - | Number of diagnostic channels seeded out. |
| `NRMSE_graph` | number | - | Reconstruction NRMSE of the graph estimator; pinned at the frozen full-suite floor 0.396 and bounded as channels drop. |
| `NRMSE_baseline` | number | - | Reconstruction NRMSE of a channel-local baseline with no graph; climbs steeply. |
| `floor` | number | - | The frozen full-suite NRMSE floor 0.396. |
| `gate` | string | n/a | Anchor serial. |

## data/KFE-091_nvdeg.csv
The radiation-degraded retention curve (anchor SH-037). Drives Figure 3.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `degradation_factor` | number | - | NV-channel degradation factor (1 to 45). |
| `AUC_fused` | number | - | Fused-mesh precursor AUC with the model-fusion backup; holds at or above 0.95 to 39. |
| `AUC_nv_alone` | number | - | Precursor AUC from the NV channel alone; collapses below the floor. |
| `floor` | number | - | The 0.95 acceptance floor (KFE-CF-SH-037). |
| `gate` | string | n/a | Anchor serial. |

## data/KFE-091_leadtime.csv
The precursor lead time and single-channel window-statistic separations (anchor KX-L1-A20).

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `channel` | string | n/a | The channel (fused, raw magnetization, strain-rate, magnetization). |
| `warning_ms` | number | ms | Quench warning time before the event (47.2 fused, 2.6 raw magnetization; `-` where not applicable). |
| `role` | string | n/a | The channel's role in the lead-time comparison. |
| `gate` | string | n/a | Anchor serial. |

## data/KFE-091_nv.csv
The in-winding NV-diamond sensor model (anchor KX-L1-A22).

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `quantity` | string | n/a | The sensor quantity (gyromagnetic ratio, ensemble size, dephasing time, readout figure of merit, sensitivity, bandwidth, quench field step, per-shot SNR). |
| `symbol` | string | n/a | Symbol as written. |
| `value` | string | n/a | Frozen value (28.03, 1e12, 1, 0.03, 0.189, 125, 100, 1e9). |
| `unit` | string | n/a | Unit as written (GHz/T, centres, us, -, pT Hz^-1/2, kHz, mT). |
| `basis` | string | n/a | The basis or condition for the value. |
| `gate` | string | n/a | Anchor serial. |

## inputs/KFE-091_public_anchors.json
The frozen public-canon anchor deck the record verifies against. `require_present` lists values that MUST appear in the
paper. Grouped `design_point`, `equilibrium`, `estimation`, `detection`, `lead_time`, `observability`, `nv_sensor`,
`radiation`, `magnets`, `codes`; each anchor carries `value`, `unit`, and `gate`. The DOI field is the headline v2 DOI.
Generic values (the 129x129 grid, the six-diagnostic set, the 14 MeV field) are too generic for a substring match and
are intentionally omitted from `require_present`.

## figures/KFE-091_figures_index.csv
| Column | Description |
|--------|-------------|
| `figure` | Figure id. |
| `file` | File name(s). |
| `caption` | Caption. |
| `alt` | Alt text. |
| `source_data` | The data file the figure is generated from. |
