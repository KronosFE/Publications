# Data dictionary, KFE-052

Field definitions for every data file in this package. All values are public-canon anchors, extracted verbatim
from the frozen baseline.

## data/KFE-052_gates.csv  ·  data/KFE-052_gates.json
The public particle-balance gate roster for the fueling, density and helium-ash case. One row per gate.

| Column | Type | Description |
|--------|------|-------------|
| `serial` | string | Gate serial, stable across versions (e.g. `BR-L1-A1`, `BR-CX-09`). `BR` = breeder; `KX` = control; `KFE-CF` = fueling scheduler. |
| `machine` | enum | `breeder`. |
| `layer` | string | Evidence layer: `L1` reduced-order / anchor; `L2` high-fidelity or portfolio solve. |
| `domain` | string | Physics domain (`reduced-order`, `fast-ion`, `particle`, `edge`, `control`, `thermal`, `materials`, `transport`). |
| `title` | string | The gate's question / result, in plain language. |
| `verdict` | enum | `reproduced` (re-run from frozen inputs and matched) or `deferred` (a strengthening item named openly, not yet a completed production number). |

## data/KFE-052_canonical_anchors.csv
| Column | Type | Description |
|--------|------|-------------|
| `machine` | enum | `breeder`. |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (e.g. `S_alpha`, `f_G`, `tau_He`). `-` if none. |
| `value` | string | Frozen public value (ranges and scientific notation kept as written). |
| `unit` | string | Unit as written (`MW`, `MA`, `T`, `m`, `1/s`, `1/m3`, `%`, `s`, `kW/m2`). `-` if dimensionless. |
| `gate` | string | Gate serial the value resolves to. |

## data/KFE-052_particle_balance.csv
The source-to-exhaust rate budget for Figure 1 (gates BR-L1-A1, BR-L2-A20). One row per channel.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `channel` | number | n/a | Ordinal (1 = D-T burn ... 3 = prompt alpha loss). |
| `label` | string | n/a | Human-readable channel name. |
| `rate_per_s` | number | 1/s | Particle rate per second (plotted on a log axis). |
| `rate_label` | string | n/a | The value as written. |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context. |

## data/KFE-052_density_ceiling.csv
The operating-density ceiling for Figure 2 (gate BR-CX-09). One row per configuration.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `point` | number | n/a | Ordinal (1 = design band, 2 = gas reach, 3 = Greenwald limit). |
| `config` | string | n/a | Density-fraction regime. |
| `f_G` | number | - | Greenwald density fraction, f_G = n_bar / n_GW. |
| `neutron_load_pct` | number | % | First-wall neutron load relative to the design band (100% at f_G 0.36); 0 marks the disruptive Greenwald reference, which is not an operating point. |
| `density_m3` | number | 1/m3 | Volume-average electron density. |
| `density_label` | string | n/a | The density as written. |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context. |

## data/KFE-052_ash_exhaust.csv
The helium-ash steady state and the fuel-dilution cost for Figure 3 (gate BR-CX-09). One row per operating
point along the exhaust relation f_He[%] = 0.575 tau_He[s].

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `tau_He_s` | number | s | Effective (global) helium particle-confinement time. |
| `f_He_pct` | number | % | Steady helium-ash fraction, f_He = 0.575 tau_He. |
| `fusion_power_fraction` | number | - | Fusion power relative to ash-free, (1 - 2 f_He)^2. |
| `fusion_penalty_pct` | number | % | Fusion-power penalty from dilution. |
| `delta_Zeff` | number | - | Effective-charge increment, Delta Z_eff = 2 f_He. |
| `marker` | string | n/a | `tolerance` marks the 5% ash design tolerance. |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context. |

## data/KFE-052_peaking_gain.csv
The pellet peaking payoff for Figure 4 (gate BR-CX-09). One row per peaking factor.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `p` | number | - | Core density peaking factor, p = n_0 / <n>. |
| `gain` | number | - | Fusion-rate gain at fixed volume-average density, g(p) = p^2/(2p-1). |
| `gain_label` | string | n/a | The gain as written. |
| `marker` | string | n/a | `flat`, `p2` or `p3` mark the annotated points. |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context. |

## inputs/KFE-052_public_anchors.json
The frozen public-canon anchor deck the record verifies against. `require_present` lists values that MUST
appear in the paper. Grouped `design_point`, `particle_balance`, `alpha_confinement`, `density_ceiling`,
`peaking_gain`, `helium_ash_exhaust`, `fuel_dilution`, `burn_up_and_throughput`, `pellet`, `operating_window`,
`exhaust_path`, `open_confirmation`; each anchor carries `value`, `unit`, and `gate`. The DOI field is the
headline v2 DOI.

## figures/KFE-052_figures_index.csv
| Column | Description |
|--------|-------------|
| `figure` | Figure id. |
| `file` | File name(s). |
| `caption` | Caption. |
| `alt` | Alt text. |
| `source_data` | The data file the figure is generated from. |
