# Data dictionary, KFE-101

Field definitions for every data file in this package. All values are public-canon anchors, extracted verbatim from the
frozen baseline.

## data/KFE-101_gates.csv  ·  data/KFE-101_gates.json
The public acceptance / resource roster. One row per criterion / result.

| Column | Type | Description |
|--------|------|-------------|
| `serial` | string | Anchor serial, stable across versions (e.g. `KX-L1-A18-BU`, `KX-L1-A22`, `BR-SX-08`, `BU-L1-A1`, `KX-L1-A5-BU`, `BR-SX-06`, `KX-L3-A1`, `KX-L3-A2`, `BU-QX-01`, `BU-QX-02`). `BU`/`BR` = burner / breeder-side subsystem; `KX-L3` = cross-machine level-3 (frontier / resource); `KX-L1` = cross-machine reduced-order. |
| `machine` | enum | `burner` (anchors posed at the D-3He tandem-mirror burner) or `cross` (quantum-resource anchors). |
| `domain` | string | Topic (`sensing-demonstrated`, `metrology-scaling`, `entanglement-knee`, `burn-operating-point`, `fuel-budget`, `uncertainty`, `resource-boundary`, `ftqc-anchor`, `sensing-gate`, `solver-gate`, `sensor-engineering`, `readiness`). |
| `title` | string | The criterion / result, in plain language. |
| `verdict` | enum | `reproduced` (demonstrated on frozen inputs), `derived` (derived on a demonstrated envelope), or `deferred` (an acceptance-gated target or schedule with a named retirement test). |

## data/KFE-101_canonical_anchors.csv
The frozen burn-point, magnetic-architecture, sensing and quantum-resource anchors.

| Column | Type | Description |
|--------|------|-------------|
| `machine` | enum | `burner`, `breeder` (the distinct centrepost magnet, cited only to keep the two separate), or `cross` (sensing and quantum-resource anchors). |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (e.g. `Q_E`, `P_fus`, `phi_i`, `B_plug`, `B_cp`, `gamma_NV`, `sigma_knee`, `N_T`). `-` if none. |
| `value` | string | Frozen public value (e.g. `1.318`, `4298.5`, `26.49`, `16.84`, `0.189`, `0.1386`, `log2 N`, `1e23`). |
| `unit` | string | Unit as written (`-`, `MW`, `%`, `keV`, `T`, `GHz/T`, `pT Hz^-1/2`, `logical qubits`, `T-gates`, `days`, `AUC`, `kHz`). |
| `gate` | string | Anchor serial the value resolves to. |

## data/KFE-101_metrology.csv
The standard-quantum-limit / Heisenberg anchor points and the demonstrated NV floor (anchors KX-L1-A18, KX-L1-A22). Drives Figure 1.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `key` | string | n/a | The named point (`sql_anchor`, `hl_anchor`, `nv_floor`). |
| `N` | number | probes | Probe count at the anchor (100 for the floors, 1 for the demonstrated device). |
| `delta_B` | number | T (or T Hz^-1/2 for the device) | Field sensitivity at the point (5.7e-7, 5.7e-8, 1.89e-13). |
| `unit` | string | n/a | Unit of the value. |
| `note` | string | n/a | Plain-language note and serial. |

## data/KFE-101_knee.csv
The entanglement-knee location and the operating point (anchor BR-SX-08). Drives Figure 2.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `key` | string | n/a | The named point (`knee`, `operating_point`). |
| `sigma` | number | - | Normalised diagnostic noise (0.1386 at the knee; 0.001 at the operating point). |
| `dAUC` | number | AUC | The entanglement classification gain at the point (0 reference at the knee marker; 0.00077 measured at the operating point). |
| `note` | string | n/a | Plain-language note and serial. |

## data/KFE-101_resources.csv
The offline fault-tolerant resource anchors (anchors KX-L3-A1, KX-L3-A2). Drives Figure 3.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `kernel` | string | n/a | The offline kernel (`HHL solve`, `6-D kinetic`, `materials QPE`). |
| `logical` | number | logical qubits | Logical-qubit count (small HHL, 44 kinetic, 238 materials). |
| `runtime_days` | number | days | Error-corrected runtime (0 for HHL which is reported as a T-count, 19 kinetic, 38 materials). |
| `tcount` | string | T-gates | Non-Clifford count where reported as such (`~1e17 T-gates` for HHL; blank where the runtime is the reported anchor). |
| `gate` | string | n/a | Anchor serial. |

## data/KFE-101_fuel.csv
The D-3He fusion-power branch budget (anchor ENV-A4-BU).

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `branch` | string | n/a | The reaction channel (`D-3He`, `D-T`, `D-D proton`, `D-D neutron`, `total`). |
| `power_MW` | number | MW | The branch power (3868.0, 176.0, 129.7, 124.8, 4298.5). |
| `kind` | enum | n/a | `charged-particle` or `neutron-bearing`. |
| `note` | string | n/a | Plain-language note; the total carries f_n = 5.44%. |

## data/KFE-101_sensing.csv
The plug-sensing metrics (anchors KX-L1-A22, KX-L1-A18, BR-SX-08, KFE-CF-SH-037).

| Column | Type | Description |
|--------|------|-------------|
| `quantity` | string | The sensing metric (gyromagnetic ratio, demonstrated sensitivity, bandwidth, floors, knee, gain, QML trend, fused-precursor backup). |
| `value` | string | The frozen value (28.03 GHz/T; 0.189 pT Hz^-1/2; 125 kHz; 5.7e-7 and 5.7e-8 T; 0.1386; +0.00077 AUC; 0.817 to 0.691; 0.992 AUC). |
| `basis_serial` | string | The physical basis and anchor serial. |

## inputs/KFE-101_public_anchors.json
The frozen public-canon anchor deck the record verifies against. `require_present` lists values that MUST appear in the
paper. Grouped `burn_operating_point`, `magnetic_architecture`, `sensing`, `fuel_branches`, `uncertainty`,
`quantum_solver`, `ftqc_anchors`, `sensor_engineering`, `readiness`; each anchor carries `value`, `unit`, and `gate`. The
DOI field is the headline v2 DOI. Generic values (the surface-code overhead, the Carleman order, the 125 kHz bandwidth,
R=16, N=100) are too generic for a substring match and are intentionally lightly represented in `require_present`.

## figures/KFE-101_figures_index.csv
| Column | Description |
|--------|-------------|
| `figure` | Figure id. |
| `file` | File name(s). |
| `caption` | Caption. |
| `alt` | Alt text. |
| `source_data` | The data file the figure is generated from. |
