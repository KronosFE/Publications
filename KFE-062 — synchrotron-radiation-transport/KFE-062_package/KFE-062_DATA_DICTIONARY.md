# Data dictionary, KFE-062

Field definitions for every data file in this package. All values are public-canon anchors, extracted verbatim from the
frozen baseline.

## data/KFE-062_gates.csv  ·  data/KFE-062_gates.json
The public burner radiation-transport gate roster. One row per gate.

| Column | Type | Description |
|--------|------|-------------|
| `serial` | string | Gate serial, stable across versions (e.g. `KX-L1-A3-BU`, `KX-L1-A3`, `AG-DR-01`). `KX` = cross-machine radiation family; `AG` = Aegis housing design requirement; a `-BU` suffix marks the burner slice. |
| `machine` | enum | `burner` or `breeder`. |
| `layer` | string | Evidence layer / family (`L1` reduced-order 0-D, `DR` design requirement). |
| `domain` | string | Physics domain (`radiation-transport`, `power-balance`, `operating-point`, `verification`, `size-scaling`, `radiation`, `wall-requirement`, `model-limit`). |
| `title` | string | The gate's question / result, in plain language. |
| `verdict` | enum | `reproduced` (re-run from frozen inputs and matched) or `deferred` (the open wall requirement or a model limit, named openly). |

## data/KFE-062_canonical_anchors.csv
The frozen reference design-point anchors and the breeder-contrast values.

| Column | Type | Description |
|--------|------|-------------|
| `machine` | enum | `burner` or `breeder`. |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (e.g. `Q_E`, `P_fus`, `T_e*`, `f_rad`, `phi_i`, `eta_DEC`). |
| `value` | string | Frozen public value (kept as written, e.g. `1.318`, `4298.5`, `89.72`, `2546.14`). |
| `unit` | string | Unit as written (`-`, `MW`, `keV`, `MeV`, `MPa`, `m3`, `GJ`, `T`, `%`). |
| `gate` | string | Gate serial the value resolves to. |

## data/KFE-062_sync_models.csv
The radiated-power budget and the three synchrotron closures (gate KX-L1-A3-BU). Drives Figure 2 and the budget table.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `term_model` | string | n/a | The term or closure (`bremsstrahlung`, `bremsstrahlung_xie`, `synchrotron_optically_thin`, `synchrotron_trubnikov`, `synchrotron_afj`, `total_radiated`). |
| `basis` | string | n/a | Physical basis of the value. |
| `power_MW` | number | MW | Power (bremsstrahlung 743.10; Xie 760.21; optically thin 66677; Trubnikov 918.59; AFJ used 1803.04; total radiated 2546.14). |
| `admissible` | enum | n/a | `yes` or `no` (the optically-thin estimate is physically inadmissible for this optically-thick plasma). |
| `gate` | string | n/a | Gate serial. |

## data/KFE-062_maxqe.csv
The maximum-Q_E electron-temperature sensitivity (gate KX-L1-A3-BU). Drives Figure 1 and the sensitivity table.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `point` | string | n/a | `minus_10pct`, `design`, or `plus_10pct`. |
| `T_e_keV` | number | keV | Electron temperature (80.75, 89.72 design, 98.69). |
| `Q_E` | number | - | Engineering gain at that temperature (1.158, 1.318 peak, 0.887); both flanks lie below the peak, verifying the interior maximum. |
| `f_rad` | number | - | Radiated fraction across the window (0.447, 0.592, 0.778). |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context. |

## data/KFE-062_optical_depth.csv
The harmonic optical depth across the central cell (gate KX-L1-A3-BU). Underlies the reabsorption cutoff.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `harmonic_n` | number | - | Cyclotron harmonic number (1 to 20). |
| `tau_n` | number | - | Optical depth of that harmonic; falls steeply with harmonic number and crosses unity at the effective cutoff n* near 10.4. |
| `regime` | enum | n/a | `thick` (optically thick, reabsorbed) below the cutoff; `thin` (escapes) above it. |
| `gate` | string | n/a | Gate serial. |

## data/KFE-062_size_scaling.csv
The analytic size scaling of the reabsorption (gate KX-L1-A3-BU). The cutoff grows as size to the one-third power, so the
loss fraction falls as size to the minus one-third.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `a_norm` | number | - | Central-cell transverse size, normalised to the design size (1.0). |
| `nstar` | number | - | Harmonic cutoff n* scaling as the one-third power of size, anchored at 10.4 for the design size. |
| `sync_loss_fraction` | number | - | Synchrotron loss as a fraction of fusion power, scaling as size to the minus one-third, anchored at 0.42 for the design size (the finite-mirror end factor is applied upstream and noted in the paper, not in this column). |
| `gate` | string | n/a | Gate serial. |

## data/KFE-062_reflectivity.csv
The wall-reflectivity gate (gate AG-DR-01). Drives Figure 3. The reabsorbed loss scales as the square root of (1 minus
R_wall).

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `R_wall` | number | - | First-wall power reflectivity (0.70 to 0.95; the design wall is about 0.91). |
| `P_sync_MW` | number | MW | Reabsorbed synchrotron loss at that reflectivity (design 1803.04; 0.90 returns 1904; the floor 0.83 is the net-breakeven crossover). |
| `kind` | enum | n/a | `design`, `floor`, or `sweep`. |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context. |

## data/KFE-062_breeder_burner.csv
The breeder-burner radiation contrast (gates KX-L1-A3 and KX-L1-A3-BU). Drives Figure 6 in the paper.

| Column | Type | Description |
|--------|------|-------------|
| `machine` | string | `breeder (Hyperion)` or `burner (Aegis)`. |
| `product_line` | enum | `breeder` or `burner`. |
| `T_e_keV_regime` | string | Electron-temperature regime (breeder 10 to 20 keV, burner about 90 keV). |
| `synchrotron_frac_pct` | number | Synchrotron loss as a percentage of fusion power (breeder 1.8, burner 42). |
| `brems_frac_pct` | number | Bremsstrahlung as a percentage of fusion power (breeder 3.7, burner 17.3). |
| `P_fus_MW` | number | Fusion power (breeder 85.04, burner 4298.5). |
| `gate` | string | Gate serial. |
| `note` | string | Context, including the function-first product framing. |

## inputs/KFE-062_public_anchors.json
The frozen public-canon anchor deck the record verifies against. `require_present` lists values that MUST appear in the
paper. Grouped `reference_power_balance`, `radiated_budget`, `synchrotron_closures`, `transport`, `maxqe_sensitivity`,
`wall_reflectivity`, `breeder_burner_contrast`, `codes`; each anchor carries `value`, `unit`, and `gate`. The DOI field
is the headline v2 DOI. Generic single values such as the ion temperature 90 keV and the critical beta 0.55 are too
generic for a substring match and are intentionally omitted from `require_present`.

## figures/KFE-062_figures_index.csv
| Column | Description |
|--------|-------------|
| `figure` | Figure id. |
| `file` | File name(s). |
| `caption` | Caption. |
| `alt` | Alt text. |
| `source_data` | The data file the figure is generated from. |
