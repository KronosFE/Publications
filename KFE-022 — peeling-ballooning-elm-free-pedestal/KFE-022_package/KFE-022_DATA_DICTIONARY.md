# Data dictionary, KFE-022

Field definitions for every data file in this package. All values are public-canon anchors, extracted verbatim
from the frozen baseline.

## data/KFE-022_gates.csv  ·  data/KFE-022_gates.json
The public edge-stability gate roster. One row per gate.

| Column | Type | Description |
|--------|------|-------------|
| `serial` | string | Gate serial, stable across versions (e.g. `BR-CX-08`). `BR` = breeder; `CX` = cross-cutting limit / extension case; `BV` = thermal-hydraulic / balance-of-plant; `L1` reduced-order, `L2` high-fidelity; a `KFE-CF-` serial is a control-and-view (operational verifier) item. |
| `machine` | enum | `breeder`. |
| `layer` | string | Evidence layer: `L1` reduced-order, `L2` high-fidelity. |
| `domain` | string | Physics domain (`edge-stability`, `ideal-stability`, `thermal-hydraulics`, `error-field`, `equilibrium`, `verifier`). |
| `title` | string | The gate's question / result, in plain language. |
| `verdict` | enum | `reproduced` (re-run from frozen inputs and matched) or `deferred` (a strengthening or scheduled item named openly, not yet a completed production number). |

## data/KFE-022_ballooning.csv
The computed ideal ballooning first-stability boundary and the two edge states. Drives Figure 1.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `kind` | enum | n/a | `boundary` (a point on the computed alpha_crit(s) curve), `nt_edge` (the frozen negative-triangularity operating point), or `hmode` (an equivalent H-mode pedestal driven to the boundary). |
| `s` | number | - | Magnetic shear. |
| `alpha` | number | - | Normalized pressure gradient: alpha_crit on the boundary, alpha_e at the edge states. |
| `label` | string | n/a | Context for the marked states. |
| `gate` | string | n/a | Gate serial. |

## data/KFE-022_heatloads.csv
The ELM transient and the steady divertor loads (gates BR-CX-08, BV-06, BR-CX-02). Drives Figure 2.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `load` | string | n/a | The load on the plasma-facing components. |
| `value` | number | MW/m2 | Peak heat flux. |
| `unit` | string | n/a | `MW/m2`. |
| `regime` | enum | n/a | `impulsive`, `quasi-continuous`, or `material` (a stationary material limit). |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context. |

## data/KFE-022_errorfield.csv
The 2/1 locked-mode error-field penetration threshold versus Greenwald fraction, the intrinsic error field, and the
margin (gate BR-CX-33). Drives Figure 3.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `quantity` | enum | n/a | `penetration_threshold`, `intrinsic_error_field`, or `margin_M_EF`. |
| `f_G` | number | - | Greenwald fraction at which the row applies (blank for the constant intrinsic level). |
| `value` | number | - | The normalized error field delta_B/B_T, or the margin factor for `margin_M_EF`. |
| `unit` | string | n/a | `-` (dimensionless) or `x` (a factor). |
| `kind` | enum | n/a | `anchor` (a frozen public-canon value) or `schematic` (a point on the illustrative density scaling away from the canon operating point). |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context. |

## data/KFE-022_canonical_anchors.csv
| Column | Type | Description |
|--------|------|-------------|
| `machine` | enum | `breeder`. |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (e.g. `alpha_e`, `alpha_crit`, `q_ELM`, `M_EF`, `f_G`). `-` if none. |
| `value` | string | Frozen public value (ranges and signs kept as written, e.g. `-0.30`, `1e-3`). |
| `unit` | string | Unit as written (`MA`, `T`, `m`, `MW/m2`, `ms`, `mm`, `%`, `x` for a factor). `-` if dimensionless. |
| `gate` | string | Gate serial the value resolves to. |

## inputs/KFE-022_public_anchors.json
The frozen public-canon anchor deck the record verifies against. `require_present` lists values that MUST appear in
the paper. Grouped `design_point`, `edge_stability`, `ballooning_boundary`, `transient_load`, `error_field`,
`operating_window`; each anchor carries `value`, `unit`, and `gate`. The DOI field is the headline v2 DOI. The
triangularity value is written with a Unicode minus in the paper and is intentionally omitted from
`require_present` to avoid a false ASCII substring miss.

## figures/KFE-022_figures_index.csv
| Column | Description |
|--------|-------------|
| `figure` | Figure id. |
| `file` | File name(s). |
| `caption` | Caption. |
| `alt` | Alt text. |
| `source_data` | The data file the figure is generated from. |
