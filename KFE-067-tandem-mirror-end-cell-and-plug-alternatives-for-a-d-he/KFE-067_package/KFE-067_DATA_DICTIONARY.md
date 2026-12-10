# Data dictionary, KFE-067

Field definitions for every data file in this package. All values are public-canon anchors, extracted verbatim from the
frozen baseline.

## data/KFE-067_stabilizer.csv
The kinetic-stabilizer scan from the 1D3V electromagnetic hybrid particle-in-cell study (gates AG-CX-03, AG-CX-07).
Drives Figure 1.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `population` | enum | n/a | `energetic` (the 90 keV isotropic kinetic stabilizer) or `cold` (a 3 keV warm fill, the contrast run). |
| `f_s` | number | - | Stabilizer fraction. Energetic runs at 0, 0.15, 0.30, 0.45; cold runs at 0, 0.03, 0.0625, 0.10. |
| `gamma_over_wci` | number | - | Normalised growth rate of the plug anisotropy-driven ion-cyclotron mode. Energetic: 0.0365, 0.0239, 0.0114, suppressed. Cold: flat near 0.0366. |
| `amplification` | number | x | Saturated transverse field-energy amplification E_max/E0 (energetic only): 145, 50, 23, 3. |
| `suppressed` | enum | n/a | `yes` when no clean exponential growth window survives (f_s 0.45; `gamma_over_wci` set to 0.0), else `no`. |
| `gate` | string | n/a | Gate serial. |

## data/KFE-067_mirror_scan.csv
The reduced-order mirror-ratio scan of the 0-D power balance (gate AG-CX-06). Drives Figure 2.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `R_mc` | number | - | Central-cell mirror ratio (2.98 to 7.07). |
| `B_m_T` | number | T | On-axis mirror field at that ratio (11 to 26 T; B_m = R_mc B_c at fixed central-cell field). |
| `Q_E` | number | - | Engineering gain at that ratio; rises monotonically 1.150 to 1.555, knee value 1.318. |
| `expander_area_rel` | number | - | Required expander area, relative, growing nearly linearly (1017 to 2095). |
| `knee` | enum | n/a | `yes` for the design knee (R_mc 4.61, B_m 17 T, Q_E 1.318), else `no`. |
| `f_dir` | number | - | Direct-conversion fraction, held at 0.49 within +/-3% across the scan. |
| `gate` | string | n/a | Gate serial. |

## data/KFE-067_expander.csv
The expander flux-expansion floor (gate AG-CX-11). Drives Figure 3.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `Lambda` | number | x | Throat-area flux expansion (50 to 2500, plus the floor at 1447.04). |
| `q_end_MWm2` | number | MW/m2 | End-wall heat flux from the exact inverse law q_end = (P_ax/A_thr)/Lambda, with P_ax 2.72 GW and A_thr 0.752 m2. |
| `floor` | enum | n/a | `yes` at the design floor Lambda 1447.04x, where q_end reaches the 2.5 MW/m2 limit, else `no`. |
| `gate` | string | n/a | Gate serial. |

## data/KFE-067_magnets.csv
The two-magnet comparison, kept explicitly distinct.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `magnet` | string | n/a | `plug coil`, `on-axis mirror field`, or `breeder centrepost`. |
| `machine` | enum | n/a | `burner` or `breeder`. |
| `field_T` | number | T | Field value: plug coil 26.49, mirror field 17, breeder centrepost 16.84. |
| `role` | string | n/a | The magnet's role, with structural context where public. |
| `gate` | string | n/a | Gate serial. |

## data/KFE-067_levers.csv
The three end-cell levers (Table 1).

| Column | Type | Description |
|--------|------|-------------|
| `lever` | string | The lever (kinetic-stabilizer fraction, mirror ratio, expander flux expansion). |
| `tested_range` | string | The range scanned. |
| `selected_point` | string | The down-selected point. |
| `serial` | string | Gate serial (AG-CX-03, AG-CX-06, AG-CX-11). |

## data/KFE-067_canonical_anchors.csv
The frozen reference anchors and derived design quantities.

| Column | Type | Description |
|--------|------|-------------|
| `machine` | enum | `burner` or `breeder`. |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (e.g. `Q_E`, `gamma/wci`, `R_mc`, `Lambda`, `B_plug`). `-` if none. |
| `value` | string | Frozen public value (ranges kept as written, e.g. `1.318`, `0.0365`, `1447.04`, `26.49`). |
| `unit` | string | Unit as written (`-`, `x`, `T`, `MW/m2`, `GW`, `m2`, `%`). |
| `gate` | string | Gate serial the value resolves to. |

## data/KFE-067_gates.csv  ·  data/KFE-067_gates.json
The public end-cell gate roster. One row per gate.

| Column | Type | Description |
|--------|------|-------------|
| `serial` | string | Gate serial, stable across versions (e.g. `AG-CX-03`, `AG-CX-06`, `AG-CX-11`). `AG` = Aegis / burner; `CX` = cross-cutting serial; `KFE-###` references a companion study. |
| `machine` | enum | `burner`. |
| `layer` | string | Evidence layer / family (`CX`, `structural`). |
| `domain` | string | Physics domain (`microstability`, `power-balance`, `expander`, `magnet`). |
| `title` | string | The gate's question / result, in plain language. |
| `verdict` | enum | `reproduced` (re-run from frozen inputs and matched) or `deferred` (the open refinement or the model-dependent caveat, named openly). |

## inputs/KFE-067_public_anchors.json
The frozen public-canon anchor deck the record verifies against. `require_present` lists values that MUST appear in the
paper. Grouped `kinetic_stabilizer`, `mirror_ratio_optimum`, `expander_floor`, `two_distinct_magnets`,
`frozen_burner_operating_point`, `codes`; each anchor carries `value`, `unit`, and `gate`. The DOI field is the headline
v2 DOI. The on-axis mirror field 17 T, the stabilizer energy 90 keV, the plug density ratio 16 and the end-wall limit
2.5 are too generic for a reliable substring match and are intentionally omitted from `require_present`.

## figures/KFE-067_figures_index.csv
| Column | Description |
|--------|-------------|
| `figure` | Figure id. |
| `file` | File name(s). |
| `caption` | Caption. |
| `alt` | Alt text. |
| `source_data` | The data file the figure is generated from. |
