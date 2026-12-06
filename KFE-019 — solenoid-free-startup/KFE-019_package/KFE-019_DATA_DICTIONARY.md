# Data dictionary, KFE-019

Field definitions for every data file in this package. All values are public-canon anchors, extracted verbatim
from the frozen baseline.

## data/KFE-019_gates.csv  ·  data/KFE-019_gates.json
The public startup/ramp gate roster. One row per gate.

| Column | Type | Description |
|--------|------|-------------|
| `serial` | string | Gate serial, stable across versions (e.g. `BR-CX-07`). `BR` = breeder; `BOM` = bill-of-machine actuator; `CX` = limit/extension or cross-cutting case; `SX` = disruption/runaway; `-A##` = analysis index. |
| `machine` | enum | `breeder`. |
| `layer` | string | Evidence layer: `L1` reduced-order · `L2` high-fidelity. |
| `domain` | string | Physics domain (`anchor`, `startup`, `current-drive`, `pre-ionization`, `neoclassical`, `runaway`, `precursor`, `control`). |
| `title` | string | The gate's question / result, in plain language. |
| `verdict` | enum | `reproduced` (re-run from frozen inputs and matched) or `deferred` (a strengthening item named openly, not yet a completed production number). |

## data/KFE-019_flux_budget.csv
The solenoid-free volt-second partition at the flat-top (gate BR-CX-07). Drives Figure 1.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `gate` | string | n/a | Gate serial. |
| `component` | string | n/a | Flux component (external inductive, internal inductive, resistive, inductive total, Ejima cross-check). |
| `symbol` | string | n/a | Symbol as written (`Psi_ext`, `Psi_int`, `Psi_res`, `Psi_ind`, `Psi_ejima`). |
| `value` | number | Wb | Flux value. |
| `unit` | string | n/a | `Wb`. |
| `kind` | enum | n/a | `inductive`, `resistive`, `total`, or `crosscheck`. |
| `note` | string | n/a | Basis / condition. |

## data/KFE-019_current_balance.csv
The non-inductive current closure at flat-top (gates BOM-07, BR-L2-A6, BR-L1-A7).

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `gate` | string | n/a | Gate serial. |
| `component` | string | n/a | Current component (driven, bootstrap, total). |
| `symbol` | string | n/a | `I_CD`, `I_bs`, `I_p`. |
| `value` | number | MA | Current value. The driven and bootstrap currents sum to the plasma current: 8.16 + 1.50 = 9.66 MA. |
| `unit` | string | n/a | `MA`. |
| `note` | string | n/a | Basis / condition. |

## data/KFE-019_ramp_trajectory.csv
The non-inductive current build versus time (gate BR-CX-07). Drives Figure 2.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `t_s` | number | s | Time from the seed. |
| `Ip_MA` | number | MA | Plasma current. |
| `ICD_MA` | number | MA | Driven (neutral-beam) current; ceiling 8.16 MA. |
| `Ibs_MA` | number | MA | Bootstrap current. |
| `Vloop_V` | number | V | Inductive loop voltage; held below 1.4 V. |
| `note` | string | n/a | Phase context. |

## data/KFE-019_qprofile.csv
The safety-factor evolution along the ramp (gate BR-L1-A7).

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `phase` | string | n/a | Ramp phase (`seed`, `early-ramp`, `mid-ramp`, `flat-top`). |
| `t_s` | number | s | Representative time. |
| `q_0` | number | - | Central safety factor; held above 1. |
| `q_95` | number | - | Edge safety factor; held above the q=2 boundary, relaxing to 3.0. |
| `shape` | enum | n/a | `hollow` (reversed shear), `relaxing`, or `monotonic`. |
| `note` | string | n/a | Context. |

## data/KFE-019_runaway_precursor.csv
The runaway precursor lead times against the SPI requirement (gates BR-SX-10, BR-CX-31). Drives Figure 3.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `gate` | string | n/a | Gate serial. |
| `channel` | string | n/a | Precursor channel, or the SPI requirement row. |
| `lead_ms` | number | ms | Warning lead time (for the requirement row, the 30 ms threshold). |
| `clears_spi` | enum | n/a | `yes`, `no`, or `n/a`. |
| `role` | enum | n/a | `trigger`, `corroborating`, or `requirement`. |
| `note` | string | n/a | Context. |

## data/KFE-019_convergence.csv
The temporal convergence of the current-build integrator.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `dt_s` | number | s | Time step. |
| `rel_error_flattop` | number | - | Relative error in the flat-top current; falls first-order in the step. |
| `note` | string | n/a | Context. |

## data/KFE-019_canonical_anchors.csv
| Column | Type | Description |
|--------|------|-------------|
| `machine` | enum | `breeder`. |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (e.g. `I_p`, `gamma_CD`, `f_bs`, `Psi_ind`). `-` if none. |
| `value` | string | Frozen public value (ranges and signs kept as written, e.g. `-0.30`, `4.8`). |
| `unit` | string | Unit as written (`MA`, `MW`, `T`, `m`, `Wb`, `s`, `V`, `GHz`, `ms`, `%`, `x` for a factor). `-` if dimensionless. |
| `gate` | string | Gate serial the value resolves to. |

## inputs/KFE-019_public_anchors.json
The frozen public-canon anchor deck the record verifies against. `require_present` lists values that MUST appear
in the paper. Grouped `design_point`, `flux_budget`, `current_balance`, `ramp`, `density_and_q`,
`pre_ionization`, `runaway_precursor`, `honest_gates`; each anchor carries `value`, `unit`, and `gate`. The DOI
field is the headline v2 DOI. The triangularity sign is written with a Unicode minus in the paper; the unsigned
magnitude 0.30 is used in `require_present` to avoid a false ASCII substring miss.

## figures/KFE-019_figures_index.csv
| Column | Description |
|--------|-------------|
| `figure` | Figure id. |
| `file` | File name(s). |
| `caption` | Caption. |
| `alt` | Alt text. |
| `source_data` | The data file the figure is generated from. |
