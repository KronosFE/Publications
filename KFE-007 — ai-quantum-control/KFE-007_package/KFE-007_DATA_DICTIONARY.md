# Data dictionary, KFE-007

Field definitions for every data file in this package. All values are public-canon anchors or frozen re-run
results.

## data/KFE-007_gates.csv  ·  data/KFE-007_gates.json
The public validator roster (14 gates) underwriting this paper. One row per gate.

| Column | Type | Description |
|--------|------|-------------|
| `serial` | string | Gate serial, stable across versions. `BR` = breeder; `KX` = shared computation/control; `L1`/`L3` = evidence layer. |
| `machine` | enum | `breeder` or `shared`. |
| `domain` | string | Domain: `transport`, `ml`, `turbulence`, `control`, `twin`, `sensing`, `quantum`. |
| `title` | string | The gate's question, in plain language. |
| `verdict` | enum | `reproduced` (re-run from frozen inputs and matched), `revised` (re-run and corrected), or `estimated` (reduced-order or bounding calculation, labelled as such). |

The JSON adds `validator_url` per gate and a `verdict_counts` summary (10 reproduced, 2 revised, 2 estimated).

## data/KFE-007_canonical_anchors.csv
| Column | Type | Description |
|--------|------|-------------|
| `machine` | enum | `breeder` · `burner` · `timeline`. |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (e.g. `Q`, `Q_E`, `B_cp`). `-` if none. |
| `value` | string | Frozen public value (ranges kept as written). |
| `unit` | string | Unit as written. `-` if dimensionless. |
| `gate` | string | Gate serial the value resolves to. |

## data/KFE-007_cbf_clamp.csv  (drives Figure 1)
| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `case` | string | n/a | Verification case label. |
| `barriers` | number | - | Number of simultaneous control barriers. |
| `trajectories` | number | - | Monte-Carlo trajectory count. |
| `escapes_unclamped` | number | - | Safe-set escapes without the clamp. |
| `escapes_clamped` | number | - | Safe-set escapes with the certified clamp. |
| `gate` | string | n/a | Gate serial. |
| `conditions` | string | n/a | The conditions that make the result hold. |

## data/KFE-007_tier1_results.csv  (drives Figure 2)
| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `capability` | string | n/a | The learned-surrogate capability. |
| `metric` | string | n/a | The quantity measured. |
| `value` | number | varies | The frozen re-run value. |
| `target` | string | varies | The pre-registered acceptance bar (`-` if none). |
| `serial` | string | n/a | Gate serial. |
| `conditions` | string | n/a | The conditions that make the result hold. |

## data/KFE-007_quantum_resources.csv  (drives Figure 3)
| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `problem` | string | n/a | The fusion problem a quantum method might address. |
| `logical_qubits_low` | number | logical qubits | Low end of the resource estimate (`0` for a negative/non-ladder row). |
| `logical_qubits_high` | number | logical qubits | High end of the resource estimate. |
| `horizon` | string | n/a | Dated readiness horizon. |
| `advantage` | string | n/a | Advantage against the classical baseline (includes the measured negatives). |
| `serial` | string | n/a | Gate serial. |

## inputs/KFE-007_public_anchors.json
The frozen public-canon anchor deck the record verifies against. `require_present` lists values that MUST
appear in the paper; the internal firewall sweep (not shipped) enumerates the forbidden internal values.
Grouped `canonical`, `tier1`, `quantum`, `timeline`; each anchor carries `value`, `unit`, and `gate`.

## figures/KFE-007_figures_index.csv
| Column | Description |
|--------|-------------|
| `figure` | Figure id. |
| `file` | File name(s). |
| `caption` | Caption. |
| `alt` | Alt text. |
| `source_data` | The data file the figure is generated from. |
