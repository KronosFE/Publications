# Data dictionary, KFE-047

Field definitions for every data file in this package. All values are public-canon anchors, extracted verbatim
from the frozen baseline.

## data/KFE-047_gates.csv  ·  data/KFE-047_gates.json
The public detachment-control gate roster. One row per gate.

| Column | Type | Description |
|--------|------|-------------|
| `serial` | string | Gate serial, stable across versions (e.g. `BR-L2-A21`). `BR` = breeder; `HX` a heat-exhaust serial; `CX` a configuration/exhaust serial; `L1` reduced-order, `L2` high-fidelity, `L4` supervisory control; `A#` an analysis serial; `CTRL-#` a reduced-order closed-loop controller demonstration. |
| `machine` | enum | `breeder`. |
| `layer` | string | Evidence layer: `L1` reduced-order, `L2` high-fidelity, `L4` supervisory control. |
| `domain` | string | Physics or control domain (`power-exhaust`, `atomic-data`, `core-radiation`, `equilibrium`, `erosion`, `thermal-hydraulics`, `design-point`, `control`). |
| `title` | string | The gate's question / result, in plain language. |
| `verdict` | enum | `reproduced` (re-run from frozen inputs and matched), `model-demonstrated` (a reduced-order closed-loop result calibrated to the frozen anchors, not a plant measurement), or `deferred` (a strengthening or scheduled item named openly, not yet a completed production number). |

## data/KFE-047_detach_scan.csv
The converged UEDGE upstream-density scan (gate BR-L2-A21). Drives Figure 1. One row per scan point.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `n_core_1e20` | number | 10^20 m^-3 | Core-density boundary value of the scan point. |
| `n_eu_1e20` | number | 10^20 m^-3 | Upstream electron density at that point. |
| `T_eu_eV` | number | eV | Upstream electron temperature. |
| `T_et_eV` | number | eV | Target electron temperature (the regulated detachment observable). |
| `ratio_nt_nu` | number | - | Divertor-to-upstream density ratio (density compression). |
| `state` | enum | n/a | `attached`, `marginal`, or `onset`. |
| `gate` | string | n/a | Gate serial. |

## data/KFE-047_ladders.csv
The peak-heat-flux ladder and the argon seed ladder (gates HX-14, BR-CX-02, BR-L2-A11-SUM). Drives Figure 2.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `kind` | enum | n/a | `heatflux` (a step of the peak target heat flux), `limit` (the coolable material limit), or `seed` (a step of the required core argon seed fraction). |
| `order` | integer | n/a | Ordinal position within its series. |
| `label` | string | n/a | The ladder step. |
| `value` | number | MW/m2 or % | Peak target heat flux (`heatflux`/`limit`) or required core argon seed fraction (`seed`). |
| `unit` | string | n/a | `MW/m2` or `%`. |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context. |

## data/KFE-047_closedloop.csv
The reduced-order closed-loop demonstrations (gates CTRL-FRONT, CTRL-GUARD). Drives Figure 3. A demonstration of the
control laws on a model calibrated to the frozen anchors, not a plant measurement.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `panel` | enum | n/a | `temp` (the detachment hold, top panel) or `guard` (the radiated-fraction controller under the guard, bottom panel). |
| `t_ms` | number | ms | Time. |
| `a` | number | eV or normalised | For `temp`, the open-loop (fixed-seed) target temperature; for `guard`, the controller argon-seed command. |
| `b` | number | eV or normalised | For `temp`, the closed-loop target temperature; for `guard`, the guard-applied argon seed (clipped on the collapse boundary). |
| `c` | number | normalised | For `guard`, the core radiation held on the collapse boundary; empty for `temp`. |
| `gate` | string | n/a | Gate serial. |

## data/KFE-047_canonical_anchors.csv
| Column | Type | Description |
|--------|------|-------------|
| `machine` | enum | `breeder`. |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (e.g. `q_parallel_design`, `lambda_q`, `n_t/n_u`, `T_et`, `c_W`). `-` if none. The heat-flux width is written `lambda_q` with an underscore. |
| `value` | string | Frozen public value (ranges and signs kept as written, e.g. `-0.30`, `14.4/5.28/1.05`). |
| `unit` | string | Unit as written (`MA`, `T`, `m`, `MW`, `MW/m2`, `GW/m2`, `mm`, `eV`, `ppm`, `degC`, `%`, `x`, `-` for dimensionless). |
| `gate` | string | Gate serial the value resolves to. |

## inputs/KFE-047_public_anchors.json
The frozen public-canon anchor deck the record verifies against. `require_present` lists values that MUST appear in
the paper. Grouped `design_point`, `detachment_window`, `impurity_budget`, `geometry_margin`, `control`, `supporting`;
each anchor carries `value`, `unit`, and `gate`. The DOI field is the headline v2 DOI. The triangularity value is
written with a Unicode minus in the paper and is intentionally omitted from `require_present` to avoid a false ASCII
substring miss.

## figures/KFE-047_figures_index.csv
| Column | Description |
|--------|-------------|
| `figure` | Figure id. |
| `file` | File name(s). |
| `caption` | Caption. |
| `alt` | Alt text. |
| `source_data` | The data file the figure is generated from. |
