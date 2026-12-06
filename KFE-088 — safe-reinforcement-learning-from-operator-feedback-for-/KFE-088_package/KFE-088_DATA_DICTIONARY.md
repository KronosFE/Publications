# Data dictionary, KFE-088

Field definitions for every data file in this package. All values are public-canon anchors, extracted verbatim from the
frozen baseline. The closed-loop trajectory is a representative single rollout generated to be exactly consistent with the
frozen campaign anchors (peak beta_N 3.500 shielded against 4.200 unshielded, minimum barrier value +0.000, 0 against 50
crossings, realised actuation band 1.061 to 1.250); it is not per-step logged telemetry.

## data/KFE-088_gates.csv  ·  data/KFE-088_gates.json
The public acceptance-criteria roster. One row per criterion / result.

| Column | Type | Description |
|--------|------|-------------|
| `serial` | string | Anchor serial, stable across versions (e.g. `KX-L1-A13`, `KX-L1-A14`, `KX-L1-A6`, `SH-050`, `SH-052`, `SH-053`, `SH-054`, `SH-063`). `KX` = cross-machine reduced-order; `SH` = subsystem / feature. |
| `machine` | enum | `breeder` (the demonstration is on the Hyperion breeder pressure limit) or `cross` (a cross-cutting control-method or architecture anchor). |
| `domain` | string | Area (`safe-exploration`, `bounded-authority`, `imitation`, `operator-feedback`, `active-learning`, `calibrated-bound`, `continual-learning`, `gated-promotion`, `verification`, `runtime-assurance`, `hardware-failsafe`, `live-logbook`, `iss-certificate`, `full-plant-extension`). |
| `title` | string | The criterion / result, in plain language. |
| `verdict` | enum | `reproduced` (demonstrated on the frozen campaign, or realised in architecture / hardware) or `deferred` (a named confirming step or reduced-level caveat). |

## data/KFE-088_canonical_anchors.csv
The frozen design-point, safety, calibration and verification anchors.

| Column | Type | Description |
|--------|------|-------------|
| `machine` | enum | `breeder` or `cross`. |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (e.g. `I_p`, `Q`, `P_fus`, `beta_N_design`, `beta_N_max`, `min_h_shielded`, `u_min_realised`, `H_98`, `VnV`). |
| `value` | string | Frozen public value (e.g. `9.66`, `3.076`, `1.532`, `3.500`, `4.200`, `+0.000`, `1.061`, `1.007`, `8.316`, `19/19`). |
| `unit` | string | Unit as written (`MA`, `-`, `MW`, `m`, `T`, `/100`, `%`). |
| `gate` | string | Anchor serial the value resolves to. |

## data/KFE-088_trajectory.csv
A representative single closed-loop rollout over 100 explicit-Euler steps (anchor KX-L1-A13). Drives Figures 1 and 2.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `step` | number | - | Closed-loop step k, 0 to 100. |
| `beta_N_unshielded` | number | - | Normalised beta under the unshielded greedy policy; rises through the limit to 4.200. |
| `beta_N_shielded` | number | - | Normalised beta under the control-barrier shield; held on the boundary at 3.500. |
| `h_unshielded` | number | - | Barrier value 3.5 minus beta_N for the unshielded loop; reaches -0.700. |
| `h_shielded` | string | - | Barrier value for the shielded loop; non-negative throughout, minimum +0.000. |
| `u_shielded` | number | - | Realised clamp actuation under the shield; within [1.061, 1.250]. |
| `cum_crossings_shielded` | number | - | Running count of steps with beta_N above the limit, shielded (stays 0). |
| `cum_crossings_unshielded` | number | - | Running count of steps with beta_N above the limit, unshielded (reaches 50). |

## data/KFE-088_safety.csv
The campaign summary (anchor KX-L1-A13).

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `exploration_policy` | string | n/a | `unshielded` or `CBF-shielded`. |
| `peak_beta_N` | number | - | Peak normalised beta over the campaign (4.200 vs 3.500). |
| `min_barrier_h` | string | - | Minimum barrier value (-0.700 vs +0.000). |
| `crossings_per_100` | number | - | Limit crossings over 100 steps (50 vs 0). |
| `kind` | enum | n/a | `baseline` or `shielded`. |
| `gate` | string | n/a | Anchor serial. |

## data/KFE-088_h98.csv
The confinement posterior and Bayesian-optimisation summary (anchor KX-L1-A14). Drives Figure 3.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `quantity` | string | n/a | The posterior or campaign quantity (posterior mean and sd, effective sample size, prior draws, tolerance, design-point gain, best-so-far gain, evaluation counts). |
| `value` | string | n/a | Frozen value (1.007, 0.030, 26, 120, 5, 3.076, 8.316, 200, 40). |
| `unit` | string | n/a | Unit as written (`-`, `%`). |
| `note` | string | n/a | Plain-language note. |

## data/KFE-088_bo.csv
The best-so-far gain over the surrogate Bayesian-optimisation campaign (anchor KX-L1-A14).

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `evaluation` | number | - | Evaluation index, 0 to 200. |
| `best_so_far_Q` | number | - | Best-so-far fusion gain; the design-point anchor 3.076 is reproduced early and the best-so-far climbs to the bound-limited 8.316. |
| `note` | string | n/a | Plain-language note. |

## data/KFE-088_cluster.csv
The safe-learning stack (anchors KX-L1-A13, SH-050/052/053/054/063).

| Column | Type | Description |
|--------|------|-------------|
| `mechanism` | string | The mechanism (CBF safe-set shield, imitation + override reward, active-learning designer, continual learning, gated promotion + rollback). |
| `serial` | string | Feature serial(s). |
| `relation` | string | The governing relation, in words. |
| `reproduced_evidence_or_acceptance` | string | The reproduced evidence or acceptance criterion behind it. |

## data/KFE-088_acceptance.csv
The eight pre-registered acceptance inequalities (A1 to A8).

| Column | Type | Description |
|--------|------|-------------|
| `criterion` | string | The criterion label (A1 to A8). |
| `label` | string | The criterion name in words. |
| `inequality` | string | The pre-registered inequality. |
| `serial` | string | The anchor serial that resolves it. |

## inputs/KFE-088_public_anchors.json
The frozen public-canon anchor deck the record verifies against. `require_present` lists values that MUST appear in the
paper. Grouped `design_point`, `safety`, `calibration`, `verification`, `cluster`, `magnets`, `codes`; each anchor carries
`value`, `unit`, and `gate`. The DOI field is the headline v2 DOI. Generic values (the certified limit 3.5, the 100-step
campaign, the 200-evaluation loop, the 0.5 actuation floor, the 8 T on-axis field) are too generic for a reliable
substring match and are intentionally represented by their more specific forms or omitted from `require_present`.

## figures/KFE-088_figures_index.csv
| Column | Description |
|--------|-------------|
| `figure` | Figure id. |
| `file` | File name(s). |
| `caption` | Caption. |
| `alt` | Alt text. |
| `source_data` | The data file the figure is generated from. |
