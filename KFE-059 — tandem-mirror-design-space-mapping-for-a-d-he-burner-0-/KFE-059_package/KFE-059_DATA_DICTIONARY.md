# Data dictionary, KFE-059

Field definitions for every data file in this package. All values are public-canon anchors, extracted verbatim from the
frozen baseline.

## data/KFE-059_gates.csv  ·  data/KFE-059_gates.json
The public tandem-mirror burner gate roster. One row per gate.

| Column | Type | Description |
|--------|------|-------------|
| `serial` | string | Gate serial, stable across versions (e.g. `BU-L1-A1`, `BU-L2-A2`, `HX-05`). `BU` = burner; `AG` = Aegis housing; `KX` = cross-machine; `HX` = sensitivity; `L1` reduced-order 0-D, `L2` higher-fidelity kinetic cross-check, `SX` cross-cutting serial. A suffix (e.g. `KX-L1-A5-BU`) marks a machine slice. |
| `machine` | enum | `burner` or `cross` (a cross-machine result). |
| `layer` | string | Evidence layer / family (`L1`, `L2`, `SX`). |
| `domain` | string | Physics domain (`power-balance`, `design-space`, `uncertainty`, `sensitivity`, `direct-conversion`, `power-class`, `benchmark`, `microstability`, `kinetics`, `equilibrium`). |
| `title` | string | The gate's question / result, in plain language. |
| `verdict` | enum | `reproduced` (re-run from frozen inputs and matched) or `deferred` (the open experimental checkpoint or a secondary caveat, named openly). |

## data/KFE-059_canonical_anchors.csv
The frozen reference power-balance anchors and the derived design-space quantities.

| Column | Type | Description |
|--------|------|-------------|
| `machine` | enum | `burner`. |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (e.g. `Q_E`, `P_fus`, `phi_i`, `e phi_i / T_i`, `tau_p`, `eta_DEC`). `-` if none. |
| `value` | string | Frozen public value (signs, exponents and ranges kept as written, e.g. `1.318`, `4298.5`, `2.764`, `850.0`). |
| `unit` | string | Unit as written (`-`, `MW`, `MWe`, `keV`, `MeV`, `T`, `s`, `deg`, `%`). |
| `gate` | string | Gate serial the value resolves to. |

## data/KFE-059_database.csv
The 25-point net-gain database: engineering gain Q_E at each node of the density-temperature grid (gate BU-L2-A2).
Drives Figure 1 and Table 2.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `n_e_1e20_m3` | number | 1e20 /m3 | Central-cell electron density (2.2, 2.4, 2.6, 2.8, 3.0). |
| `T_i_keV` | number | keV | Central-cell ion temperature (80, 85, 90, 95, 100). |
| `Q_E` | number | - | Engineering gain at that node; all 25 values exceed unity, over 1.107 to 1.414. |
| `feasible` | enum | n/a | `yes` for every node (all 25 are feasible). |
| `design_point` | enum | n/a | `yes` for the reference design point (2.6, 90 keV, Q_E 1.318), else `no`. |
| `ridge` | enum | n/a | `yes` for the 85 keV ion-temperature gain ridge column, else `no`. |
| `gate` | string | n/a | Gate serial. |

## data/KFE-059_sensitivity.csv
The Saltelli-Sobol global-sensitivity indices for the engineering gain (gate HX-05). Drives Figure 2.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `driver` | string | n/a | The input variable (`plug density ratio n_plug/n_c`, `central-cell beta`). |
| `index_type` | string | n/a | `S1 (first-order)` or `ST (total-order)`. |
| `value` | number | - | The sensitivity index (plug ratio S1 0.41; central-cell beta S_T 0.87). |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Physical reading. |

## data/KFE-059_dec_ladder.csv
The direct-energy-conversion efficiency ladder and the net-gain crossover (gates BU-L1-A10, BU-SX-01/03). Drives
Figure 3.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `label` | string | n/a | The rung (`frozen conservative anchor`, `net-gain break-even`, `engineering floor`, `Moir-Barr design value`, `ideal proton-only ceiling`). |
| `eta_DEC` | number | - | Direct-conversion efficiency (0.49, 0.52, 0.56, 0.70, 0.85). |
| `kind` | enum | n/a | `anchor`, `threshold`, `floor`, `design`, `ceiling`. |
| `gate` | string | n/a | Gate serial. |
| `note` | string | n/a | Context. |

## data/KFE-059_scaling.csv
The two-housing power-class scaling (gates AG-L1-A1, BU-L1-A1). One physics, two housings.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `housing` | string | n/a | `Aegis (forward-base)` or `reference (data-centre class)`. |
| `length_m` | number | m | Central-cell length (55 or 440). |
| `P_fus_MW` | number | MW | Fusion power. |
| `P_out_MWe` | number | MWe | Gross electric output. |
| `P_in_MWe` | number | MWe | Recirculated electric input. |
| `P_net_MWe` | number | MWe | Net electric power (output minus input). |
| `Q_E` | number | - | Engineering gain (1.309 at 55 m, 1.318 at 440 m). |
| `recirc` | number | - | Recirculation fraction P_in/P_out (about 0.76, nearly length-invariant). |
| `gate` | string | n/a | Gate serial. |

## data/KFE-059_wham.csv
The WHAM benchmark of the Kronos mirror model (gate BU-L2-A3). Measured/derived versus modelled.

| Column | Type | Description |
|--------|------|-------------|
| `quantity` | string | The benchmarked quantity (central field, vacuum mirror ratio, normalised potential, D-D neutron rate, regime, confinement time, and the plugged burner design point). |
| `wham_measured_derived` | string | WHAM measured or derived value. |
| `kronos_model` | string | Kronos model value. |
| `agreement` | string | Agreement statement; the absolute confinement disagrees only in the unplugged regime, where the closure is out of its validity domain and errs conservatively. |
| `gate` | string | Gate serial. |
| `note` | string | Context. |

## inputs/KFE-059_public_anchors.json
The frozen public-canon anchor deck the record verifies against. `require_present` lists values that MUST appear in the
paper. Grouped `reference_power_balance`, `net_gain_database`, `sensitivity`, `dec_ladder`, `power_class_scaling`,
`wham_benchmark`, `codes`; each anchor carries `value`, `unit`, and `gate`. The DOI field is the headline v2 DOI. The
plug density ratio 16 and the mirror-throat field 17 T are too generic for a substring match and are intentionally
omitted from `require_present`.

## figures/KFE-059_figures_index.csv
| Column | Description |
|--------|-------------|
| `figure` | Figure id. |
| `file` | File name(s). |
| `caption` | Caption. |
| `alt` | Alt text. |
| `source_data` | The data file the figure is generated from. |
