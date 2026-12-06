# Data dictionary, KFE-083

Field definitions for every data file in this package. All values are public-canon anchors, extracted verbatim from the
frozen baseline. The suite regulates to reproduced anchors; the deferred rows and the pre-registered controller bars are
named openly.

## data/KFE-083_gates.csv  ·  data/KFE-083_gates.json
The public burner control-and-physics gate roster. One row (object) per gate.

| Column | Type | Description |
|--------|------|-------------|
| `serial` | string | Gate serial, stable across versions (e.g. `BU-L1-A10`, `BU-L2-A5`, `KX-L1-A5-BU`). `BU` burner, `SC-BU` single-cell burner, `MV` MetroVolt power-interface, `KX`/`AG-CX` cross-cutting; `L1` reduced-order, `L2` high-fidelity (kinetic). |
| `machine` | enum | `burner` or `cross` (a cross-cutting computation/control method). |
| `layer` | string | Evidence layer / family (`L1` reduced-order, `L2` high-fidelity). |
| `domain` | string | Physics or method domain (`power-balance`, `microstability`, `rf-kinetics`, `transport`, `density`, `geometry`, `power-electronics`, `uq`, `control`). |
| `title` | string | The gate's question / result, in plain language. |
| `verdict` | enum | `reproduced` (re-run from frozen inputs and matched) or `deferred` (an open refinement or a pre-registered target, named openly). |

## data/KFE-083_canonical_anchors.csv
The frozen burner design-point, microstability, alpha-channeling, gain, and robustness anchors.

| Column | Type | Description |
|--------|------|-------------|
| `machine` | enum | `burner` or `cross`. |
| `quantity` | string | Human-readable name of the anchor. |
| `symbol` | string | Symbol used in the paper (e.g. `Q_E`, `eta_DEC`, `R_m`, `gamma_AIC`). |
| `value` | string/number | The frozen value (ranges written as text, e.g. `40 to 110`). |
| `unit` | string | Physical unit (`-` for dimensionless). |
| `gate` | string | Gate serial. |

## data/KFE-083_suite.csv
The sixteen closed-loop controllers of the suite (Table of controllers).

| Column | Type | Description |
|--------|------|-------------|
| `serial` | string | Controller serial (Kronos control-feature entry, e.g. `BU-001`). |
| `controller` | string | Controller name. |
| `regulates` | string | The quantity the controller regulates. |
| `anchor` | string | The reproduced De-Risking Register anchor the setpoint is bound to. |
| `group` | enum | Subsystem group: `plug`, `central cell`, `converter`, `end and converter`, or `plant`. |

## data/KFE-083_microstability.csv
The plug microstability window (gates BU-L2-A5, BU-L2-A7). Drives Figure 1.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `fw_pct` | number | % | Warm-fill fraction f_w = n_warm / n_plug. |
| `dclc_gamma_norm` | number | - | DCLC loss-cone mode normalized growth rate; crosses zero at the marginal fraction f_w* = 5.9%. |
| `aic_gamma_norm` | number | - | Anisotropy-driven AIC branch normalized growth rate gamma/omega_ci; flat at about 0.037 across the fill range. |
| `point` | enum | n/a | `marginal` (f_w* = 5.9%), `target` (6.25% = 1/16), or empty. |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context. |

## data/KFE-083_dec_dispatch.csv
The direct-converter dispatch sensitivity (gate BU-L1-A10). Drives Figure 2.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `eta_dec` | number | - | Direct-converter efficiency. |
| `Q_E` | number | - | First-order electric gain at fixed recirculation, Q_E = 1.318 * (eta_dec / 0.70). |
| `point` | enum | n/a | `operating` (eta_DEC = 0.70 design basis, Q_E = 1.318), `break-even` (Q_E = 1 at eta_DEC = 0.53), `floor` (eta_DEC = 0.49), or empty. |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context. |

## data/KFE-083_alpha_channeling.csv
The RF ion-cyclotron alpha-channeling recovery (gate BU-L2-A8).

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `antenna_mw` | number | MW | Delivered antenna power. |
| `recovered_mw` | number | MW | Fusion-product power returned to the ions; saturates at about 195 MW. |
| `window` | enum | n/a | `yes` inside the plug-localised 40 to 110 MW window, `no` otherwise. |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context. |

## data/KFE-083_uq_qe.csv
The global Monte-Carlo electric-gain distribution (gate KX-L1-A5-BU), a representative normal drawn from the frozen
summary (mean 1.317, standard deviation 0.14). Drives Figure 3a.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `q_e` | number | - | Electric-gain grid value. |
| `density` | number | - | Relative probability density (peak normalised to 1 at the mean). |
| `marker` | enum | n/a | `mean` (1.317), `breakeven` (Q_E = 1), or empty. |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context. |

## data/KFE-083_uq_drivers.csv
The design-plane driver rank correlations (gate KX-L1-A5-BU). Drives Figure 3b.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `driver` | string | n/a | Design-plane variable. |
| `rank_corr` | number | - | Rank correlation of the driver with the electric gain; the central-cell beta is dominant at 0.93. |
| `dominant` | enum | n/a | `yes` for the dominant driver, `no` otherwise. |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context. |

## data/KFE-083_latency.csv
The design latency allocation by control loop (allocations, not measurements).

| Column | Type | Description |
|--------|------|-------------|
| `loop` | string | The control loop. |
| `function` | string | Fast (protective), medium, or slow. |
| `latency_class` | string | Latency allocation (microseconds, sub-millisecond, milliseconds, millisecond-class, seconds). |
| `gate` | string | Gate serial. |
| `note` | string | Context. |

## inputs/KFE-083_public_anchors.json
The frozen public-canon anchor deck used by `scripts/KFE-083_verify_canon.py`. Carries `require_present` (the public
values that must appear in the paper HTML) and the design-point, microstability, alpha-channeling, gain, robustness and
control anchors, each with its gate serial. No internal values, no compute-environment hardware detail, no IP, no
financials.
