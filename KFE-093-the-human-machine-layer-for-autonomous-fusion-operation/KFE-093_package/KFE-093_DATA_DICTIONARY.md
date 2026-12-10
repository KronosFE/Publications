# Data dictionary, KFE-093

Field definitions for every data file in this package. All values are public-canon anchors, extracted verbatim from the
frozen baseline.

## data/KFE-093_clamp.csv
The demonstrated certified clamp (anchor KX-L1-A13). Drives Figure 1 and Table 1.

| Column | Type | Description |
|--------|------|-------------|
| `condition` | string | `unclamped (greedy)`, `clamped (CBF-QP)`, or `certified bound`. |
| `peak_betaN` | number | Peak normalised beta over the sequence (4.200 greedy, 3.500 clamped, 3.5 bound). |
| `violations_per_100` | number | Forward-invariance violations over 100 trajectories (50 greedy, 0 clamped; blank for the bound row). |
| `barrier_h_min` | number | Minimum barrier value under the clamp (+0.000; blank where not applicable). |
| `control_u` | string | Applied control multiplier (`1.250 fixed` greedy, `1.061 to 1.250` clamped). |
| `kind` | enum | `greedy`, `clamped`, or `bound` (sets the bar colour). |
| `gate` | string | Anchor serial. |

## data/KFE-093_ladder.csv
The normalised-beta headroom the clamp defends (anchor KX-L1-A13). Drives Figure 2.

| Column | Type | Description |
|--------|------|-------------|
| `level` | string | The level name (design point, clamp bound, ideal no-wall limit, resistive-wall-mode limit). |
| `betaN` | number | Normalised beta at that level (1.532, 3.5, 4.2, 5.5). |
| `kind` | enum | `design`, `clamp`, `nowall`, or `rwm` (sets the line colour and style). |
| `gate` | string | Anchor serial. |

## data/KFE-093_cbfqp.csv
The minimally-invasive CBF-QP safety filter (anchor KX-L1-A13). Drives Figure 3.

| Column | Type | Description |
|--------|------|-------------|
| `barrier_h` | number | Barrier value h = beta_max - beta_N (0 at the safety boundary). |
| `u_applied` | number | Applied control multiplier after the CBF projection (1.061 at the boundary, 1.250 when the request passes). |
| `regime` | string | Plain-language description of the filter regime at that barrier value. |
| `gate` | string | Anchor serial. The curve is the closed form; the band endpoints 1.061 and 1.250 are the frozen anchors. |

## data/KFE-093_copilots.csv
The read/write contracts of the three safety-critical copilots, the orchestrator and the logbook (register serials).

| Column | Type | Description |
|--------|------|-------------|
| `copilot` | string | `plasma`, `engineering`, `operations`, `orchestrator`, or `logbook`. |
| `serial` | string | Register serial (SH-082, SH-083, SH-197/198/199, SH-086, SH-063). |
| `consumes_reads` | string | The slice of twin state the component reads. |
| `produces_writes_cited` | string | The defined, cited output the component writes. |
| `authority` | string | The component's authority (advise only, routed through the clamp; the logbook records only). |

## data/KFE-093_modes.csv
The runtime authority modes (anchor KX-L1-A13).

| Column | Type | Description |
|--------|------|-------------|
| `runtime_authority_mode` | string | manual, advisory, supervised-autonomy, autonomy (human-on-the-loop). |
| `who_commands_who_is_asked` | string | Who commands and who is asked in that mode. |
| `no_bypass_holds` | enum | `yes` for every mode: the policy-agnostic no-bypass guarantee holds in all of them. |
| `gate` | string | Anchor serial. |

## data/KFE-093_gates.csv  ·  data/KFE-093_gates.json
The public acceptance-criteria roster. One row per component / contract.

| Column | Type | Description |
|--------|------|-------------|
| `serial` | string | Anchor / register serial (e.g. `KX-L1-A13`, `SH-063`, `SH-082`, `SH-083`, `SH-086`, `SH-197/198/199`). `KX` = cross-machine reduced-order; `SH` = subsystem-hardening. |
| `machine` | enum | `breeder` (anchored on the Hyperion breeder) or `cross` (a cross-cutting architectural contract). |
| `domain` | string | Contract domain (`certified-clamp`, `no-bypass-invariant`, `bounded-authority`, `beta-headroom`, `tamper-evident-logbook`, `grounded-abstention`, `assurance-case`, `plasma-copilot`, `engineering-copilot`, `operations-copilot`, `orchestrator`). |
| `title` | string | The contract / result, in plain language. |
| `verdict` | enum | `reproduced` (demonstrated on the frozen solve, or a construction with a theorem or explicit recurrence behind it) or `deferred` (a specified acceptance test with a named retirement metric). |

## data/KFE-093_canonical_anchors.csv
The frozen design-point and clamp anchors.

| Column | Type | Description |
|--------|------|-------------|
| `machine` | enum | `breeder` or `cross`. |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (e.g. `Q`, `P_fus`, `I_p`, `betaN_design`, `betaN_max`, `h_min`, `u_lo`, `u_hi`). |
| `value` | string | Frozen public value (e.g. `3.076`, `85.04`, `1.532`, `3.500`, `4.200`, `1.061`, `1.250`). |
| `unit` | string | Unit as written (`-`, `MW`, `MA`, `m`, `T`, `MJ`, `s`, `/100`). |
| `gate` | string | Anchor serial the value resolves to. |

## inputs/KFE-093_public_anchors.json
The frozen public-canon anchor deck the record verifies against. `require_present` lists values that MUST appear in the
paper. Grouped `design_point`, `clamp`, `headroom_ladder`, `layer`, `codes`; each anchor carries `value`, `unit`, and
`gate`. The DOI field is the headline v2 DOI. Generic values (the 100-trajectory ensemble, the beta_N <= 3.5 bound, the
8 T on-axis field) are too generic for a substring match and are lightly represented in `require_present`.

## figures/KFE-093_figures_index.csv
| Column | Description |
|--------|-------------|
| `figure` | Figure id. |
| `file` | File name(s). |
| `caption` | Caption. |
| `alt` | Alt text. |
| `source_data` | The data file the figure is generated from. |
