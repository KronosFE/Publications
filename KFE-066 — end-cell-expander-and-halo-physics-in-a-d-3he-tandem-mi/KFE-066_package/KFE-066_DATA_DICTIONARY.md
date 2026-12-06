# Data dictionary, KFE-066

Field definitions for every data file in this package. All values are public-canon anchors, extracted verbatim from the
frozen baseline.

## data/KFE-066_gates.csv  ·  data/KFE-066_gates.json
The public end-physics gate roster. One row per gate.

| Column | Type | Description |
|--------|------|-------------|
| `serial` | string | Gate serial, stable across versions (e.g. `AG-CX-01`, `AG-DR-03`, `MV-L1-A2`, `KX-L1-A18-BU`). `AG` = Aegis burner cross-cut serials; `MV` = MetroVolt housing; `KX` = cross-machine; `BU` = burner slice. `CX` / `DR` / `L1` mark the serial family. |
| `machine` | enum | `burner` (a cross-machine field serial is also marked `burner` here for the burner slice). |
| `layer` | string | Serial family / layer (`CX`, `DR`, `L1`). |
| `domain` | string | Physics domain (`sloshing`, `thermal-barrier`, `microstability`, `mirror-ratio`, `mhd`, `expander`, `power-handling`, `fields`, `honest-gate`). |
| `title` | string | The gate's question / result, in plain language. |
| `verdict` | enum | `reproduced` (re-run from frozen inputs and matched) or `deferred` (the single honest gate, the 90 keV D–³He operating point, named openly). |

## data/KFE-066_canonical_anchors.csv
The frozen reference anchors: the operating point and the end-cell, stabilizer, mirror-ratio, expander and power-handling
quantities.

| Column | Type | Description |
|--------|------|-------------|
| `machine` | enum | `burner` or `breeder` (the breeder centrepost is a separate magnet, listed for contrast). |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (e.g. `Q_E`, `R_mc`, `R_vac`, `beta_c`, `K`, `eta_DEC`, `delta_phi`). `-` if none. |
| `value` | string | Frozen public value (kept as written, e.g. `1.318`, `26.49`, `0.38`, `1450`, `0.49`). |
| `unit` | string | Unit as written (`-`, `MW`, `T`, `keV`, `deg`, `T_i`, `%`, `x`, `MW m-2`). |
| `gate` | string | Gate serial the value resolves to. |

## data/KFE-066_sloshing.csv
The sloshing-ion off-midplane confining well (gate AG-CX-01). Schematic axial potential profile.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `z_over_Lm` | number | z/L_m | Axial position in plug scale lengths, from the midplane outward. |
| `potential_over_Ti` | number | T_i | Confining potential in ion temperatures; rises to the twin off-midplane peaks (about +0.38) at z/L_m about 0.24 and dips at the midplane. |
| `kind` | enum | n/a | `peak`, `midplane-min`, `inner`, `rising`, or `tail`. |

## data/KFE-066_stabilizer.csv
The kinetic-stabilizer quench of the end-cell interchange mode (gate AG-CX-03). Drives Figure 1.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `f_s` | number | - | Hot-stabilizer fraction n_h/n, sampled 0 to 0.45. |
| `gamma_over_omega_ci` | number | - | Normalized interchange growth rate; 0.037, 0.024, 0.011, then suppressed (0.0). |
| `sat_amplitude_x` | number | - | Saturated mode amplitude relative to noise; collapses from 145 to 3. |
| `stabilized` | enum | n/a | `yes` at and above f_s 0.30, else `no`. |

## data/KFE-066_mirrorratio.csv
The mirror-ratio optimum and its diamagnetic deepening (gates AG-CX-06, AG-DR-03). Drives Figure 2.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `R_mc` | number | - | Effective mirror ratio, sampled 3.3, 4.61, 6.8. |
| `Q_E` | number | - | Engineering gain at that mirror ratio; 1.18, 1.318, 1.53. |
| `is_knee` | enum | n/a | `yes` at the frozen knee R_mc 4.61, Q_E 1.318, else `no`. |
| `note` | string | n/a | Context, including the diamagnetic deepening from R_vac 3.09 at beta_c 0.55. |

## data/KFE-066_expander.csv
The expander flux-expansion floor q_end = q_thr/K (gate AG-CX-11). Drives Figure 3.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `K` | number | - | Throat-to-end area flux expansion B_thr/B_end, sampled 800 to 2500. |
| `q_end_MWm2` | number | MW m-2 | End-wall heat flux; falls inversely with K, reaching the 2.5 MW m-2 limit at K ~ 1450. |
| `is_floor` | enum | n/a | `yes` at the design floor K 1450, else `no`. |

## data/KFE-066_power_channels.csv
The design-point end-loss power channels at the working flux (gates MV-L1-A2, BU-L1-A10, AG-CX-11). Drives Table 1.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `channel` | string | n/a | Power channel (total thermal, first wall, expander/end region, direct-conversion efficiency, halo). |
| `value` | string | n/a | Power in MW or the efficiency fraction (expander ~816 MW; first wall ~2780 MW; total ~3596 MW; eta_DEC 0.49). |
| `unit` | string | n/a | `MW` or `-`. |
| `kind` | enum | n/a | `total`, `first-wall`, `expander`, `recovery`, or `halo`. |
| `note` | string | n/a | Context. |

## data/KFE-066_controllers.csv
The four real-time end controllers that close the expander, direct-converter and halo loops. Drives Table 2.

| Column | Type | Description |
|--------|------|-------------|
| `controller` | string | The controller (expander-region, direct-converter collector optimizer, halo-scraper, end-loss-ion recovery optimizer). |
| `function` | string | What it holds or optimizes. |
| `serial` | string | Control-function serial (KFE-CF-BU-011 through 014). |

## data/KFE-066_benchmark.csv
The mirror experimental record (qualitative). Drives Table 3.

| Column | Type | Description |
|--------|------|-------------|
| `device` | string | The device (WHAM, the gas-dynamic trap, TMX-U, the venetian-blind converter, and the Kronos burner). |
| `demonstrated` | string | What that device demonstrated. |
| `relevance` | string | Its relevance to the Kronos ends. |

## inputs/KFE-066_public_anchors.json
The frozen public-canon anchor deck the record verifies against. `require_present` lists values that MUST appear in the
paper. Grouped `operating_point`, `sloshing`, `thermal_barrier`, `kinetic_stabilizer`, `mirror_ratio`, `expander`,
`end_loss`, `codes`; each anchor carries `value`, `unit`, and `gate`. The DOI field is the headline v2 DOI and
`supersedes` the v1 concept DOI. The mirror-throat field 17 T is too generic for a substring match and is intentionally
omitted from `require_present`.

## figures/KFE-066_figures_index.csv
| Column | Description |
|--------|-------------|
| `figure` | Figure id. |
| `file` | File name(s). |
| `caption` | Caption. |
| `alt` | Alt text. |
| `source_data` | The data file the figure is generated from. |
