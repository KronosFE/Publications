# Data dictionary, KFE-068

Field definitions for every data file in this package. All values are public-canon anchors, extracted verbatim from the
frozen baseline.

## data/KFE-068_gates.csv  ·  data/KFE-068_gates.json
The public tandem-mirror burner gate roster. One row per gate.

| Column | Type | Description |
|--------|------|-------------|
| `serial` | string | Gate serial, stable across versions (e.g. `BU-L1-A1`, `AG-DR-01`, `HX-05`). `BU` = burner; `AG` = Aegis / design-review; `KX` = cross-machine; `HX` = sensitivity; `ENV` = neutronics; `L1` reduced-order 0-D, `L2` higher-fidelity kinetic cross-check, `SX`/`DR` cross-cutting and design-review serials. A suffix (e.g. `KX-L1-A3-BU`) marks a machine slice. |
| `machine` | enum | `burner` or `cross` (a cross-machine result). |
| `layer` | string | Evidence layer / family (`L1`, `L2`, `SX`). |
| `domain` | string | Physics domain (`power-balance`, `radiation`, `synchrotron`, `design-space`, `uncertainty`, `sensitivity`, `direct-conversion`, `power-class`, `thermal-barrier`, `neutronics`, `benchmark`, `first-wall`, `equilibrium`). |
| `title` | string | The gate's question / result, in plain language. |
| `verdict` | enum | `reproduced` (re-run from frozen inputs and matched) or `deferred` (the carried-open experimental checkpoint or a secondary caveat, named openly). |

## data/KFE-068_canonical_anchors.csv
The frozen reference power-balance anchors and the derived quantities.

| Column | Type | Description |
|--------|------|-------------|
| `machine` | enum | `burner`. |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (e.g. `Q_E`, `P_fus`, `phi_i`, `e phi_i / T_i`, `tau_p`, `eta_DEC`, `f_rec`). `-` if none. |
| `value` | string | Frozen public value (signs, exponents and ranges kept as written, e.g. `1.318`, `4298.5`, `2.764`, `850.0`, `0.759`). |
| `unit` | string | Unit as written (`-`, `MW`, `MWe`, `keV`, `MeV`, `T`, `s`, `%`). |
| `gate` | string | Gate serial the value resolves to. |

## data/KFE-068_branches.csv
Fusion power by reaction branch at the frozen design point (gate ENV-A4-BU, BU-L1-A1). The branches sum to P_fus exactly.

| Column | Type | Description |
|--------|------|-------------|
| `branch` | string | The reaction branch (D–³He charged, D-D neutron, D-D proton, D-T self-burn, total). |
| `power_MW` | number | Branch power in MW; the four branches sum to 4298.5. |
| `role` | string | Direct-convertible charged, or neutron budget (count- or power-dominant). |
| `gate` | string | Gate serial. |

## data/KFE-068_ledger.csv
The recirculation-resolved power ledger (gate BU-L1-A1). Drives Figure 1.

| Column | Type | Description |
|--------|------|-------------|
| `panel` | enum | `plasma` (power balance in MW) or `plant` (electrical ledger in MWe). |
| `term` | string | The ledger term (fusion power, charged power, neutron power, bremsstrahlung, synchrotron, radiated fraction; gross output, recirculated drive, net export, recirculating fraction, engineering gain). |
| `value` | number | Value as written. |
| `unit` | string | `MW`, `MWe`, or `-`. |
| `note` | string | Short definition. |
| `gate` | string | Gate serial. |

## data/KFE-068_synchrotron.csv
The synchrotron model-form sweep (gate AG-DR-01). Drives Figure 2.

| Column | Type | Description |
|--------|------|-------------|
| `model` | string | The radiative-transfer closure (optically thin, AFJ reflective cavity, Trubnikov reflective). |
| `P_syn_MW` | number | Synchrotron power in MW under that closure (66676.7 thin, 1803.0 AFJ, 918.6 Trubnikov). |
| `Q_E` | number | Engineering gain under that closure (0.39, 1.32, 4.56); every plasma parameter held fixed. |
| `status` | string | Role (unshielded bound, canonical operating point, optimistic upper reference). |
| `gate` | string | Gate serial. |

## data/KFE-068_reflectivity.csv
The first-wall reflectivity requirement (gate AG-DR-01).

