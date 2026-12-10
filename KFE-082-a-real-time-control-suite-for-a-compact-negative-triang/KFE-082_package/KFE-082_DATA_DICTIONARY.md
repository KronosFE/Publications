# Data dictionary, KFE-082

Field definitions for every data file in this package. All values are public-canon anchors, extracted verbatim from the
frozen baseline.

## data/KFE-082_gates.csv  ·  data/KFE-082_gates.json
The public acceptance-criteria roster. One row per criterion / result.

| Column | Type | Description |
|--------|------|-------------|
| `serial` | string | Anchor serial, stable across versions (e.g. `KX-L1-A13`, `BR-L1-A12`, `BR-L1-A11`, `BR-L2-A19`, `BR-L1-A7`, `KX-L1-A11`, and the controller feature serials `BR-002`, `BR-003`, `BR-042`). `KX` = cross-machine reduced-order; `BR` = breeder. |
| `machine` | enum | `breeder` (all control-suite anchors here serve the Hyperion breeder). |
| `domain` | string | Control / physics domain (`pressure-limit-forward-invariance`, `injected-fault-capture`, `free-boundary-shape`, `confinement`, `q-profile-stability`, `solenoid-free-flat-top`, `equilibrium-surrogate`, `profile-tracking`, `shape-vertical-stability-tracking`, `rate-limit-compliance`). |
| `title` | string | The criterion / result, in plain language. |
| `verdict` | enum | `reproduced` (demonstrated in closed loop on the certified clamp, or a frozen solver anchor) or `deferred` (an acceptance-gated target built to the demonstrated pattern). |

## data/KFE-082_canonical_anchors.csv
The frozen design-point and control anchors.

| Column | Type | Description |
|--------|------|-------------|
| `machine` | enum | `breeder` or `cross`. |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (e.g. `I_p`, `Q`, `P_fus`, `R_0`, `kappa`, `delta`, `B_cp`, `beta_N`, `tau_E`, `q95`, `li3`). |
| `value` | string | Frozen public value (e.g. `9.66`, `3.076`, `85.04`, `16.84`, `2.13`, `3.500`, `4.200`, `0.410`, `9.656`). |
| `unit` | string | Unit as written (`MA`, `-`, `MW`, `m`, `T`, `s`, `x`). |
| `gate` | string | Anchor serial the value resolves to. |

## data/KFE-082_cbf.csv
The certified control-barrier clamp outcome (anchor KX-L1-A13). Drives Figure 1.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `policy` | string | n/a | The policy or reference (`unclamped`, `CBF-clamped`, `safe-set limit`, `operating point`). |
| `peak_betaN` | number | - | Peak normalized pressure (4.200 unclamped, 3.500 clamped, 3.5 limit, 2.13 operating). |
| `violations_per_100` | number | - | Limit violations in 100 episodes (50 unclamped, 0 clamped). |
| `barrier` | string | n/a | Barrier state (excursion, forward-invariant, boundary, interior). |
| `command_lo` / `command_hi` | number | - | Bounded multiplicative actuator command range (1.06 to 1.25), clamped row only. |
| `kind` | enum | n/a | `unclamped`, `clamped`, `limit`, `operating` (sets the bar colour). |
| `gate` | string | n/a | Anchor serial. |

## data/KFE-082_margins.csv
The reproduced stability margins (anchors BR-L1-A12, BR-L2-A19). Drives Figure 2.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `quantity` | string | n/a | The margin quantity (operating normalized beta, no-wall Troyon coefficient, ideal / safe-set boundary, external-kink margin lower and upper, margin to boundary). |
| `value` | number | - | Frozen value (2.13 operating, 2.8 no-wall, 3.5 ideal/safe-set, 1.15 and 1.31 kink, 1.64 margin). |
| `kind` | enum | n/a | `operating`, `nowall`, `ideal`, `kink_lo`, `kink_hi`, `margin`. |
| `gate` | string | n/a | Anchor serial. |

## data/KFE-082_vsgrowth.csv
The vertical-stability growth rate against elongation (controller BR-003; derived rigid-mode scaling). Drives Figure 3.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `elongation` | number | - | Elongation kappa (1.00 to 2.75). |
| `growth_norm` | number | - | Normalized rigid-mode growth rate; rises steeply with elongation. |
| `marker` | string | n/a | `design` (kappa 2.0) or `free-boundary` (kappa 2.47); blank otherwise. |
| `gate` | string | n/a | Controller serial. |

## data/KFE-082_transport.csv
The flux-driven confinement metrics (anchor BR-L1-A11).

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `metric` | string | n/a | The confinement quantity (confinement time, reference confinement time, effective H98, residual floor). |
| `value` | number | varies | Frozen value (0.410, 0.358, 0.94, 0.61). |
| `unit` | string | n/a | Unit as written (`s`, `-`). |
| `gate` | string | n/a | Anchor serial. |
| `note` | string | n/a | Plain-language note. |

## data/KFE-082_ramp.csv
The representative solenoid-free current ramp (controller BR-004; anchor BR-L1-A7).

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `norm_time` | number | - | Normalized ramp time (0 to 1). |
| `Ip_MA` | number | MA | Plasma current along the representative rate-limited ramp; the 9.656 flat-top is the frozen anchor. |
| `phase` | string | n/a | Ramp phase (breakdown, rate-limited rise, approach, flat-top). |
| `gate` | string | n/a | Anchor serial. |

## data/KFE-082_latency.csv
The design latency allocation by loop (Table from the record).

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `loop` | string | n/a | The loop tier (`fast (protective)`, `fast`, `medium`, `slow`). |
| `element` | string | n/a | The control element served by that loop. |
| `tier` | string | n/a | Short tier name. |
| `allocation` | string | n/a | Latency allocation (`sub-millisecond`, `milliseconds`, `seconds`); allocations, not measurements. |
| `gate` | string | n/a | Anchor serial. |

## data/KFE-082_controllers.csv
The seventeen-controller suite roster (controller feature serials; Physics De-Risking Register anchors).

| Column | Type | Description |
|--------|------|-------------|
| `serial` | string | Controller feature serial (`BR-002` through `BR-051`). |
| `controller` | string | Controller name. |
| `regulates` | string | The physical quantity it regulates. |
| `anchor` | string | The Physics De-Risking Register serial or architecture it is anchored to. |
| `acceptance` | string | The acceptance criterion in plain language. |
| `status` | enum | `demonstrated` (carries the certified clamp's forward-invariance guarantee), `reproduced` (a frozen solver anchor), or `target` (a pre-registered bar not yet measured in closed loop). |

## inputs/KFE-082_public_anchors.json
The frozen public-canon anchor deck the record verifies against. `require_present` lists values that MUST appear in the
paper. Grouped `design_point`, `free_boundary`, `safety_clamp`, `stability`, `transport`, `ramp`, `surrogate`, `suite`,
`magnets`, `codes`; each anchor carries `value`, `unit`, and `gate`. The DOI field is the headline v2 DOI. Generic values
(the 129x129 grid, the 100-episode campaign, the safe-set limit 3.5 and the 8 T on-axis field) are too generic for a
substring match and are lightly represented or omitted from `require_present`.

## figures/KFE-082_figures_index.csv
| Column | Description |
|--------|-------------|
| `figure` | Figure id. |
| `file` | File name(s). |
| `caption` | Caption. |
| `alt` | Alt text. |
| `source_data` | The data file the figure is generated from. |
