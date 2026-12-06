# Data dictionary, KFE-078

Field definitions for every data file in this package. All values are public-canon anchors, extracted verbatim from the
frozen baseline.

## data/KFE-078_gates.csv  ·  data/KFE-078_gates.json
The public acceptance-criteria roster. One row per criterion / result.

| Column | Type | Description |
|--------|------|-------------|
| `serial` | string | Anchor serial, stable across versions (e.g. `KX-L1-A11`, `KX-L1-A12`, `KX-L1-A20`, `KX-L1-A22`, `KX-L1-A5`, `KX-L1-A14`, `SH-037`, `SH-043`). `KX` = cross-machine reduced-order; `SH` = subsystem-hardening. |
| `machine` | enum | `breeder` (all reconstruction-stack anchors here serve the Hyperion breeder). |
| `domain` | string | Physics domain (`equilibrium-reconstruction`, `physical-consistency`, `state-estimation`, `precursor-detection`, `precursor-lead-time`, `quantum-sensing`, `uncertainty-quantification`, `conformal-coverage`, `epistemic-gating`, `radiation-retention`, `dropout-robustness`). |
| `title` | string | The criterion / result, in plain language. |
| `verdict` | enum | `reproduced` (demonstrated on frozen inputs, or constructed on a demonstrated envelope) or `deferred` (an acceptance-gated target with a named retirement test). |

## data/KFE-078_canonical_anchors.csv
The frozen design-point and reconstruction anchors.

| Column | Type | Description |
|--------|------|-------------|
| `machine` | enum | `breeder` or `cross`. |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (e.g. `I_p`, `Q`, `P_fus`, `R_0`, `kappa`, `delta`, `B_cp`, `RMS_psi`, `AUC_fused`, `deltaB`). `-` if none. |
| `value` | string | Frozen public value (e.g. `9.66`, `3.076`, `85.04`, `16.84`, `0.139`, `0.992`, `47.2`, `0.189`, `39`). |
| `unit` | string | Unit as written (`MA`, `-`, `MW`, `m`, `T`, `%`, `ms`, `s`, `x`, `pT Hz^-1/2`, `kHz`, `GHz/T`). |
| `gate` | string | Anchor serial the value resolves to. |

## data/KFE-078_recon.csv
The reconstruction error metrics (anchor KX-L1-A11). Drives Figure 1.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `metric` | string | n/a | The error quantity (RMS flux error, acceptance target, prior attempt, Grad-Shafranov operator residual, maximum error). |
| `value_percent` | number | % | Error as a percentage of flux range (0.139 achieved, 1.0 target, 1.79 prior, 0.32 residual, 4.39 max). |
| `kind` | enum | n/a | `achieved`, `target`, `prior`, `consistency`, `max` (sets the bar colour). |
| `gate` | string | n/a | Anchor serial. |

## data/KFE-078_roc.csv
The precursor detector performance (anchors KX-L1-A12, KX-L1-A20). Drives Figure 2 and Table 2.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `detector` | string | n/a | The detector (fibre-Bragg strain-rate, magnetization, learned GNN, fused). |
| `AUC` | number | - | Area under the ROC (0.917, 0.977, 0.980, 0.992). |
| `TPR_at_1pct_FPR` | number | - | True-positive rate at a 1 percent false-positive rate (0.350, 0.683, 0.729, 0.852). |
| `TPR_at_0p1pct_FPR` | number | - | True-positive rate at a 0.1 percent false-positive rate (0.126, 0.394, 0.435, 0.640). |
| `kind` | enum | n/a | `single`, `learned`, or `fused`. |
| `gate` | string | n/a | Anchor serial. |

## data/KFE-078_radhard.csv
The radiation-degraded retention curve (anchor SH-037). Drives Figure 3.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `degradation_factor` | number | - | NV-channel degradation factor (1 to 45). |
| `AUC_fused` | number | - | Fused-mesh precursor AUC with the model-fusion backup; holds at or above 0.95 to 39. |
| `AUC_nv_alone` | number | - | Precursor AUC from the NV channel alone; collapses below the floor. |
| `floor` | number | - | The 0.95 acceptance floor (criterion C5). |
| `gate` | string | n/a | Anchor serial. |

## data/KFE-078_leadtime.csv
The precursor lead time and single-channel SNRs (anchor KX-L1-A20).

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `channel` | string | n/a | The channel (fused, terminal-voltage, strain-rate, magnetization). |
| `warning_ms` | number | ms | Quench warning time before the event (47.2 fused, 2.6 terminal-voltage; `-` where not applicable). |
| `snr` | number | - | Window-statistic SNR (3.38 fused, 2.00 strain, 2.78 magnetization; `-` where not applicable). |
| `role` | string | n/a | The channel's role in the lead-time comparison. |
| `gate` | string | n/a | Anchor serial. |

## data/KFE-078_nv.csv
The in-winding NV-diamond sensor model (anchor KX-L1-A22).

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `quantity` | string | n/a | The sensor quantity (gyromagnetic ratio, ensemble size, dephasing time, readout figure of merit, sensitivity, bandwidth, quench field step, per-shot SNR). |
| `symbol` | string | n/a | Symbol as written. |
| `value` | string | n/a | Frozen value (28.03, 1e12, 1, 0.03, 0.189, 125, 100, 1.5e9). |
| `unit` | string | n/a | Unit as written (GHz/T, centres, us, -, pT Hz^-1/2, kHz, mT). |
| `basis` | string | n/a | The basis or condition for the value. |
| `gate` | string | n/a | Anchor serial. |

## data/KFE-078_uq.csv
The 40,000-sample joint uncertainty envelope (anchors KX-L1-A5, KX-L1-A14).

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `parameter` | string | n/a | The envelope quantity (samples, mean gain, 5th/95th percentiles, frozen anchor gain, mean and design-point fusion power, correlations, conformal operating point). |
| `value` | string | n/a | Frozen value (40000, 3.847, 1.34, 8.51, 3.076, 85.5, 85.04, 0.60, 0.11, 90). |
| `unit` | string | n/a | Unit as written (`-`, `MW`, `%`). |
| `note` | string | n/a | Plain-language note. |
| `gate` | string | n/a | Anchor serial. |

## inputs/KFE-078_public_anchors.json
The frozen public-canon anchor deck the record verifies against. `require_present` lists values that MUST appear in the
paper. Grouped `design_point`, `reconstruction`, `mesh`, `detection`, `lead_time`, `nv_sensor`, `radiation`,
`uncertainty`, `magnets`, `codes`; each anchor carries `value`, `unit`, and `gate`. The DOI field is the headline v2 DOI.
Generic values (the 129x129 grid, the 40,000-sample envelope, the 1 percent target, the 8 T on-axis field) are too
generic for a substring match and are intentionally omitted from `require_present`.

## figures/KFE-078_figures_index.csv
| Column | Description |
|--------|-------------|
| `figure` | Figure id. |
| `file` | File name(s). |
| `caption` | Caption. |
| `alt` | Alt text. |
| `source_data` | The data file the figure is generated from. |
