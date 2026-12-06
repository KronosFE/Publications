# Data dictionary, KFE-099

Field definitions for every data file in this package. All values are public-canon anchors, extracted verbatim from the
frozen baseline.

## data/KFE-099_gates.csv  ·  data/KFE-099_gates.json
The public results roster. One row per criterion / result.

| Column | Type | Description |
|--------|------|-------------|
| `serial` | string | Anchor serial, stable across versions (e.g. `BR-SX-07`, `BR-SX-08`, `KX-L1-A16`, `KX-L1-A17`, `KX-L1-A18`, `KX-L1-A22`, `KX-L3-A1` through `KX-L3-A7`). `BR` = breeder-subsystem; `KX` = cross-machine reduced-order. |
| `machine` | enum | `breeder`, `burner`, or `cross` (most quantum-method anchors are cross-cutting). |
| `domain` | string | Front / topic (`quantum-ml-scaling`, `kernel-concentration`, `qml-resource`, `entanglement-condition`, `entanglement-knee`, `in-bore-sensing`, `sensor-chain`, `ftqc-ledger`, `near-term-niche`, `ftqc-horizon`, `classical-wins`, `temporal-limit`). |
| `title` | string | The criterion / result, in plain language. |
| `verdict` | enum | `reproduced` (demonstrated, derived or verified) or `deferred` (a resource-honest finding: no-advantage, horizon, or temporal). |

## data/KFE-099_canonical_anchors.csv
The frozen design-point and three-front anchors.

| Column | Type | Description |
|--------|------|-------------|
| `machine` | enum | `breeder`, `burner`, or `cross`. |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (e.g. `I_p`, `Q`, `P_fus`, `B_cp`, `B_plug`, `AUC_4q`, `sigma_star`, `dB_SQL`, `gamma_NV`). |
| `value` | string | Frozen public value (e.g. `9.66`, `3.076`, `85.04`, `16.84`, `26.49`, `0.817`, `0.691`, `0.14`, `5.7e-7`). |
| `unit` | string | Unit as written (`MA`, `-`, `MW`, `T`, `logical qubits`, `GHz/T`, `mT`, `year`, `Ha`, `x`). |
| `gate` | string | Anchor serial the value resolves to. |

## data/KFE-099_qml_scaling.csv
The quantum-kernel classifier AUC against encoding width (anchor BR-SX-08). Drives Figure 1.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `qubits` | number | count | Number of encoding qubits (4 to 8). |
| `auc` | number | - | Noiseless statevector classifier AUC. |
| `kind` | enum | n/a | `measured` (the frozen 4- and 8-qubit anchors, 0.817 and 0.691) or `envelope` (the exponential-concentration curve through the intervening widths). |
| `gate` | string | n/a | Anchor serial. |

## data/KFE-099_gram_time.csv
The Gram-evaluation wall-clock (anchor BR-SX-08).

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `regime` | string | n/a | The computation (classical Gram; simulated quantum Gram). |
| `time_s` | number | s | Per-Gram evaluation time across the nine scenarios (classical at most 0.09; simulated quantum at least 48). |
| `kind` | enum | n/a | `classical` or `quantum_sim`. |
| `gate` | string | n/a | Anchor serial. |

## data/KFE-099_sensors.csv
The sensor-class assignment for the centrepost (anchor KX-L1-A18). Drives Table 2.

| Column | Type | Description |
|--------|------|-------------|
| `sensor_class` | string | The sensor class (NMR/EPR, cryogenic Hall, SQUID, NV-diamond ensemble, atomic OPM). |
| `sensitivity` | string | Class-typical sensitivity, as written. |
| `role` | string | Role at the centrepost. |
| `gate` | string | Anchor serial. |

## data/KFE-099_knee.csv
The entanglement-advantage knee (anchor KX-L3-A5). Drives the left panel of Figure 2.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `sigma` | number | - | Normalised signal (0 to 0.30). |
| `delta_auc` | number | - | AUC gain attributable to entanglement; negligible below the knee (0.00077 at sigma 0.14) and rising above it. |
| `gate` | string | n/a | Anchor serial. |

## data/KFE-099_sql_hl.csv
The standard-quantum and Heisenberg sensitivity scalings (anchor KX-L3-A5). Drives the right panel of Figure 2.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `N` | number | count | Number of probes. |
| `sql_T` | number | T | Standard-quantum-limit sensitivity (proportional to N^-1/2; 5.7e-7 at N=100). |
| `hl_T` | number | T | Heisenberg-limit sensitivity (proportional to N^-1; 5.7e-8 at N=100). |
| `gate` | string | n/a | Anchor serial. |

## data/KFE-099_ftqc_ledger.csv
The fault-tolerant resource ledger by workload (anchors KX-L3-A1, A2, A6, A7). Drives Figure 3 and Table 4.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `workload` | string | n/a | The workload. |
| `q_lo`, `q_hi` | number | logical qubits | Logical-qubit range (equal where a single value). |
| `q_plot` | number | logical qubits | Representative width for the plot. |
| `t_log10` | number | - | Base-10 logarithm of the representative T-count. |
| `reach` | enum | n/a | `early-FT`, `FT`, `FT-horizon`, or `never`. |
| `window` | string | n/a | The dated window or verdict. |
| `serial` | string | n/a | Anchor serial. |

## data/KFE-099_chemistry.csv
The materials variational-chemistry anchors (serials KX-L1-A17, BR-SX-07).

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `quantity` | string | n/a | The quantity (VQE ground-state error, chemical accuracy, ADAPT-VQE alloy residual, DFT functional spread). |
| `value_ha` | number | Ha | Value in hartree (3.9e-6, 1.6e-3, 5.0e-5, 3.0e-1). |
| `note` | string | n/a | Plain-language note. |
| `gate` | string | n/a | Anchor serial. |

## data/KFE-099_tensor.csv
The tensor-network truncation convergence (anchor KX-L1-A16).

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `bond_rank` | number | - | Matrix-product-state bond rank chi (4, 8, 16). |
| `trunc_error` | number | - | Singular-value truncation error (4.7e-3, 2.9e-6, 2.2e-10). |
| `gate` | string | n/a | Anchor serial. |

## data/KFE-099_track.csv
The honestly-scoped Kronos quantum track (Table 5).

| Column | Type | Description |
|--------|------|-------------|
| `item` | string | The quantum-track item. |
| `method` | string | The method. |
| `status` | enum | `twin-testable` (runs today on the classical campaign or reference codes) or `horizon` (requires fault-tolerant quantum hardware). |
| `serial` | string | Anchor serial. |

## inputs/KFE-099_public_anchors.json
The frozen public-canon anchor deck the record verifies against. `require_present` lists values that MUST appear in the
paper. Grouped `design_point`, `qml`, `sensing`, `ftqc`, `chemistry`, `tensor`, `codes`, `limitations`,
`related_kronos_papers`; each anchor carries `value`, `unit`, and `gate`. The DOI field is the headline v2 DOI. The
50-row ledger, the nine benchmarked scenarios, the fixed seed and the on-axis field 8 T are too generic for a substring
match and are intentionally omitted from `require_present`.

## figures/KFE-099_figures_index.csv
| Column | Description |
|--------|-------------|
| `figure` | Figure id. |
| `file` | File name(s). |
| `caption` | Caption. |
| `alt` | Alt text. |
| `source_data` | The data file(s) the figure is generated from. |
