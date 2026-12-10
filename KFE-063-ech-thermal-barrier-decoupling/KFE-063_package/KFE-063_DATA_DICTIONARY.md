# Data dictionary, KFE-063

Field definitions for every data file in this package. All values are public-canon anchors, extracted verbatim from the
frozen baseline.

## data/KFE-063_gates.csv  ·  data/KFE-063_gates.json
The public thermal-barrier plug gate roster. One row per gate.

| Column | Type | Description |
|--------|------|-------------|
| `serial` | string | Gate serial, stable across versions (e.g. `KX-L1-A13-BU`, `BU-L1-A1`, `BU-L2-A5`). `BU` = burner; `KX` = cross-machine; `L1` reduced-order, `L2` higher-fidelity kinetic cross-check, `SX` cross-cutting serial. A `-BU` suffix marks the burner slice. |
| `machine` | enum | `burner` or `cross` (a cross-machine result). |
| `layer` | string | Evidence layer / family (`L1`, `L2`). |
| `domain` | string | Physics domain (`thermal-barrier`, `power-balance`, `confinement`, `decoupling`, `sloshing`, `recirculating-power`, `verification`, `microstability`, `engineering-gain`, `retirement`). |
| `title` | string | The gate's question / result, in plain language. |
| `verdict` | enum | `reproduced` (re-run from frozen inputs and matched) or `deferred` (the aggressive-limit gain, the carried microstability, or the retirement experiment, named openly). |

## data/KFE-063_canonical_anchors.csv
The frozen reference anchors: the thermal-barrier cut and the power-balance quantities.

| Column | Type | Description |
|--------|------|-------------|
| `machine` | enum | `burner`. |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (e.g. `Q_E`, `phi_i`, `e phi_i / T_i`, `tau_p`, `P_ECH_cc`, `eta_DEC`). `-` if none. |
| `value` | string | Frozen public value (signs, exponents and ranges kept as written, e.g. `248.75`, `167.9`, `1092.5`, `2.764`). |
| `unit` | string | Unit as written (`-`, `MW`, `keV`, `T`, `s`, `deg`, `%`). |
| `gate` | string | Gate serial the value resolves to. |

## data/KFE-063_potential_cut.csv
The confining-potential gate cut (gate KX-L1-A13-BU). Drives Figure 1.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `case` | string | n/a | `barrier-less coupling` or `thermal-barrier decoupling`. |
| `phi_i_keV` | number | keV | Ion-confining potential (248.75 barrier-less, 167.9 with the barrier). |
| `kind` | enum | n/a | `before` or `after`. |
| `note` | string | n/a | What sets the potential in each case. |

## data/KFE-063_levers.csv
The lever decomposition of the cut (gate KX-L1-A13-BU). The ion temperature is the dominant lever.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `lever` | string | n/a | `ion temperature T_i` (dominant) or `other levers (each)`. |
| `buying_power_keV` | number | keV | Contribution to the potential cut (T_i about 111; every other lever 14 or less individually). |
| `kind` | enum | n/a | `dominant` or `bounded`. |
| `note` | string | n/a | Context. |

## data/KFE-063_pastukhov.csv
The Pastukhov ion-confinement enhancement (gate BU-L1-A1). Drives Figure 2.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `u` | number | - | Normalised confining potential u = e phi_i / T_i, sampled 0.25 to 4.0 plus the operating point. |
| `enhancement_u_exp_u` | number | - | The enhancement factor u e^u (n tau_p / (n tau)_ii, up to the geometric factor); about 43.8 at u 2.764. |
| `operating` | enum | n/a | `yes` at the operating point u 2.764, else `no`. |

## data/KFE-063_barrier_depth.csv
The barrier-depth decoupling condition e phi_b/T_e = ln(n_c/n_b) (gate KX-L1-A13-BU). Drives Figure 3.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `n_c_over_n_b` | number | - | Barrier density ratio, central cell to barrier bottom (1 to 10). |
| `e_phi_b_over_T_e` | number | - | Required barrier depth ln(n_c/n_b); about 1.1 at a ratio of 3. |
| `operating` | enum | n/a | `yes` at the representative depression n_c/n_b = 3, else `no`. |

## data/KFE-063_power_channels.csv
The design-point power channels and the recirculating heat the barrier removes (gates BU-L1-A1, KX-L1-A13-BU). Drives
Table 1.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `channel` | string | n/a | Power channel (fusion power, synchrotron, bremsstrahlung, neutron, central-cell ECH). |
| `power_MW` | number | MW | Power in that channel (central-cell ECH 1092.5, removed by the barrier). |
| `kind` | enum | n/a | `source`, `internal-sink`, or `removed`. |
| `note` | string | n/a | Context. |

## data/KFE-063_qe_uplift.csv
The engineering-gain endpoints (gates BU-L1-A1, KX-L1-A13-BU).

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `stage` | string | n/a | `design point (no barrier)` or `fully realised barrier (model limit)`. |
| `Q_E` | string | - | Engineering gain (1.318 at the design point; 3 to 5 in the fully realised limit). |
| `basis` | string | n/a | The basis and the honest-gate caveat. |

## data/KFE-063_benchmark.csv
The thermal-barrier experimental record (qualitative). Drives Table 2.

| Column | Type | Description |
|--------|------|-------------|
| `device` | string | The device (TMX-U, GAMMA-10, GDT, WHAM, and the Kronos burner). |
| `demonstrated` | string | What that device demonstrated. |
| `relevance` | string | Its relevance to the Kronos plug gate. |

## inputs/KFE-063_public_anchors.json
The frozen public-canon anchor deck the record verifies against. `require_present` lists values that MUST appear in the
paper. Grouped `thermal_barrier`, `reference_power_balance`, `microstability`, `codes`; each anchor carries `value`,
`unit`, and `gate`. The DOI field is the headline v2 DOI and `supersedes` the v1 concept DOI. The plug density ratio and
the mirror-throat field 17 T are too generic for a substring match and are intentionally omitted from `require_present`.

## figures/KFE-063_figures_index.csv
| Column | Description |
|--------|-------------|
| `figure` | Figure id. |
| `file` | File name(s). |
| `caption` | Caption. |
| `alt` | Alt text. |
| `source_data` | The data file the figure is generated from. |
