# Data dictionary, KFE-028

Field definitions for every data file in this package. All values are public-canon anchors, extracted verbatim from the
frozen baseline.

## data/KFE-028_gates.csv  ·  data/KFE-028_gates.json
The public qualification gate roster for the plug-coil study. One row per gate.

| Column | Type | Description |
|--------|------|-------------|
| `serial` | string | Gate serial, stable across versions (e.g. `BU-L1-A2`). `BU` = burner level-1 design; `AG` = burner cross-cut (Aegis line); `P3` = structural-FEA program; `SC` = superconductor / conductor basis; `KX` = KODEX reduced-order twin; `HX` = cross-check / hardening; `BV` = burner verification (overfield). |
| `machine` | enum | `burner`. |
| `layer` | string | Evidence layer: `L1` analytic / reduced-order · `L2` high-fidelity finite element. |
| `domain` | string | Engineering domain (`structural`, `conductor`, `magnet`, `quench`). |
| `title` | string | The gate's question / result, in plain language. |
| `verdict` | enum | `reproduced` (re-run from frozen inputs and matched) or `deferred` (a confirming item named openly, not yet a completed production number). |

## data/KFE-028_structural_loads.csv
The magnetic loads and the thick-wall Lame sizing at the three reference fields (gate BU-L1-A2). Drives Figure 1.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `field_T` | number | T | Peak field: 17 (throat), 26.49 (plug), 30 (program). |
| `p_mag_MPa` | number | MPa | Maxwell magnetic pressure B^2/2mu0 (115, 279, 358). |
| `t_req_m` | number | m | Thick-wall Lame required overwrap at a 0.85 m bore (0.16, 0.48, 0.71). |
| `label` | string | n/a | Human-readable label. |
| `note` | string | n/a | Context, including the 667 MPa allowable and the 440 MPa reconciling FE peak (0.66 utilization). |

## data/KFE-028_conductor_margin.csv
The conductor hoop and REBCO strain margin closure (gates AG-CX-26 -> P3-FEA-10). Drives Figure 2.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `stage` | string | n/a | `thin-wall screen`, `real-CAD FE`, `graded preload`, or `feasibility`. |
| `quantity` | string | n/a | The quantity (conductor hoop, REBCO strain, or the reference line). |
| `margin_x` | number | x | Margin factor (0.86, 1.34, 2.85, 3.54, 1.00). |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context, including the 814 MPa thin-wall hoop stress and the 700 MPa reinforced allowable. |

## data/KFE-028_quench_miits.csv
The adiabatic hot-spot (MIITs) detect-and-dump operating points and the material limit (gate HX-10). Drives Figure 3.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `point` | string | n/a | `dump at 100`, `dump at 200`, or `material limit`. |
| `J_stab_A_mm2` | string | A/mm^2 | Stabilizer current density (100, 200; `-` for the material limit). |
| `detect_dump_s` | string | s | Detect-and-dump time (4.0, 1.9; `-` for the material limit). |
| `load_integral_A2_s_m4` | number | A^2 s m^-4 | Load integral (4.0e16, 7.6e16; material limit 1.5e17 to 150 K). |
| `note` | string | n/a | Context. |

## data/KFE-028_loadlines.csv
The temperature-margin load lines for the two distinct magnets (gate KX-L1-A15).

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `magnet` | enum | n/a | `burner plug` or `breeder centrepost`. |
| `field_T` | number | T | Peak field (26.49 plug, 16.84 centrepost). |
| `load_fraction` | number | I_op/I_c | Operating load fraction (0.43 plug, 0.27 centrepost). |
| `temperature_margin_dT_K` | number | K | Current-sharing temperature margin (37.1 plug, 49.5 centrepost). |
| `note` | string | n/a | Context (each modelled on its own critical surface). |

## data/KFE-028_canonical_anchors.csv
| Column | Type | Description |
|--------|------|-------------|
| `machine` | enum | `burner` or `breeder` (the centrepost rows, kept distinct). |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (e.g. `p_mag`, `sigma_allow`, `eta_cond`, `Gamma_150`, `dT_plug`). `-` if none. |
| `value` | string | Frozen public value (ranges and signs kept as written, e.g. `2.85`, `1.5e17`). |
| `unit` | string | Unit as written (`T`, `MPa`, `m`, `MA/m`, `A`, `K`, `A^2 s m^-4`, `x` for a factor, `I_op/I_c`). `-` if dimensionless. |
| `gate` | string | Gate serial the value resolves to. |

## inputs/KFE-028_public_anchors.json
The frozen public-canon anchor deck the record verifies against. `require_present` lists values that MUST appear in the
paper. Grouped `plug_coil`, `conductor`, `quench_protection`, `load_lines`, `gates_summary`, `deferred_strengthening`,
`burner_operating_point`, `benchmarks_public`; each anchor carries `value`, `unit`, and `gate`. The DOI field is the
headline v2 DOI.

## figures/KFE-028_figures_index.csv
| Column | Description |
|--------|-------------|
| `figure` | Figure id. |
| `file` | File name(s). |
| `caption` | Caption. |
| `alt` | Alt text. |
| `source_data` | The data file the figure is generated from. |
