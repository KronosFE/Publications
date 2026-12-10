# Data dictionary, KFE-100

Field definitions for every data file in this package. All values are public-canon anchors, extracted verbatim from the
frozen baseline.

## data/KFE-100_gates.csv  ·  data/KFE-100_gates.json
The public roster of the designed algorithms, the measured characterization, and the reference results. One row per
anchor.

| Column | Type | Description |
|--------|------|-------------|
| `serial` | string | Anchor serial, stable across versions. `BR-QX-*` = breeder quantum-algorithm design; `BR-SX-08` = the measured quantum-ML characterization; `KX-L3-*` = the fault-tolerant quantum resource sub-block; `KX-L1-A22` = the demonstrated NV-diamond sensor; `KX-L1-A16` = the quantum-inspired tensor-network accelerator. |
| `machine` | enum | `breeder` (the Hyperion control loop) or `cross` (cross-cutting quantum sub-block). |
| `domain` | string | Task domain (`equilibrium-reconstruction`, `state-estimation`, `hamiltonian-simulation`, `transport-surrogate`, `quantum-ml-characterization`, `resource-estimate`, `roadmap`, `quantum-sensing`, `tensor-network`). |
| `title` | string | The algorithm / result, in plain language. |
| `verdict` | enum | `reproduced` (characterized on frozen inputs, or a bounded estimate recomputed) or `deferred` (a fault-tolerant-gated design admitted only on the advantage inequality). |

## data/KFE-100_canonical_anchors.csv
The frozen design-point and headline-result anchors.

| Column | Type | Description |
|--------|------|-------------|
| `machine` | enum | `breeder` or `cross`. |
| `quantity` | string | Human-readable quantity name. |
| `symbol` | string | Symbol as written (e.g. `I_p`, `Q`, `P_fus`, `a/L_T`, `AUC_4q`, `alpha`, `N_T`, `deltaB`, `B_plug`). `-` if none. |
| `value` | string | Frozen public value (e.g. `9.66`, `3.076`, `85.04`, `0.817`, `0.691`, `0.14`, `44`, `238`, `21.2`, `0.189`). |
| `unit` | string | Unit as written (`MA`, `-`, `MW`, `logical qubits`, `days`, `orders`, `x`, `pT Hz^-1/2`, `kHz`, `T`, `per qubit`). |
| `gate` | string | Anchor serial the value resolves to. |

## data/KFE-100_qml.csv
The measured quantum-ML surrogate characterization (anchor BR-SX-08). Drives Figure 1 and Table 2.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `qubits` | number | - | Problem size in qubits n (4, 8). |
| `AUC` | number | - | Measured area under the ROC of the quantum-kernel classifier (0.817 at 4, 0.691 at 8): degrades with scale. |
| `rel_variance` | number | - | Relative kernel variance normalised to the four-qubit value (1.00, 0.57); the exponential-concentration signature. |
| `rel_shots` | number | - | Relative shots to resolve an informative off-diagonal Gram entry (1.0, 1.8), proportional to one over the variance. |
| `kind` | enum | - | `measured`. |
| `gate` | string | - | Anchor serial. |

## data/KFE-100_resource.csv
The fault-tolerant resource estimates (anchors KX-L3-A1/A2/A6 and KX-L3). Drives Figure 2.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `task` | string | - | The fault-tolerant task (linear kinetics, six-dimensional kinetic, full-field GS solve, alloy QPE reference, and the three offline sub-block rows). |
| `logical_qubits` | string | logical qubits | Logical-qubit estimate (`11 to 19`, `about 44`, `about 238`, `estimate`, `-`). |
| `qubits_plot` | number | logical qubits | Numeric value plotted in Figure 2 (`15` midpoint for the 11-to-19 band, `44`, `238`); blank where not plotted. |
| `runtime` | string | - | Single-instance runtime or cost (`about 19 days`, `about 12 days`, `about 1e17 T-gates`, `offline`). |
| `runtime_days` | number | days | Numeric runtime where applicable (`19`, `38`); blank otherwise. |
| `serial` | string | - | Anchor serial. |
| `kind` | enum | - | `control` (control-relevant), `reference` (shown for scale), or `offline` (strictly-offline sub-block). |

## data/KFE-100_advantage.csv
The resource-honest advantage map (the advantage inequality). Drives Figure 3.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `element` | string | - | The stack element (HHL equilibrium reconstruction, disruption state-estimation, edge-turbulence Hamiltonian simulation, quantum-ML transport surrogate). |
| `log10_ratio` | number | - | Base-ten logarithm of the quantum-to-classical time-to-solution ratio; positive means no advantage (the advantage bar is at zero, ratio one). |
| `kind` | enum | - | `measured` (the quantum-ML surrogate, 9 to 11 orders) or `solver` (a fault-tolerant design estimate). |
| `basis` | string | - | The basis for the estimate. |
| `serial` | string | - | Anchor serial. |

## data/KFE-100_condition.csv
The Grad-Shafranov operator conditioning (the HHL stiffness, anchor KX-L3).

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `N_perp` | number | - | Grid points per dimension (16 to 512). |
| `kappa` | number | - | Condition number of the discretized five-point Grad-Shafranov operator; scales as N_perp squared. |
| `guide_Nsq` | number | - | The N_perp-squared guide curve, for comparison. |

## data/KFE-100_tgate.csv
The absolute T-gate budget of the equilibrium solve (anchor KX-L3).

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `R_T_per_s` | string | T-states per second | Magic-state-factory throughput (1e4 to 1e12), plus the `loop_budget` marker row. |
| `T_wall_s` | string | s | Wall-clock of one full-field solve, N_T over R_T with N_T about 1e17; and the 1e-3 s sub-millisecond loop budget. |
| `note` | string | - | Plain-language note. |

## data/KFE-100_roadmap.csv
The staged quantum roadmap (anchor KX-L3-A7).

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| `year` | number | - | Programme placement year (2026 present, 2029 early fault-tolerant, 2030 first plasma, 2035 nonlinear). |
| `milestone` | string | - | The milestone in plain language. |
| `track` | enum | - | `quantum-present`, `quantum-staged`, or `classical`. |
| `status` | enum | - | `present`, `staged`, `authoritative`, or `beyond`. |

## inputs/KFE-100_public_anchors.json
The frozen public-canon anchor deck the record verifies against. `require_present` lists values that MUST appear in the
paper. Grouped `design_point`, `qml_characterization`, `resource_estimates`, `advantage`, `classical_frontier`,
`nv_sensor`, `sensing_threshold`, `magnets`, `roadmap`, `codes`; each anchor carries `value`, `unit`, and `gate`. The DOI
field is the headline v2 DOI. Generic tokens (the 11-to-19 logical-qubit band, the 1.6 amplitude-amplification prefactor,
the surface-code distance 27) are too generic for a reliable substring match and are lightly represented in
`require_present`.

## figures/KFE-100_figures_index.csv
| Column | Description |
|--------|-------------|
| `figure` | Figure id. |
| `file` | File name(s). |
| `caption` | Caption. |
| `alt` | Alt text. |
| `source_data` | The data file the figure is generated from. |
