# Data dictionary, KFE-102

Every data file in `data/` is a public-safe CSV of frozen anchors. Units are explicit in each table. No internal
compute-environment detail, intellectual-property, supply-chain, financial, or compute-spend quantity appears in any file.
Energies are in millihartree (mHa) unless a column says Ha; 1 mHa = 1e-3 hartree, and the chemical-accuracy threshold is
1.6 mHa = 1 kcal mol^-1.

### data/KFE-102_canonical_anchors.csv
The frozen public design point and the headline chemistry anchors.
| Column | Type | Description |
|--------|------|-------------|
| parameter | text | the quantity name |
| value | text | the frozen value (kept as text to preserve exact formatting, for example "< 0.05" or "4 to 14x") |
| unit | text | physical unit, or "-" if dimensionless |
| gate | text | the register serial that freezes the value |
| note | text | short gloss |

### data/KFE-102_dft_vqe.csv
The DFT wall and the ADAPT-VQE resolution, as a short comparison.
| Column | Type | Units | Description |
|--------|------|-------|-------------|
| quantity | text | - | the named quantity |
| value_mHa | number | mHa (or Ha for the anchor residual) | the value |
| kind | text | - | one of dft, target, vqe, anchor, stall |
| note | text | - | short gloss |

### data/KFE-102_vqe.csv
The per-fragment ADAPT-VQE residual against the correlated reference (Figure 2).
| Column | Type | Units | Description |
|--------|------|-------|-------------|
| fragment | text | - | the 3d transition-metal fragment (TiH, VH+, VH0, CrH, FeH, CrH CAS(5,5)) |
| residual_mHa | number | mHa | residual \|E_VQE - E_0\| against the correlated reference |
| below_chemical_accuracy | text | - | yes if below the 1.6 mHa line (all rows) |
| active_space | text | - | small, or the ten-qubit CAS(5,5) |
| gate | text | - | register serial (BR-SX-07) |

### data/KFE-102_depth.csv
The circuit-depth comparison at equal accuracy (Figure 3 in the paper; the CNOT reduction).
| Column | Type | Units | Description |
|--------|------|-------|-------------|
| ansatz | text | - | UCCSD (fixed) or ADAPT-VQE (adaptive) |
| relative_cnot_depth | text | - | two-qubit (CNOT) depth relative to UCCSD = 1; ADAPT-VQE is a 1/14 to 1/4 band |
| note | text | - | short gloss |
| gate | text | - | register serial (BR-SX-07) |

### data/KFE-102_poc.csv
The four-qubit hydrogen-like proof of concept (KX-L1-A17).
| Column | Type | Units | Description |
|--------|------|-------|-------------|
| quantity | text | - | the named quantity |
| value | number | Ha (or dimensionless for the ratio) | the value |
| unit | text | - | Ha or "-" |
| note | text | - | short gloss |
| gate | text | - | register serial (KX-L1-A17) |

### data/KFE-102_resource.csv
The offline-kernel resource ladder and the full-cell extension (Figure 7 in the paper; the roster).
| Column | Type | Units | Description |
|--------|------|-------|-------------|
| kernel | text | - | the offline quantum kernel or stage |
| logical_qubits | text | - | logical-qubit count, a range, or "kernel"/"-" where not the binding figure |
| non_clifford_gates | text | - | non-Clifford (Toffoli or T) gate count, order of magnitude |
| horizon | text | - | present-day emulation, fault-tolerant horizon, or boundary |
| gate | text | - | register serial |

### data/KFE-102_tensor.csv
The classical tensor-network / matrix-product-state frontier the quantum route must beat (KX-L1-A16).
| Column | Type | Units | Description |
|--------|------|-------|-------------|
| bond_dimension | number | - | the matrix-product-state bond dimension (SVD rank) r |
| relative_L2_error | number | - | relative L2 truncation error against the dense solve |
| storage_fraction | text | - | fraction of the dense storage, where recorded |
| gate | text | - | register serial (KX-L1-A16) |

## Provenance of the values
All values are frozen anchors of register serials BR-SX-07, KX-L1-A17, KX-L3-A2, KX-L1-A16 and BR-SX-06 in the Kronos
Physics De-Risking Register (KFE-001, DOI 10.5281/zenodo.24546453). See `KFE-102_PROVENANCE.md`.
