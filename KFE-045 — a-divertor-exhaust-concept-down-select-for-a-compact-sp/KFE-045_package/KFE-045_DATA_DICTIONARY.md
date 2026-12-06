# Data dictionary, KFE-045

Field definitions for every data file in this package. All values are public-canon anchors, extracted verbatim
from the frozen baseline.

## data/KFE-045_gates.csv  ·  data/KFE-045_gates.json
The public divertor-exhaust down-select gate roster. One row per gate.

| Column | Type | Description |
|--------|------|-------------|
| `serial` | string | Gate serial, stable across versions (e.g. `BR-SX-09`). `BR` = breeder; `HX` a heat-exhaust serial; `CX` a configuration/exhaust serial; `L1` reduced-order, `L2` high-fidelity; `A#` an analysis serial; `SX` a systems/thermal serial; `P3-CFD-##` a real-CAD thermofluid run. |
| `machine` | enum | `breeder`. |
| `layer` | string | Evidence layer: `L1` reduced-order, `L2` high-fidelity. |
| `domain` | string | Physics domain (`power-exhaust`, `equilibrium`, `thermal-hydraulics`, `design-point`). |
| `title` | string | The gate's question / result, in plain language. |
| `verdict` | enum | `reproduced` (re-run from frozen inputs and matched) or `deferred` (a strengthening or scheduled item named openly, not yet a completed production number). |

## data/KFE-045_heatflux_ladder.csv
The peak target heat flux by divertor option (gates HX-14, BR-CX-02, BR-SX-09). Drives Figure 1.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `order` | integer | n/a | Ordinal position along the ladder. |
| `option` | string | n/a | The divertor option. |
| `flux_mwm2` | number | MW/m2 | Peak target heat flux (governing number for the option in its stated regime). |
| `regime` | string | n/a | `attached unmitigated`, `attached`, `detached stacked`, `detached flux-split`, or `vapor-box closure`. |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context. |

## data/KFE-045_cascade_closure.csv
The lever cascade and the Monte-Carlo closure (gates HX-14, BR-CX-02, BR-SX-09). Drives Figure 2.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `kind` | enum | n/a | `cascade` (a step of the running peak target flux) or `closure` (a Monte-Carlo closure probability). |
| `order` | integer | n/a | Ordinal position within its series. |
| `label` | string | n/a | The cascade step or the stacked configuration. |
| `value` | number | MW/m2 or % | The running peak target flux (cascade) or the closure probability (closure). |
| `unit` | string | n/a | `MW/m2` or `%`. |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context. |

## data/KFE-045_flowing_li.csv
The redundant flowing-lithium film and the real-CAD interface temperatures (gates HX-16, P3-CFD-02). Drives Figure 3.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `kind` | enum | n/a | `film` (handled flux versus film speed) or `cfd` (a real-CAD interface temperature). |
| `label` | string | n/a | The film speed point, or the CFD case (`detached`, `limit`, `attached`). |
| `x` | number | m/s | Film speed for a `film` row; 0 for a `cfd` row. |
| `y` | number | MW/m2 or degC | Handled surface heat flux for a `film` row, or interface temperature for a `cfd` row. |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context. |

## data/KFE-045_canonical_anchors.csv
| Column | Type | Description |
|--------|------|-------------|
| `machine` | enum | `breeder`. |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (e.g. `q_parallel`, `lambda_q`, `q_t_SX`, `P_stacked`, `T_int`). `-` if none. |
| `value` | string | Frozen public value (ranges and signs kept as written, e.g. `-0.30`, `14.4/5.3/1.05`). |
| `unit` | string | Unit as written (`MA`, `T`, `m`, `MW`, `MW/m2`, `GW/m2`, `mm`, `eV`, `degC`, `%`, `-` for dimensionless). |
| `gate` | string | Gate serial the value resolves to. |

## inputs/KFE-045_public_anchors.json
The frozen public-canon anchor deck the record verifies against. `require_present` lists values that MUST appear in
the paper. Grouped `design_point`, `upstream_boundary`, `heatflux_ladder`, `detachment`, `liquid_metal`,
`real_cad_cfd`; each anchor carries `value`, `unit`, and `gate`. The DOI field is the headline v2 DOI. The
triangularity value is written with a Unicode minus in the paper and is intentionally omitted from `require_present`
to avoid a false ASCII substring miss.

## figures/KFE-045_figures_index.csv
| Column | Description |
|--------|-------------|
| `figure` | Figure id. |
| `file` | File name(s). |
| `caption` | Caption. |
| `alt` | Alt text. |
| `source_data` | The data file the figure is generated from. |
