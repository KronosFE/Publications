# Data dictionary, KFE-070

Field definitions for every data file in this package. All values are public-canon anchors, extracted verbatim from the
frozen baseline.

## data/KFE-070_gates.csv  ·  data/KFE-070_gates.json
The public converter anchor roster. One row per anchor.

| Column | Type | Description |
|--------|------|-------------|
| `serial` | string | Anchor serial, stable across versions (e.g. `BV-10`, `MV-L1-A3`, `MV-CX-04`, `HX-19`). `BV`/`MV` = burner (MetroVolt line); `AG` = Aegis housing; `BR` = materials; `BU` = burner power balance; `SX`/`CX` mark scope-ladder and coupled converter-physics anchors; `L1`/`L2` reduced-order / higher-fidelity. |
| `machine` | enum | `burner`. |
| `domain` | string | Physics domain (`collector-efficiency`, `scope-ladder`, `grid`, `power-electronics`, `materials`, `power-balance`, `experiment`). |
| `title` | string | The anchor's result, in plain language. |
| `verdict` | enum | `reproduced` (re-run from frozen inputs and matched / record-checked) or `deferred` (the open collector-prototype beam bench, named openly). |

## data/KFE-070_canonical_anchors.csv
The frozen converter-physics anchors and the reference operating point.

| Column | Type | Description |
|--------|------|-------------|
| `machine` | enum | `burner`. |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (e.g. `E_bar`, `phi_i`, `eta_dec`, `eta_grid`, `Q_E`, `f_n`, `B_plug`, `E_p`). `-` if none. |
| `value` | string | Frozen public value (signs, ranges and units kept as written, e.g. `428`, `248.7`, `0.70`, `0.687`, `98.85`, `-92`). |
| `unit` | string | Unit as written (`keV`, `kV`, `%`, `-`, `stages`, `kHz`, `points`, `uF`, `mF`, `meV/atom`, `T`, `MeV`). |
| `gate` | string | Anchor serial the value resolves to. |

## data/KFE-070_ladder.csv
The collector efficiency ladder (anchor BV-10). Drives Figure 1.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `N_stages` | number | - | Collector stage count (1, 2, 3, 4, 5, 6, 8, 10, 13, 16). |
| `eta_dec` | number | - | Module collector efficiency; the frozen anchors are 0.70 at three stages and 0.83 at six, saturating toward 0.85. |
| `point` | enum | n/a | `module_anchor` for the frozen N=3 and N=6 points, `graded_lo`/`graded_hi` for the 10-to-13-stage graded band, else `-`. |
| `gate` | string | n/a | Anchor serial. |

## data/KFE-070_scope_ladder.csv
The efficiency scope ladder (anchors BU-SX-01, BU-SX-03, MV-SX-01). Annotates Figure 1.

| Column | Type | Description |
|--------|------|-------------|
| `rung` | string | `plant_anchor`, `model_floor`, `design_value`, `ideal_ceiling`. |
| `eta` | number | The rung value (0.49, 0.56, 0.70, 0.85). |
| `label` | string | Human-readable label for the rung. |
| `gate` | string | Anchor serial. |

## data/KFE-070_spectrum.csv
The end-loss ion spectrum (anchor BV-10). Drives Figure 2.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `E_keV` | number | keV | Ion energy (150 to 700 keV). |
| `g_density` | number | - | End-loss spectral density, peak-normalised; mean 428 keV, 34 percent fractional width. |
| `in_band` | enum | n/a | `yes` within the 253 to 513 keV central-cell escaping-ion band, else `no`. |
| `gate` | string | n/a | Anchor serial. |

## data/KFE-070_grid_path.csv
The HVDC-native grid-path stage comparison (anchors MV-L1-A3, MV-L1-A6, MV-CX-04). Drives Figure 3.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `path` | string | n/a | `direct-DC (DEC)` or `AC (thermal plant)`. |
| `conversion_stages` | string | - | Conversion stages to the bus (3 for direct-DC, 5 to 6 for AC). |
| `single_isolation_stage` | string | n/a | The isolation stage for the direct-DC path (SiC dual-active-bridge). |
| `stage_eff_percent` | string | % | Single-stage efficiency of the dual-active-bridge (98.85). |
| `gross_fraction_percent` | string | % | Gross HVDC-native delivered fraction (54.1). |
| `advantage_points` | string | points | Advantage of the direct path over a solid-state-transformer path (3.0). |
| `gate` | string | n/a | Anchor serial. |

## data/KFE-070_throttle.csv
The throttling sweep (anchor MV-CX-27).

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `load_fraction` | number | - | Plant load fraction (1.00 down to 0.16). |
| `eta_dec` | number | - | Collector efficiency; frozen endpoints 0.700 at full load and 0.687 at 16 percent load. |
| `phi_i_relative` | number | - | Ion decelerating potential relative to full load (shifts about 5 percent across the turndown). |
| `point` | enum | n/a | `full_load`, `sixteen_percent`, else `-`. |
| `gate` | string | n/a | Anchor serial. |

## inputs/KFE-070_public_anchors.json
The frozen public-canon anchor deck the record verifies against. `require_present` lists values that MUST appear in the
paper. Grouped `collector_efficiency`, `space_charge`, `scope_ladder`, `throttling`, `grid_interface`,
`traveling_wave`, `electrode`, `reference_operating_point`, `codes`; each anchor carries `value`, `unit`, and `gate`.
The DOI field is the headline v2 DOI. Generic values (the stage counts, the 34 percent width and the 0.70 design value)
are handled in the body text rather than asserted here.

## figures/KFE-070_figures_index.csv
| Column | Description |
|--------|-------------|
| `figure` | Figure id. |
| `file` | File name(s). |
| `caption` | Caption. |
| `alt` | Alt text. |
| `source_data` | The data file the figure is generated from. |
