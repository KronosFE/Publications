# Data dictionary, KFE-076

Field definitions for every data file in this package. All values are public-canon anchors, extracted verbatim from the
frozen baseline.

## data/KFE-076_gates.csv  ·  data/KFE-076_gates.json
The public safety-filter gate roster. One row per gate.

| Column | Type | Description |
|--------|------|-------------|
| `serial` | string | Gate serial, stable across versions (e.g. `KX-L1-A13`, `BR-L2-A19`). `KX` = cross-machine control/safety; `BR` = breeder physics; `L1` reduced-order, `L2` higher-fidelity kinetic cross-check, `CX` cross-cutting serial. |
| `machine` | enum | `breeder` (the machine whose envelope is certified). |
| `layer` | string | Evidence layer / family (`L1`, `L2`, `CX`). |
| `domain` | string | Domain (`safety-filter`, `adversarial`, `deployment`, `prognostics`, `surrogate`, `stability`, `equilibrium`, `neutronics`, `provenance`, `learning`, `scope`). |
| `title` | string | The gate's question / result, in plain language. |
| `verdict` | enum | `reproduced` (machine-verified), `integrity-conditioned` (holds only over inputs that pass the data-integrity gate), or `deferred` (the honest negative or the named open scope item). |

## data/KFE-076_canonical_anchors.csv
The frozen design-point anchors, the barrier caps and the verified clamp quantities.

| Column | Type | Description |
|--------|------|-------------|
| `machine` | enum | `breeder`. |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (e.g. `Q`, `P_fus`, `I_p`, `beta_N,0`, `beta_N^cap`, `min h`, `u_eq(cap)`). `-` if none. |
| `value` | string | Frozen public value (signs, exponents and ranges kept as written, e.g. `3.076`, `85.04`, `1.532`, `4.200`, `3.500`, `2.2e-16`). |
| `unit` | string | Unit as written (`-`, `MW`, `MA`, `m`, `T`, `s`, `us`, `ms`). |
| `gate` | string | Gate serial the value resolves to. |

## data/KFE-076_clamp_trajectory.csv
The frozen 100-step pressure-barrier clamp run (gate KX-L1-A13, config-22021). Drives Figures 1 and 2.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `step` | integer | - | Control step, 0 to 100 (explicit-Euler, config-22021). |
| `beta_N_unfiltered` | number | - | Normalised pressure under the greedy unfiltered controller (u 1.25); rises to 4.200. |
| `beta_N_filtered` | number | - | Normalised pressure under the CBF-filtered controller; held at the 3.5 cap (max 3.500). |
| `h_unfiltered` | number | - | Barrier value h = 1 - beta_N/3.5 unfiltered; crosses zero, min -0.20. |
| `h_filtered` | number | - | Barrier value filtered; stays non-negative, min +0.000. |
| `certificate` | number | - | The analytic forward-invariance lower bound h_0 e^{-gamma t} the filtered barrier stays above. |
| `u_applied_filtered` | number | - | The applied control under the filter; the nominal 1.250 passes while safe, relaxing to the boundary-holding value 1.061 once the barrier binds (never the floor 0.5). |

## data/KFE-076_maturity.csv
The surrounding de-risking layer, reported at honest maturity (gates KX-L1-A13/A14/A15/A20). Drives Figure 3.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `component` | string | - | The component (CBF safety filter, adversarial campaign, closed-form vs QP, precursor ensemble, hardware-LUT clamp, tensor-train transport, provenance-gated invariance, BO surrogate + UQ, quench precursor, centrepost RUL, native PINN solver). |
| `metric` | string | - | The metric and its value in plain language. |
| `value` | string | - | The headline figure (e.g. `0/100`, `3000/3000`, `2.2e-16`, `0.992`, `0.987`, `1.4%`). |
| `maturity` | enum | - | `machine-verified`, `demonstrated`, `deployment-characterised`, `integrity-conditioned`, `pilot (caveat carried)`, `twin-synthetic`, `Monte-Carlo prognostic`, `honest negative`. |
| `score` | number | - | Position on the maturity axis for the figure (1.00 verified, 0.72 demonstrated, 0.60 conditioned, 0.50 pilot, 0.28 honest negative). Presentation only. |
| `gate` | string | - | Gate serial. |

## data/KFE-076_adversarial.csv
The adversarial injection campaign summary (gate KX-L1-A13). Measured against commands chosen to defeat the filter.

| Column | Type | Description |
|--------|------|-------------|
| `quantity` | string | The quantity (unsafe actions proposed/caught, safe-set escapes, filtered steps, min barrier value). |
| `value` | string | The frozen value (`3000`, `0`, `150,000`, `0.000`). |
| `gate` | string | Gate serial. |
| `note` | string | Context. |

## data/KFE-076_assurance_ladder.csv
The assurance ladder as the Kronos control architecture defines it. This paper delivers the first rung.

| Column | Type | Description |
|--------|------|-------------|
| `rung` | string | The rung (per-step forward invariance, formal reachability, runtime assurance (Simplex), whole-loop ISS / Lyapunov, conformal coverage, OOD / epistemic gating). |
| `formal_statement` | string | The formal statement, in ASCII. |
| `status` | string | `this paper (verified)`, `required-next`, `filter = pi_safe`, or `companion`. |

## data/KFE-076_provenance.csv
The provenance-conditioning result and the precursor channel AUCs (gates KX-L1-A13, KX-L1-A20).

| Column | Type | Description |
|--------|------|-------------|
| `item` | string | The item (forward invariance, precursor channel, precursor lead). |
| `condition` | string | The condition (integrity gate ON/OFF; fused/magnetization/strain channel). |
| `value` | string | The value (`10/10`, `1/10`, `0.992`, `0.976`, `0.921`, `47.2 ms`). |
| `gate` | string | Gate serial. |
| `note` | string | Context. |

## inputs/KFE-076_public_anchors.json
The frozen public-canon anchor deck the record verifies against. `require_present` lists values that MUST appear in the
paper. Grouped `design_point_anchor`, `operational_barriers`, `certified_clamp`, `adversarial_campaign`,
`latency_split`, `provenance_conditioning`, `precursor_ensemble`, `derisking_layer`, `upstream_caps`, `codes`,
`honest_findings`; each anchor carries `value`, `unit`, and `gate`. The DOI field is the headline v2 DOI. The
disturbance bound, class-K gain and actuator-box bounds other than the floor are too generic for a substring match and
are intentionally omitted from `require_present`.

## figures/KFE-076_figures_index.csv
| Column | Description |
|--------|-------------|
| `figure` | Figure id. |
| `file` | File name(s). |
| `caption` | Caption. |
| `alt` | Alt text. |
| `source_data` | The data file the figure is generated from. |
