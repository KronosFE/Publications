# Data dictionary, KFE-073

Field definitions for every data file in this package. All values are public-canon anchors, extracted verbatim from the
frozen baseline.

## data/KFE-073_gates.csv  ·  data/KFE-073_gates.json
The public facility-integration anchor roster. One row per anchor.

| Column | Type | Description |
|--------|------|-------------|
| `serial` | string | Anchor serial, stable across versions (e.g. `MV-CX-22`, `MV-CX-18`, `BU-L1-A1`). `MV` = MetroVolt facility; `BU` = burner; `CX` marks a coupled facility-integration anchor; `L1` reduced-order. |
| `machine` | enum | `burner`. |
| `domain` | string | Result domain (`availability`, `placement`, `efficiency`, `waste-heat`, `firming`, `maintenance`, `power-balance`). |
| `title` | string | The anchor's result, in plain language. |
| `verdict` | enum | `reproduced` (re-run from frozen inputs and matched) or `deferred` (the explicit reliability requirement and the islanded ceiling, carried openly). |

## data/KFE-073_canonical_anchors.csv
The frozen facility-integration anchors and the inherited burner operating point.

| Column | Type | Description |
|--------|------|-------------|
| `machine` | enum | `burner` or `facility`. |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (e.g. `A_tierIV`, `PUE`, `ERE`, `COP_HP`, `Q_E`, `B_plug`). |
| `value` | string | Frozen public value (e.g. `99.995`, `1.17`, `0.92`, `8.7`, `1.318`, `26.49`). |
| `unit` | string | Unit as written (`%`, `-`, `MWe`, `MWth`, `months`, `points`, `min/yr`, `T`, `MW`). |
| `gate` | string | Anchor serial the value resolves to. |

## data/KFE-073_sla.csv
The service-level targets (anchors MV-CX-19, MV-CX-22).

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `sla_pct` | number | % | Availability target (99.9, 99.99, 99.995, 99.999). |
| `allowed_downtime_min_yr` | number | min/yr | Allowed annual downtime (1 - A) times 525,600 minutes (526, 52.6, 26.3, 5.3). |
| `note` | string | n/a | Plain-language tier name. |
| `gate` | string | n/a | Anchor serial. |

## data/KFE-073_tier_iv.csv
The Monte-Carlo Tier-IV attainment (anchor MV-CX-22). Drives Figure 1 and Table 1.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `config` | enum | n/a | Redundancy configuration (`N+1`, `N+2`). |
| `mtbf_h` | number | hours | Module mean time between failures (2000 or 8000). |
| `redundancy` | number | - | Redundancy order r (1 or 2). |
| `p_meet_tier_iv` | number | - | Fraction of 2500 realisations clearing 99.995 percent (0.13, 0.77, 0.85). |
| `outcome` | enum | n/a | `misses` or `meets`. |
| `gate` | string | n/a | Anchor serial. |

## data/KFE-073_availability.csv
The k-out-of-M fleet downtime curve for N = 6 (anchor MV-CX-22). Drives the availability model figure.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `a` | number | - | Per-module availability. |
| `downtime_r0_min` | number | min/yr | Annual fleet downtime for redundancy order r = 0 (no spare). |
| `downtime_r1_min` | number | min/yr | Annual fleet downtime for r = 1 (N+1). |
| `downtime_r2_min` | number | min/yr | Annual fleet downtime for r = 2 (N+2). |
| `gate` | string | n/a | Anchor serial. |

## data/KFE-073_btm.csv
The behind-the-meter versus grid-tied comparison (anchor MV-CX-18). Drives Figure 2.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `path` | enum | n/a | `grid-tied` or `behind-the-meter`. |
| `delivered_availability_pct` | number | % | Delivered availability seen by the load (92.2, 98.5). |
| `time_to_power_months` | number | months | Time to first power (78, 30). |
| `gate` | string | n/a | Anchor serial. |

## data/KFE-073_pue_lever.csv
The PUE lever stack (anchor MV-CX-14). Drives Figure 3 and Table 2.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `lever` | string | n/a | The efficiency measure (baseline, DC-native conversion, direct-liquid cooling, absorption cooling, auxiliary and lighting). |
| `delta_pue` | number | - | Additive first-order PUE decrement (0, -0.05, -0.07, -0.04, -0.02). |
| `running_pue` | number | - | Running PUE after the lever (1.35 down to 1.17). |
| `gate` | string | n/a | Anchor serial. |

## data/KFE-073_wasteheat.csv
The absorption-cooling and heat-reuse balances (anchors MV-CX-12, MV-CX-13).

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `quantity` | string | n/a | Human-readable quantity (COP, cooling load, electric cooling, capture fraction, reuse factor). |
| `symbol` | string | n/a | Symbol as written. |
| `value` | string | n/a | Frozen public value (1.35, 100, 74, 800, 16.7, 1.5, 91, 0.90, 55, 75, 8.7, 1.0). |
| `unit` | string | n/a | Unit as written. |
| `gate` | string | n/a | Anchor serial. |

## data/KFE-073_cop_model.csv
The heat-pump COP model against capture temperature (anchor MV-CX-13). Drives Figure 4.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `T_c_C` | number | degC | Capture temperature (25 to 65). |
| `lift_K` | number | K | Temperature lift to the 75 C delivery loop. |
| `COP_HP` | number | - | Heat-pump coefficient at second-law efficiency 0.5 (COP = 0.5 times T_h over the lift; 8.7 at 55 C). |
| `regime` | enum | n/a | `air-low`, `intermediate`, or `practical`. |
| `gate` | string | n/a | Anchor serial. |

## data/KFE-073_capacity_factor.csv
The capacity-factor firming comparison (anchor MV-CX-23).

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `source` | string | n/a | Generation source (baseload fusion; variable renewable low and high). |
| `capacity_factor` | number | - | Capacity factor (0.93, 0.24, 0.35). |
| `nameplate_multiple` | number | - | Nameplate multiple over the firm load (1.2, 4.8, 3.3). |
| `storage_hours` | string | hours | Firming storage (`buffer`, 215, 100). |
| `gate` | string | n/a | Anchor serial. |

## data/KFE-073_maintenance.csv
The staggered-maintenance exposure comparison (anchor MV-CX-24).

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `config` | enum | n/a | `N+1` or `N+2`. |
| `single_fault_exposure_min_yr` | number | min/yr | Annual single-fault exposure during staggered maintenance (10,190; 856). |
| `improvement` | string | n/a | `baseline` or `12x`. |
| `gate` | string | n/a | Anchor serial. |

## inputs/KFE-073_public_anchors.json
The frozen public-canon anchor deck the record verifies against. `require_present` lists values that MUST appear in the
paper. Grouped `reliability`, `placement`, `efficiency`, `waste_heat`, `firming_maintenance`,
`reference_operating_point`, `codes`; each anchor carries `value`, `unit`, and `gate`. The DOI field is the headline v2
DOI.

## figures/KFE-073_figures_index.csv
| Column | Description |
|--------|-------------|
| `figure` | Figure id. |
| `file` | File name(s). |
| `caption` | Caption. |
| `alt` | Alt text. |
| `source_data` | The data file the figure is generated from. |
