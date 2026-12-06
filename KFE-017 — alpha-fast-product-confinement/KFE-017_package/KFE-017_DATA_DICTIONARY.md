# Data dictionary, KFE-017

Field definitions for every data file in this package. All values are public-canon anchors, extracted verbatim
from the frozen baseline.

## data/KFE-017_gates.csv  ·  data/KFE-017_gates.json
The public confinement gate roster for the fast-ion and alpha-confinement study. One row per gate.

| Column | Type | Description |
|--------|------|-------------|
| `serial` | string | Gate serial, stable across versions. `BR-L1-A14` = breeder L1 orbit-width hierarchy and analytic shell estimate; `BR-L2-A20` = breeder L2 orbit-following arbitration, collisional ensemble and first-wall load map; `-AE` suffix = deferred Alfven-eigenmode fast-ion-MHD item. |
| `machine` | enum | `breeder`. |
| `layer` | string | Evidence layer: `L1` reduced-order / analytic · `L2` high-fidelity orbit-following. |
| `domain` | string | Physics domain (`orbit-hierarchy`, `shell-estimate`, `confinement`, `cross-code`, `first-wall`, `ripple`, `calibration`, `alpha-heating`, `fast-ion-mhd`). |
| `title` | string | The gate's question / result, in plain language. |
| `verdict` | enum | `reproduced` (re-run from frozen inputs and matched) or `deferred` (an out-of-scope item named openly, not yet a completed production number). |

## data/KFE-017_orbit_scales.csv
The fast-alpha orbit-width hierarchy at the frozen design point (gate BR-L1-A14). Drives Figure 1.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `quantity` | string | n/a | Human-readable scale name (Larmor radius, banana width, potato width, minor radius). |
| `symbol` | string | n/a | Symbol as written (`rho_L`, `Delta_b`, `w_p`, `a`). |
| `value_cm` | number | cm | Radial excursion scale. |
| `normalized_to_a` | number | - | The scale divided by the minor radius a. |
| `gate` | string | n/a | Gate serial the value resolves to. |
| `note` | string | n/a | Context. |

## data/KFE-017_methods.csv
The alpha loss fraction across methods, the arbitration (gates BR-L1-A14, BR-L2-A20). Drives Figure 2.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `method` | string | n/a | The estimate: analytic shell (refuted), ASCOT5 prompt (A), ASCOT5 collisional (B), GPU follower (ripple), calibration bound. |
| `markers` | string | - | Marker count (`-` for the analytic estimate). |
| `confined_pct` | string | % | Confined fraction. |
| `loss_pct` | number | % | Alpha loss fraction. |
| `mean_wall_load_kwm` | string | kW/m2 | Mean first-wall alpha load (`-` where not applicable). |
| `peak_wall_load_kwm` | string | kW/m2 | Peak first-wall alpha load (`-` where not applicable). |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Conditions. |

## data/KFE-017_ripple.csv
The alpha loss fraction and peak first-wall load versus toroidal-field ripple amplitude (gate BR-L2-A20). Drives
Figure 3.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `gate` | string | n/a | Gate serial. |
| `ripple_pct` | number | % | Toroidal-field ripple amplitude at the plasma edge. |
| `loss_pct` | number | % | Alpha loss fraction at that ripple amplitude. |
| `peak_wall_load_kwm` | number | kW/m2 | Peak first-wall alpha load. |
| `note` | string | n/a | Context. |

## data/KFE-017_canonical_anchors.csv
| Column | Type | Description |
|--------|------|-------------|
| `machine` | enum | `breeder`. |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (`rho_L`, `Delta_b`, `w_p`, `f_t`, `conf_A`, `q_mean_A`). `-` if none. |
| `value` | string | Frozen public value (ranges and signs kept as written, e.g. `-0.30`, `99.977`). |
| `unit` | string | Unit as written (`MA`, `T`, `m`, `cm`, `%`, `MeV`, `MW`, `kW/m2`, `ms`). `-` if dimensionless. |
| `gate` | string | Gate serial the value resolves to. |

## inputs/KFE-017_public_anchors.json
The frozen public-canon anchor deck the record verifies against. `require_present` lists values that MUST appear
in the paper. Grouped `design_point`, `orbit_hierarchy`, `shell_estimate`, `confinement`, `first_wall`, `ripple`,
`slowing_down`, `campaign`; each anchor carries `value`, `unit`, and `gate`. The DOI field is the headline v2 DOI.
The triangularity value is written with a Unicode minus in the paper and is intentionally omitted from
`require_present` to avoid a false ASCII substring miss.

## figures/KFE-017_figures_index.csv
| Column | Description |
|--------|-------------|
| `figure` | Figure id. |
| `file` | File name(s). |
| `caption` | Caption. |
| `alt` | Alt text. |
| `source_data` | The data file the figure is generated from. |
