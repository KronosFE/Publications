# Data dictionary, KFE-111

Field definitions for every data file in this package. All values are public-canon anchors, extracted verbatim from the frozen
baseline.

## data/KFE-111_gates.csv  ·  data/KFE-111_gates.json
The public swap-logistics, availability, integrity and radial-build gate roster. One row per gate.

| Column | Type | Description |
|--------|------|-------------|
| `serial` | string | Gate serial, stable across versions. `BR-SX-18` = swap critical path, availability and fleet RAMI; `BR-SX-16` = lifetime-and-integrity synthesis (neutron-lifetime bound, structural, quench); `BR-SX-12` = inboard fast-fluence shield attenuation; `BR-SXD-06` = radial-budget reconciliation; `BR-SXD-06-GEO` and `BR-SX-16-QP` = the two named open items (deferred). |
| `machine` | enum | `breeder` (Hyperion). |
| `layer` | string | Evidence layer: `SX` structural/thermal/systems analysis, `SXD` structural/dimensional (radial build). |
| `domain` | string | Result domain (`swap-logistics-availability-fleet`, `lifetime-integrity-bound`, `shield-attenuation`, `radial-build`). |
| `title` | string | The gate's result, in plain language. |
| `verdict` | enum | `reproduced` (re-run from frozen inputs and matched) or `deferred` (a bounded open item named openly, not yet a completed production number). |

## data/KFE-111_swap_path.csv
The activity-on-node decomposition of the cartridge-swap outage. Drives Figure 2.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `id` | string | n/a | Activity identifier A1 to A9. |
| `activity` | string | n/a | The activity description. |
| `duration_d` | number | days | Most-likely PERT duration of the activity. |
| `role` | enum | n/a | `serial` (on the critical path) or `thermal` (the two cold-mass thermal activities A2 and A8). |
| `cumulative_d` | number | days | Cumulative outage time at the end of the activity; the final value is the 21.5 d makespan. |

## data/KFE-111_availability.csv
The renewal-reward availability curve and the two operating-point markers. Drives Figure 1.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `L_fpy` | number | fpy | Cartridge neutron life (full-power-years). |
| `A0` | number | - | Swap-degraded availability A_0 = c_0 L / (L + c_0 T_o) at that life, with c_0 = 0.69 and T_o = 0.0589 yr. |
| `kind` | enum | n/a | `curve` (a point on the availability curve) or `marker` (an operating point: design at 0.21 fpy, mid-current at 0.46 fpy). |
| `label` | string | n/a | For a marker, its description. |

## data/KFE-111_fleet.csv
The four-unit fleet coincidence distribution. Drives Figure 3.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `K` | integer | units | Number of units simultaneously in swap, 0 to 4. |
| `p_design_independent` | number | - | Probability of K units offline under independent phasing at the design point, Binomial(4, 1-A_up) with A_up = 0.838. |
| `p_mid_independent` | number | - | Probability of K units offline under independent phasing at the mid-current point, with A_up = 0.919. |
| `staggered_feasible` | enum | n/a | Whether K units can be offline under deterministic staggering (`yes` for K <= K_max = 1, `no` otherwise); staggering removes the K >= 2 coincident-outage tail. |

## data/KFE-111_shield.csv
The inboard fast fluence and cartridge life versus tungsten-carbide shield thickness. Used by the inline shield figure.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `shield_cm` | number | cm | Inboard tungsten-carbide shield thickness. |
| `fluence_n_m2_fpy` | number | n m^-2 fpy^-1 | Inboard fast neutron fluence (E > 0.1 MeV) per full-power year. |
| `life_fpy` | number | fpy | Cartridge life = Phi_lim / fluence, with Phi_lim = 3.9e22 m^-2. |
| `kind` | enum | n/a | `openmc` (an OpenMC/ENDF-B-VIII.0 anchor point) or `fit` (the 2 cm thinned point from the 7.5 cm attenuation length). |
| `note` | string | n/a | Context. |

## data/KFE-111_radial.csv
The inboard radial-build stack against the plasma-edge envelope. Used by the inline radial figure. The frozen anchors are the
30 cm shield, the 0.74 m build sum and the 0.72 m envelope; the vessel/gap and winding-pack split is an illustrative apportionment
pinned to those.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `layer` | string | n/a | The build layer, or the build sum / envelope summary rows. |
| `inner_cm` | number | cm | Inner radius of the layer, measured from the machine axis. |
| `outer_cm` | number | cm | Outer radius of the layer. |
| `thickness_cm` | number | cm | Layer thickness. |
| `kind` | enum | n/a | `frozen` (a frozen anchor: shield, build sum, envelope) or `illustrative` (an apportionment pinned to the frozen sum). |
| `note` | string | n/a | Context. |

## data/KFE-111_canonical_anchors.csv
| Column | Type | Description |
|--------|------|-------------|
| `machine` | enum | `breeder`. |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (e.g. `T_o`, `A_0`, `A_up`, `p_B`, `sigma_vm`, `lambda_eff`, `b`). `-` if none. |
| `value` | string | Frozen public value (scientific notation and signs kept as written, e.g. `21.5`, `0.578`, `113`, `181`, `0.74`, `7.5`, `-0.30`). |
| `unit` | string | Unit as written (`MW`, `MA`, `T`, `m`, `d`, `yr`, `fpy`, `%`, `MPa`, `MN`, `cm`, `units`). `-` if dimensionless. |
| `gate` | string | Gate serial the value resolves to. |

## inputs/KFE-111_public_anchors.json
The frozen public-canon anchor deck the record verifies against. `require_present` lists values that MUST appear in the paper.
Grouped `design_point`, `inboard_envelope`, `swap_critical_path`, `availability`, `lifetime_bound`, `shield_attenuation`,
`radial_budget`, `fleet`; each anchor carries `value`, `unit`, and `gate`. The DOI field is the headline v2 DOI. The triangularity
value is written with a Unicode minus in the paper and is intentionally omitted from `require_present` to avoid a false ASCII
substring miss.

## figures/KFE-111_figures_index.csv
| Column | Description |
|--------|-------------|
| `figure` | Figure id. |
| `file` | File name(s). |
| `caption` | Caption. |
| `alt` | Alt text. |
| `source_data` | The data file the figure is generated from. |