| Column | Type | Description |
|--------|------|-------------|
| `R_wall` | string | First-wall reflectivity (0.00 optically-thin anchor, 0.83 net-gain threshold, `AFJ` reflective-cavity anchor). |
| `Q_E` | number | Engineering gain at that reflectivity. |
| `regime` | string | Context. |
| `gate` | string | Gate serial. |

## data/KFE-068_tesens.csv
Temperature self-consistency at the maximum-Q_E operating point (gate KX-L1-A3-BU).

| Column | Type | Description |
|--------|------|-------------|
| `T_e_keV` | number | Central electron temperature; the self-consistent optimum is 89.72. |
| `Q_E` | number | Engineering gain (1.158 cooler, 1.318 optimum, 0.887 hotter). |
| `f_rad` | number | Radiated fraction (0.447 to 0.778 across +/-10 percent). |
| `note` | string | Context. |
| `gate` | string | Gate serial. |

## data/KFE-068_uq.csv
Closure of the engineering gain across independent uncertainty studies.

| Column | Type | Description |
|--------|------|-------------|
| `study` | string | The study (design point, design-space scan, global UQ, Sobol driver, net-power UQ). |
| `result` | string | The reported result. |
| `source` | string | Gate serial. |

## data/KFE-068_sensitivity.csv
The Saltelli-Sobol global-sensitivity indices for the engineering gain (gate HX-05). Drives Figure 3.

| Column | Type | Description |
|--------|------|-------------|
| `driver` | string | The input variable (plug density ratio, central-cell beta). |
| `index_type` | string | `S1 (first-order)` or `ST (total-order)`. |
| `value` | number | The sensitivity index (plug ratio S1 0.41; central-cell beta S_T 0.87). |
| `gate` | string | Gate serial. |
| `note` | string | Physical reading. |

## data/KFE-068_dec_ladder.csv
The direct-energy-conversion efficiency ladder (gate BU-SX-01).

| Column | Type | Description |
|--------|------|-------------|
| `label` | string | The rung (frozen conservative anchor, engineering floor, Moir-Barr design value, ideal proton-only ceiling). |
| `eta_DEC` | number | Direct-conversion efficiency (0.49, 0.56, 0.70, 0.85). |
| `kind` | enum | `anchor`, `floor`, `design`, `ceiling`. |
| `gate` | string | Gate serial. |
| `note` | string | Context. |

## data/KFE-068_mirror.csv
The mirror-ratio knee (gate AG-CX-06).

| Column | Type | Description |
|--------|------|-------------|
| `R_mc` | number | Effective mirror ratio (3.3, 4.61, 6.8). |
| `Q_E` | number | Engineering gain (1.18 to 1.53); the canonical 4.61 sits at the knee. |
| `note` | string | Context. |
| `gate` | string | Gate serial. |

## data/KFE-068_wham.csv
The WHAM benchmark of the Kronos mirror model (gate BU-L2-A3). Measured/derived versus modelled.

| Column | Type | Description |
|--------|------|-------------|
| `quantity` | string | The benchmarked quantity (central field, vacuum mirror ratio, normalised potential, D-D neutron rate, regime, and the plugged burner design point). |
| `wham_measured_derived` | string | WHAM measured or derived value. |
| `kronos_model` | string | Kronos model value. |
| `agreement` | string | Agreement statement; the absolute confinement disagrees only in the unplugged regime, where the closure is out of its validity domain and errs conservatively. |
| `gate` | string | Gate serial. |
| `note` | string | Context. |

## inputs/KFE-068_public_anchors.json
The frozen public-canon anchor deck the record verifies against. `require_present` lists values that MUST appear in the
paper. Grouped `reference_power_balance`, `radiation_and_synchrotron`, `uncertainty`, `dec_ladder`, `wham_benchmark`,
`codes`; each anchor carries `value`, `unit`, and `gate`. The DOI field is the headline v2 DOI. The plug density ratio
16, its net-gain floor 14 and the mirror-throat field 17 T are too generic for a substring match and are intentionally
omitted from `require_present`.

## figures/KFE-068_figures_index.csv
| Column | Description |
|--------|-------------|
| `figure` | Figure id. |
| `file` | File name(s). |
| `caption` | Caption. |
| `alt` | Alt text. |
| `source_data` | The data file the figure is generated from. |
