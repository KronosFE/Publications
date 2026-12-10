# Data dictionary, KFE-077

Field definitions for every data file in this package. All values are public-canon anchors, extracted verbatim from the
frozen baseline.

## data/KFE-077_gates.csv  ·  data/KFE-077_gates.json
The public control-governance anchor roster. One row per anchor.

| Column | Type | Description |
|--------|------|-------------|
| `serial` | string | Anchor serial, stable across versions (e.g. `KX-L1-A13`, `KX-L1-A14`, `KX-L1-A11`, `KX-L1-A7`, `KX-L1-A6`, `KX-L1-A12`, `BR-SX-10`, `BR-SX-14`, `FREEZE-CONF`). `KX` = cross-machine; `BR-SX` = breeder spherical tokamak; `L1` reduced-order. |
| `machine` | enum | `cross` (a cross-machine governance or verification result) or `breeder`. |
| `domain` | string | Domain (`safety-control`, `uncertainty`, `equilibrium`, `anchor-confidence`, `transport`, `verification`, `governance`, `quench-detection`, `diagnostics`). |
| `title` | string | The anchor's question / result, in plain language. |
| `verdict` | enum | `reproduced` (re-run from frozen inputs and matched) or `deferred` (the one open gate, or the structural architecture caveat, named openly). |

## data/KFE-077_canonical_anchors.csv
The frozen design-point and governance-evidence anchors.

| Column | Type | Description |
|--------|------|-------------|
| `machine` | enum | `cross` or `breeder`. |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (e.g. `Q`, `P_fus`, `I_p`, `beta_N_max`, `H_98`, `min_h`, `B_cp`). `-` if none. |
| `value` | string | Frozen public value (ratios and ranges kept as written, e.g. `3.076`, `85.04`, `9.66`, `3,000 / 3,000`, `0 / 150,000`, `1.007 +/- 0.030`, `1.06 to 1.25`). |
| `unit` | string | Unit as written (`-`, `MW`, `MA`, `m`, `T`, `%`, `x`, `s`). |
| `gate` | string | Anchor serial the value resolves to. |

## data/KFE-077_pcmm_matrix.csv
The PCMM credibility profile: one row per subsystem, one column per axis. Drives Figure 3.

| Column | Type | Description |
|--------|------|-------------|
| `subsystem` | string | The subsystem scored (equilibrium/shape surrogate, safety clamp, turbulent transport, neutronics/TBR, magnet quench detector, in-winding NV magnetometer). |
| `serial` | string | The register serial the subsystem's maturity is drawn from. |
| `a1_representation` ... `a6_uncertainty` | integer | The six PCMM axes, each a fidelity tier in {0,1,2,3} = representative, characterized, converged, machine-validated. The in-winding NV magnetometer scores `a5_model_validation` = 0, the one open gate. |

## data/KFE-077_authority_envelope.csv
The maturity-parametrised admissible set. Drives Figure 1.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `mu` | number | - | Effective maturity mu = m_s T(x) in [0, 1]. |
| `a_bar` | number | - | Magnitude authority (normalised); monotone non-decreasing in mu. |
| `r_bar` | number | - | Rate authority (normalised); monotone non-decreasing in mu. |
| `tier` | enum | n/a | The ladder tier that band of maturity maps to (`3D / offline`, `shadow`, `twin-supervised`, `autonomy`). Irreversible actions unlock at mu* = 0.75. |

## data/KFE-077_membership.csv
The runtime validated-envelope membership. Drives Figure 2.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `r_over_q` | number | - | Calibrated nonconformity distance r(x) relative to the conformal quantile q (q is at 1.0). |
| `M` | number | - | Runtime membership M(x) = 0.5(1 - tanh[(r - q)/w]) in [0, 1]; M = 0.5 exactly at the quantile. |
| `point` | enum | n/a | `quantile` at r/q = 1.0, else `-`. |

## data/KFE-077_gated_law.csv
The gated control law through a simulated out-of-distribution excursion.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `t` | integer | control ticks | Time index through the excursion. |
| `M` | number | - | Runtime membership at that tick. |
| `mu` | number | - | Effective maturity mu = m_s M (static maturity m_s = 0.90, divergence monitor g = 1). |
| `u_nom` | number | - | Aggressive nominal command (normalised). |
| `u_safe` | number | - | Deterministic safe-floor command (normalised). |
| `u_app` | number | - | Applied command, the projection of the maturity-weighted blend onto the admissible band [1.06, 1.25]. |

## data/KFE-077_evidence.csv
The four register-evidence pillars the gate rests on, plus the one open gate.

| Column | Type | Description |
|--------|------|-------------|
| `pillar` | string | The evidence node (forward invariance, calibrated coverage, equilibrium surrogate, anchor-confidence ensemble, open gate). |
| `value` | string | The frozen result. |
| `target` | string | The acceptance criterion the result is measured against. |
| `gate` | string | Anchor serial. |
| `verdict` | enum | `reproduced` or `deferred`. |

## data/KFE-077_ladder.csv
The four-tier capability-activation ladder (gate KX-L1-A7, requirement NFR-012).

| Column | Type | Description |
|--------|------|-------------|
| `tier` | enum | `autonomy`, `twin-supervised`, `shadow`, `3D / offline`. |
| `effective_maturity` | string | The effective-maturity band that unlocks the tier. |
| `permitted_authority` | string | What the gate permits at that tier. |
| `residual_control` | string | What carries control when the gate defers authority. |

## inputs/KFE-077_public_anchors.json
The frozen public-canon anchor deck the record verifies against. `require_present` lists values that MUST appear in the
paper. Grouped `design_point`, `safe_set`, `calibration`, `surrogate`, `anchor_confidence`, `open_gate`, `governance`,
`codes`; each anchor carries `value`, `unit`, and `gate`. The DOI field is the headline v2 DOI. Structural descriptors
(the normalised command band, the six PCMM axes, the four-tier ladder) are described in the text rather than listed as
substring anchors.

## figures/KFE-077_figures_index.csv
| Column | Description |
|--------|-------------|
| `figure` | Figure id. |
| `file` | File name(s). |
| `caption` | Caption. |
| `alt` | Alt text. |
| `source_data` | The data file the figure is generated from. |
