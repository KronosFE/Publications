# Data dictionary, KFE-015

Field definitions for every data file in this package. All values are public-canon anchors, extracted verbatim
from the frozen baseline.

## data/KFE-015_gates.csv  ·  data/KFE-015_gates.json
The public gate roster for the vertical-stability-and-control study. One row per gate.

| Column | Type | Description |
|--------|------|-------------|
| `serial` | string | Gate serial, stable across versions (e.g. `BV-03`). `BR` = breeder; `BV` = vertical; `CX` = limit/extension case; `QS` = quench / stress (disruption loads); `KX` = KODEX surrogate; `-RW` suffix = owed distributed resistive-wall / eddy solve. |
| `machine` | enum | `breeder`. |
| `layer` | string | Evidence layer: `L1` reduced-order · `L2` high-fidelity. |
| `domain` | string | Physics domain (`equilibrium`, `vertical-stability`, `disruption`, `surrogate`). |
| `title` | string | The gate's question / result, in plain language. |
| `verdict` | enum | `reproduced` (re-run from frozen inputs and matched) or `deferred` (a strengthening item named openly, not yet a completed production number). |

## data/KFE-015_response.csv
The closed-loop and open-loop vertical excursion as a function of time (gate BV-03). Drives Figure 1.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `t_ms` | number | ms | Time after the disturbance. |
| `Z_closed_mm` | number | mm | Closed-loop vertical excursion from a 5 mm seed, evaluated from the stated modal solution Z(t)=c1 e^(s_slow t)+c2 e^(s_fast t) with c1=8.64, c2=-3.64, s_slow=-14/s, s_fast=-964/s; peaks at 8.1 mm at 3.54 ms. |
| `Z_open_mm` | number | mm | Open-loop runaway, 5 e^(gamma t) with gamma=677/s. The value `999` marks the excursion running past the plotted scale (it reaches the wall). |
| `note` | string | n/a | Context. |

## data/KFE-015_elongation.csv
The normalized vertical growth and the PF-converter rating as a function of elongation (gates BV-03, BR-CX-06).
Drives Figure 2.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `gate` | string | n/a | Gate serial. |
| `kappa` | number | - | Elongation. |
| `gamma_tau_w` | number | - | Normalized open-loop vertical growth, gamma_tau_w(kappa)=6.44/(kappa_c-kappa). The value `999` marks the ideal-wall divergence at the critical elongation (growth unbounded). |
| `converter_MVA` | number | MVA | PF-converter rating, S(kappa)=39.2/(kappa_c-kappa). The value `999` marks the divergence. |
| `note` | string | n/a | Context. |

## data/KFE-015_vde_loads.csv
The VDE-endpoint loads as a function of current-quench time at halo current ~2.9 MA (gate QS-14). Drives Figure 3.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `gate` | string | n/a | Gate serial. |
| `tau_CQ_ms` | number | ms | Current-quench time (inductive L/R band 7-19 ms). |
| `F_vertical_MN` | number | MN | Peak vertical load (halo-driven, the design envelope; comparatively quench-time-insensitive). |
| `F_sideways_MN` | number | MN | Sideways load (halo-driven, quench-time-insensitive). |
| `F_eddy_MN` | number | MN | Eddy-current load, rising toward the fast end of the band as the field rate of change scales with the inverse quench time. |
| `note` | string | n/a | Context. |

## data/KFE-015_canonical_anchors.csv
| Column | Type | Description |
|--------|------|-------------|
| `machine` | enum | `breeder`. |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (e.g. `gamma_tau_w`, `khat`, `K_p_star`, `kappa_max`, `I_h`). `-` if none. |
| `value` | string | Frozen public value (ranges and signs kept as written, e.g. `-0.30`, `-964`). |
| `unit` | string | Unit as written (`MA`, `T`, `m`, `ms`, `%`, `V/m`, `1/s`, `MVA`, `MN`, `kV`, `kA`, `x` for a factor). `-` if dimensionless. |
| `gate` | string | Gate serial the value resolves to. |

## inputs/KFE-015_public_anchors.json
The frozen public-canon anchor deck the record verifies against. `require_present` lists values that MUST appear
in the paper. Grouped `design_point`, `vessel`, `open_loop`, `feedback`, `time_domain`, `converter`,
`elongation_headroom`, `vde_endpoint`, `surrogate`, `methods`; each anchor carries `value`, `unit`/`gate` where
applicable. The DOI field is the headline v2 DOI. The triangularity value is written with a Unicode minus in the
paper and is intentionally omitted from `require_present` to avoid a false ASCII substring miss.

## figures/KFE-015_figures_index.csv
| Column | Description |
|--------|-------------|
| `figure` | Figure id. |
| `file` | File name(s). |
| `caption` | Caption. |
| `alt` | Alt text. |
| `source_data` | The data file the figure is generated from. |
