# Data dictionary, KFE-107

Field definitions for every data file in this package. All values are public-canon anchors, extracted verbatim from the
frozen baseline.

## data/KFE-107_gates.csv  ·  data/KFE-107_gates.json
The public acceptance-criteria roster. One row per criterion / result.

| Column | Type | Description |
|--------|------|-------------|
| `serial` | string | Anchor serial, stable across versions (e.g. `BR-L1-A2`, `BR-L1-A7`, `BR-L1-A12`, `BR-L1-A13`, `BR-L1-A13b`, `BR-L2-A19`, `BR-SX-12`, `BR-SX-16`, `BR-CX-09`, `KX-L1-A21`). `BR-L1` = breeder level-1 anchor; `BR-L2` = breeder level-2; `BR-SX` = breeder subsystem; `BR-CX` = breeder cross-cutting; `KX-L1` = cross-machine reduced-order. |
| `machine` | enum | `breeder` (every window anchor here serves the Hyperion breeder). |
| `domain` | string | Physics domain (`source-strength-model`, `source-life-invariance`, `design-anchor`, `first-wall-damage`, `shield-life-trade`, `centrepost-life`, `swap-cadence`, `free-boundary-equilibrium`, `admissible-current-window`, `control-barrier-invariance`, `tritium-startup-margin`, `density-limit`, `ideal-kink-margin`, `radial-budget-reconciliation`). |
| `title` | string | The criterion / result, in plain language. |
| `verdict` | enum | `reproduced` (demonstrated on the frozen, independently reproduced solves) or `deferred` (a named refinement not yet closed on the design geometry). |

## data/KFE-107_canonical_anchors.csv
The frozen design-point and synthesis anchors.

| Column | Type | Description |
|--------|------|-------------|
| `machine` | enum | `breeder` or `cross`. |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (e.g. `I_p`, `Q`, `P_fus`, `S_n`, `Gamma_w`, `d_dot`, `tau_life`, `nu_swap`, `I_min`, `I_max`, `q95`, `B_cp`). `-` if none. |
| `value` | string | Frozen public value (e.g. `9.656`, `3.076`, `85.04`, `1.885`, `18.85`, `0.21`, `8.779`, `16.84`). |
| `unit` | string | Unit as written (`MA`, `-`, `MW`, `MW m^-2`, `dpa fpy^-1`, `fpy`, `fpy^-1`, `m`, `T`, `kg yr^-1`, `x`, `m^-2`, `n s^-1`). |
| `gate` | string | Anchor serial the value resolves to. |

## data/KFE-107_invariance.csv
The register operating points on the source-strength / centrepost-life invariance (anchors BR-L1-A2, BR-SX-16).
Drives Figure 1 and Table 2.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `operating_point` | string | n/a | The operating point (`design`, `high-Q`, `off-duty-peak`, `mid-current`). |
| `f_G` | number | - | Greenwald fraction at the point (blank where not quoted). |
| `T_i_keV` | number | keV | Ion temperature at the point (blank where not quoted). |
| `Sn_norm` | number | - | Neutron source strength normalised to the design point (1.00, 0.967, 1.79, 0.46). |
| `Gammaw_norm` | number | - | First-wall load normalised to the design point; equals `Sn_norm` by the invariance. |
| `Q` | number | - | Fusion gain where defined (3.076 design, 3.865 high-Q; blank otherwise). |
| `life_fpy` | number | fpy | Centrepost life, the reciprocal of `Sn_norm` times the per-cartridge budget (0.21, 0.22, 0.12, 0.46). |
| `sustained` | enum | n/a | `yes` or `no` (the off-duty peak is achievable instantaneously but not sustainable). |
| `gate` | string | n/a | Anchor serial. |
| `note` | string | n/a | Plain-language note. |

## data/KFE-107_window.csv
The constraint ledger for the admissible current window (anchor KX-L1-A21). Drives Figure 2 and Table 3.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `gate` | string | n/a | The constraint function (`g_q`, `g_Phi`, `g_kink`, `g_T`). |
| `mechanism` | string | n/a | The physical mechanism (q95 / ideal-MHD edge, centrepost fluence, ideal n=1 external kink, tritium startup). |
| `scaling` | string | n/a | How the gate scales with plasma current. |
| `bound_MA` | number | MA | The current bound the gate sets (8.779, 9.656, 10.73, 6.1). |
| `edge` | enum | n/a | `floor` or `ceiling`. |
| `binds` | string | n/a | Whether the gate binds at the design point (yes (floor), yes (ceiling), no (above the fluence ceiling), no (1.70x margin)). |

## data/KFE-107_shield.csv
The inboard-shield lever (anchor BR-L1-A13b). Drives Figure 3.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `t_shield_cm` | number | cm | Inboard tungsten-carbide shield thickness (0 to 45). |
| `fast_fluence_m2_fpy` | number | m^-2 fpy^-1 | Centrepost fast-neutron fluence (E > 0.1 MeV), falling from 2.9e25 to 1.7e23. |
| `centrepost_life_fpy` | number | fpy | Centrepost life, the allowable fluence 1e23 m^-2 divided by the fast fluence, rising from 0.0034 to 0.588. |
| `gate` | string | n/a | Anchor serial. |

## data/KFE-107_tritium.csv
Net tritium production against plasma current (anchor KX-L1-A21).

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `current_MA` | number | MA | Plasma current. |
| `mdot_T_kg_yr` | number | kg yr^-1 | Net tritium production; 3.17 at the window floor 8.779 MA, 1.87 at the binding current 6.1 MA. |
| `requirement_kg_yr` | number | kg yr^-1 | The tritium-startup requirement, 1.87 kg yr^-1. |
| `gate` | string | n/a | Anchor serial. |

## inputs/KFE-107_public_anchors.json
The frozen public-canon anchor deck the record verifies against. `require_present` lists values that MUST appear in the
paper. Grouped `design_point`, `invariance`, `shield`, `window`, `tritium`, `mhd`, `magnets`, `codes`; each anchor
carries `value`, `unit`, and `gate`. The DOI field is the headline v2 DOI. Generic values (the on-axis field 8 T, the
aspect ratio 2.5, the elongation 2.0) are too generic for a substring match and are intentionally omitted from
`require_present`.

## figures/KFE-107_figures_index.csv
| Column | Description |
|--------|-------------|
| `figure` | Figure id. |
| `file` | File name(s). |
| `caption` | Caption. |
| `alt` | Alt text. |
| `source_data` | The data file the figure is generated from. |
