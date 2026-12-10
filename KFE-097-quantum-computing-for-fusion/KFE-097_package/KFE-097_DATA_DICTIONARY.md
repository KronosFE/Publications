# Data dictionary, KFE-097

All values are frozen public-canon anchors. Units are stated per column. Serials (KX-L3-A6, KX-L1-A16, BR-SX-07, and so
on) resolve in the Physics De-Risking Register (KFE-001).

### data/KFE-097_canonical_anchors.csv
The frozen design point, public canon.
| Column | Type | Description |
|--------|------|-------------|
| machine | text | `breeder` (Hyperion) or `burner` (the separate D-3He tandem-mirror machine) |
| quantity | text | name of the quantity |
| symbol | text | symbol as used in the paper |
| value | number | the frozen value |
| unit | text | physical unit (`-` for dimensionless) |
| gate | text | register serial |

### data/KFE-097_landau.csv
The analytic Landau dispersion locus and the root-finder benchmark of the analytic dispersion.
| Column | Type | Units | Description |
|--------|------|-------|-------------|
| k_lambdaD | number | - | wavenumber times Debye length |
| omega_r_over_wp | number | omega_p | real frequency in units of the plasma frequency |
| gamma_over_wp | number | omega_p | Landau damping rate in units of the plasma frequency (negative) |
| source | text | - | `analytic` locus or `root-finder` benchmark |
| note | text | - | annotation |

### data/KFE-097_dispersion.csv
The Landau-rate comparison (circuit) and the dispersion benchmark (root-finder) at k lambda_D = 0.5.
| Column | Type | Description |
|--------|------|-------------|
| quantity | text | benchmarked quantity |
| analytic_or_textbook | text | the analytic / textbook value |
| circuit_or_root_finder | text | the 5-qubit circuit value (rate rows) or the root-finder benchmark (rows marked root-finder) |
| ratio_or_delta | text | ratio or absolute difference |

### data/KFE-097_noise.csv
The pre-registered honest negative: the field-energy observable under a representative noise model.
| Column | Type | Units | Description |
|--------|------|-------|-------------|
| two_qubit_gates | number | count | elapsed two-qubit (entangling) gates |
| E_field_ideal | number | - | ideal (noiseless) field energy, the observable |C0|^2 |
| E_field_noisy | number | - | field energy under the noise model |
| floor | number | - | the maximally-mixed floor 1/32 = 0.031 |
| note | text | - | annotation |

### data/KFE-097_vqe.csv
ADAPT-VQE residual correlation energy per alloy fragment.
| Column | Type | Units | Description |
|--------|------|-------|-------------|
| fragment | text | - | transition-metal hydride fragment |
| residual_mHa | number | mHa | absolute residual against exact diagonalization |
| below_chemical_accuracy | text | - | `yes` if below 1.6 mHa |
| active_space | text | - | active-space size |
| gate | text | - | register serial |

### data/KFE-097_dft_vqe.csv
Beyond-DFT comparison: the residual against chemical accuracy and the functional spread.
| Column | Type | Units | Description |
|--------|------|-------|-------------|
| quantity | text | - | the compared quantity |
| value_mHa | number | mHa | value in milli-hartree |
| kind | text | - | `vqe`, `target`, `dft`, `anchor`, or `stall` |
| note | text | - | annotation |

### data/KFE-097_nv.csv
In-winding NV-diamond magnetometer: the measured capability and the in-vessel forfeit.
| Column | Type | Description |
|--------|------|-------------|
| quantity | text | sensor quantity |
| value | text | value (`forfeited` for the in-vessel sensitivity) |
| unit | text | physical unit |
| basis | text | how it was obtained |

### data/KFE-097_tensor.csv
The classical kinetic frontier: matrix-product-state L2 error against bond dimension.
| Column | Type | Description |
|--------|------|-------------|
| bond_dimension | number | matrix-product-state bond dimension (rank) |
| L2_error | text | relative L2 error against the dense solve (blank where not the reported quantity) |
| storage_fraction | text | stored fraction of the dense state |
| note | text | annotation (speedup, feasibility) |
| gate | text | register serial |

### data/KFE-097_qaoa.csv
The classical optimization frontier.
| Column | Type | Description |
|--------|------|-------------|
| quantity | text | the compared quantity |
| value | text | value or range |
| note | text | annotation |
| gate | text | register serial |

### data/KFE-097_resource.csv
The quantum resource frontier.
| Column | Type | Description |
|--------|------|-------------|
| problem | text | the quantum problem |
| logical_qubits | text | logical-qubit count or range |
| non_clifford_gates | text | non-Clifford (T / Toffoli) gate count or range |
| horizon | text | dated horizon class |
| gate | text | register serial |

### data/KFE-097_roadmap.csv
The dated quantum-technology horizon.
| Column | Type | Description |
|--------|------|-------------|
| milestone | text | technology milestone |
| date | text | dated threshold |
| note | text | annotation |
| gate | text | register serial |

### data/KFE-097_gates.csv and KFE-097_gates.json
The public acceptance-criteria roster.
| Column / field | Type | Description |
|----------------|------|-------------|
| serial | text | register serial |
| strand | text | `cross-cutting` for this quantum record |
| domain | text | the result domain |
| title | text | one-line statement of the result or boundary |
| verdict | text | `reproduced` (demonstrated / constructed) or `deferred` (horizon / acceptance-gated target) |
