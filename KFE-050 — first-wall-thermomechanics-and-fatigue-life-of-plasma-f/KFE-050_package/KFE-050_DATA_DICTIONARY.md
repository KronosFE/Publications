# Data dictionary, KFE-050

Field definitions for every data file in this package. All values are public-canon anchors, extracted verbatim from the frozen
baseline.

## data/KFE-050_gates.csv  ·  data/KFE-050_gates.json
The public thermomechanics-and-fatigue gate roster. One row per gate.

| Column | Type | Description |
|--------|------|-------------|
| `serial` | string | Gate serial, stable across versions. `BR-SX-15` = conjugate-heat-transfer thermal margin; `QS-12` = thermoelastic stress and strain-life fatigue; `BR-L2-A26` = transmutation helium and bubble swelling; `AG-CX-27` = sputtering and net erosion; `BR-L1-A13` = design point and bulk displacement damage; `BR-L1-A13b` = centrepost life-versus-shield trade; `BR-L2-A24` = molecular-dynamics cascades and the arc-dpa efficiency; `BV-04` = activation and waste-class routing; `BR-SX-02` = flux-normalisation audit; `BR-L2-A26-HF` and `BR-SX-15-3D` = the two named confirming calculations (deferred). |
| `machine` | enum | `breeder` (Hyperion). |
| `layer` | string | Evidence layer: `L1` design-point, `L2` high-fidelity transport-driven damage analysis, `SX` structural/thermal analysis, `CX` edge/erosion analysis. |
| `domain` | string | Result domain (`thermomechanics`, `fatigue`, `transmutation-helium-swelling`, `sputtering-erosion`, `displacement-damage`, `centrepost-shield-trade`, `activation-waste`, `flux-normalisation-audit`). |
| `title` | string | The gate's result, in plain language. |
| `verdict` | enum | `reproduced` (re-run from frozen inputs and matched) or `deferred` (a strengthening or scheduled item named openly, not yet a completed production number). |

## data/KFE-050_margins.csv
The six candidate lifetime modes and the fraction of each mode's allowable limit reached at the frozen design point. Drives
Figure 1.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `mode` | string | n/a | The lifetime mode (`bulk displacement damage`, `RAFM structural temperature`, `W sputter erosion`, `He-bubble swelling (W PFC)`, `He-bubble swelling (Fe-9Cr)`, `cyclic fatigue (Miner sum)`). |
| `frozen_value` | string | n/a | The headline frozen value for that mode. |
| `limit` | string | n/a | The allowable limit or criterion for that mode. |
| `utilisation` | number | - | The fraction of that mode's allowable limit reached (1.0 = reaches the limit and binds). |
| `role` | enum | n/a | `life-limiter`, `thermomechanical`, or `subdominant`. |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context. |

## data/KFE-050_channel_map.csv
The coolant down-select: peak RAFM structural temperature versus first-wall coolant channel depth for the two coolant options.
Illustrative reconstructions pinned to the frozen anchors (self-cooled lithium 516 C at 6 mm, 34 C margin; HCPB 712 C). Drives
Figure 2.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `channel_depth_mm` | number | mm | First-wall coolant channel depth. |
| `li_peak_C` | number | C | Peak RAFM structural temperature for the self-cooled lithium first wall. |
| `hcpb_peak_C` | number | C | Peak RAFM structural temperature for the helium-cooled HCPB configuration (rejected: above the 550 C limit at every depth). |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context, including the 6 mm design point. |

## data/KFE-050_fatigue.csv
The RAFM fatigue strain-life (Coffin-Manson-Basquin) curve and the two design load classes. Drives Figure 3.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `reversals_2Nf` | number | reversals | Reversals to failure 2N_f (log axis). |
| `strain_amp` | number | - | Total strain amplitude for that life on the strain-life curve. |
| `kind` | enum | n/a | `curve` (a point on the strain-life curve) or `marker` (a design load class). |
| `label` | string | n/a | For a marker, its description (the demountable joint at 1.09e6 cycles, 5434x the 200-mate duty; the pulsed thermal cycle with cumulative Miner damage 3e-6). |
| `gate` | string | n/a | Gate serial. |

## data/KFE-050_canonical_anchors.csv
| Column | Type | Description |
|--------|------|-------------|
| `machine` | enum | `breeder`. |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (e.g. `Gamma_w`, `T_R_max`, `D_miner`, `N_f`, `R_dpa`). `-` if none. |
| `value` | string | Frozen public value (scientific notation and signs kept as written, e.g. `516`, `34`, `3e-6`, `1.09e6`, `18.85`, `-0.30`). |
| `unit` | string | Unit as written (`MW`, `MA`, `T`, `m`, `degC`, `mm`, `%/fpy`, `dpa/fpy`, `cyc`, `MW/m2`). `-` if dimensionless. |
| `gate` | string | Gate serial the value resolves to. |

## inputs/KFE-050_public_anchors.json
The frozen public-canon anchor deck the record verifies against. `require_present` lists values that MUST appear in the paper.
Grouped `design_point`, `neutron_field`, `thermomechanics`, `fatigue`, `swelling`, `displacement_damage`, `erosion`,
`centrepost_trade`, `materials`, `lifetime`; each anchor carries `value`, `unit`, and `gate`. The DOI field is the headline v2
DOI. The triangularity value is written with a Unicode minus in the paper and is intentionally omitted from `require_present` to
avoid a false ASCII substring miss.

## figures/KFE-050_figures_index.csv
| Column | Description |
|--------|-------------|
| `figure` | Figure id. |
| `file` | File name(s). |
| `caption` | Caption. |
| `alt` | Alt text. |
| `source_data` | The data file the figure is generated from. |
