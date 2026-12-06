# Data dictionary, KFE-081

Field definitions for every data file in this package. All values are public-canon anchors, extracted verbatim from the
frozen baseline.

## data/KFE-081_gates.csv  .  data/KFE-081_gates.json
The public control gate roster. One row per gate.

| Column | Type | Description |
|--------|------|-------------|
| `serial` | string | Gate serial, stable across versions (e.g. `KX-L1-A13`, `BR-L2-A12`). `KX` = cross-machine control/safety; `BR` = breeder physics; `L1` reduced-order, `L2` higher-fidelity kinetic cross-check. |
| `machine` | enum | `breeder` (the machine whose burn is controlled). |
| `layer` | string | Evidence layer / family (`L1`, `L2`). |
| `domain` | string | Domain (`safety-clamp`, `adversarial`, `surrogate`, `balance`, `latency`, `adaptive`, `scheduling`, `tracking`, `scope`). |
| `title` | string | The gate's question / result, in plain language. |
| `verdict` | enum | `reproduced` (demonstrated on the frozen solves), `specified` (an explicit criterion validated on the reduced-order twin), or `deferred` (the named open scope item). |

## data/KFE-081_canonical_anchors.csv
The frozen design-point anchors, the safe-set definition and the verified clamp quantities.

| Column | Type | Description |
|--------|------|-------------|
| `machine` | enum | `breeder` or `burner` (the cross-reference set-point Q_E). |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (e.g. `Q`, `P_fus`, `I_p`, `beta_N,0`, `beta_N^cap`, `min h`, `u = H98`). `-` if none. |
| `value` | string | Frozen public value (signs, exponents and ranges kept as written, e.g. `3.076`, `85.04`, `1.532`, `4.200`, `3.500`, `-0.700`). |
| `unit` | string | Unit as written (`-`, `MW`, `MA`, `m`, `T`, `s`, `MJ`, `us`, `ms`). |
| `gate` | string | Gate serial the value resolves to. |

## data/KFE-081_clamp_trajectory.csv
The frozen 100-step certified-envelope run (gate KX-L1-A13, config-22021). Drives Figure 1.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `step` | integer | - | Control step, 0 to 100 (explicit Euler, config-22021). |
| `beta_N_unclamped` | number | - | Normalised pressure under the greedy unclamped controller (u 1.25); rises to 4.200, crossing the cap at the midpoint. |
| `beta_N_clamped` | number | - | Normalised pressure under the CBF-clamped controller; held at the 3.5 cap (max 3.500). |
| `h_unclamped` | number | - | Barrier margin h = 3.5 - beta_N unclamped; crosses zero, min -0.700. |
| `h_clamped` | number | - | Barrier margin clamped; stays non-negative, min +0.000. |
| `certificate` | number | - | The analytic forward-invariance lower bound h_0 e^(-alpha t) the clamped margin stays above (alpha = 2.0 per second). |
| `u_applied_clamped` | number | - | The applied control under the clamp; the nominal 1.250 passes while safe, relaxing to the boundary-holding value 1.061 once the barrier binds (never the floor 0.5). |

## data/KFE-081_surrogate_parity.csv
The 100 held-out samples of the ridge degree-three transport predictor (gate BR-L2-A12). Drives Figure 3.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `reduced_order_Q` | number | - | The reduced-order balance gain Q on the held-out sample (the reference). |
| `surrogate_Q` | number | - | The ridge degree-three surrogate prediction; held-out R2 0.9983, RMSE 0.088; the anchor Q 3.0763 is recovered at 3.076. |

## data/KFE-081_latency_budget.csv
The deposited end-to-end latency budget of the composed stack (gate KX-L1-A13). Drives Figure 2.

| Column | Type | Description |
|--------|------|-------------|
| `stage` | string | The stage (sensor acquisition, fast state estimate, CBF projection, actuator write, fast-loop total, predictive-twin shadow, MPC step, model serving, retraining). |
| `tier` | string | The tier (`L1 edge`, `L3`, `L3/L5`, `L0`). |
| `budget` | string | The budget (`<= 5 us`, `<= 10 us`, `<= 20 us`, `<= 50 us`, `1 to 10 ms`, `5 to 50 ms`, `1 to 20 ms`, `offline (hours)`). |
| `note` | string | Context. All values are enforcement and deliberation times, not throughput or cost. |

## data/KFE-081_montecarlo.csv
The adversarial Monte-Carlo verification summary (gate KX-L1-A13).

| Column | Type | Description |
|--------|------|-------------|
| `quantity` | string | The quantity (requests presented/intercepted, escapes, closed-loop steps, interior initial range, minimum margin). |
| `value` | string | The frozen value (`3000`, `0`, `150,000`, `1.45 to 3.30`, `+0.301`). |
| `gate` | string | Gate serial. |
| `note` | string | Context. |

## data/KFE-081_event_taxonomy.csv
The event taxonomy of the composed stack: each class has one owner and one escalation path.

| Column | Type | Description |
|--------|------|-------------|
| `event_class` | string | The event class (routine transition, sub-threshold precursor, envelope breach, hard-limit trip, model drift, operator override). |
| `trigger` | string | What raises it. |
| `routed_to` | string | The single owner and escalation path. |

## data/KFE-081_acceptance.csv
The acceptance criteria as inequalities, and their demonstrated/specified status.

| Column | Type | Description |
|--------|------|-------------|
| `layer` | string | The controller layer. |
| `acceptance_inequality` | string | The pre-registered acceptance criterion, in ASCII. |
| `result` | string | The demonstrated or validated result. |
| `status` | enum | `demonstrated` (reproduced anchor) or `specified` (criterion validated on the reduced-order twin). |

## data/KFE-081_stack.csv
The layered controller stack and the de-risking serials that own each element.

| Column | Type | Description |
|--------|------|-------------|
| `element` | string | The controller element (reference governor, adaptive MPC, MPC burn controller, real-time QP solver, the actuator-management ring, the CBF safety clamp, the transport surrogate). |
| `function` | string | What it does. |
| `serial` | string | The owning serial (`KFE-CF-BR-###`, `KX-L1-A13`, `BR-L2-A12`). |

## inputs/KFE-081_public_anchors.json
The frozen public-canon anchor deck the record verifies against. `require_present` lists values that MUST appear in the
paper. Grouped `design_point_anchor`, `safe_set`, `certified_clamp`, `monte_carlo`, `transport_predictor`,
`latency_budget`, `burner_crossref`, `codes`, `honest_findings`; each anchor carries `value`, `unit`, and `gate`. The
DOI field is the headline v2 DOI. The disturbance bound, the horizon length and the stage weights are too generic for a
substring match and are intentionally omitted from `require_present`.

## figures/KFE-081_figures_index.csv
| Column | Description |
|--------|-------------|
| `figure` | Figure id. |
| `file` | File name(s). |
| `caption` | Caption. |
| `alt` | Alt text. |
| `source_data` | The data file the figure is generated from. |
