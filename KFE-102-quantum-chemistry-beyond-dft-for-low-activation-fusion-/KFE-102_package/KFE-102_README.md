# KFE-102: Quantum Chemistry Beyond DFT for Low-Activation Fusion Alloys

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.95.
DOI **10.5281/zenodo.24546944** (supersedes 10.5281/zenodo.22645929).
Authors: P. I. Ford, R. J. Weggel, C. F. Weggel. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
A demonstration that an adaptive variational quantum eigensolver (ADAPT-VQE) reaches a correlated in-active-space
reference on the correlated 3d transition metals of the Kronos low-activation alloys, where density-functional theory
leaves the composition question ambiguous, together with a resource-honest map of the gap between that fragment-scale capability and a full-cell calculation.
It is set against the **Hyperion** compact spherical-tokamak breeder (design point I_p **9.66 MA**, Q **3.076**, P_fus
**85.04 MW**, negative triangularity **-0.30**, on-axis field 8 T, centrepost peak field **16.84 T**), whose plasma-facing
and structural alloys must survive a hard 14 MeV neutron field while staying low-activation. It claims no quantum advantage
at any demonstrated scale.

This is a **presentation and packaging** release of the public baseline, with minor corrections to wording and stated values. Every public number is held exactly to the
frozen v1 deposit; nothing is re-derived, and no value is changed.

## The headline anchors (public canon)
- **The DFT wall, gate BR-SX-07.** On the correlated 3d transition metals the density-functional exchange-correlation
  functional spread exceeds **300 mHa**, comparable to or larger than the composition differences the screen must resolve,
  so the functional choice (not the chemistry) can decide the ranking. A screen whose verdict changes with the functional
  is not a screen.
- **ADAPT-VQE at chemical accuracy, gate BR-SX-07.** The adaptive eigensolver returns a residual below **0.05 mHa** against
  a correlated CASSCF/CCSD reference in the same active space on every 3d-alloy fragment (TiH **0.0022**, VH+ **0.0001**, VH0 **0.0037**, CrH
  **0.0008**, FeH **0.00003**, CrH CAS(5,5) **0.0475** mHa), more than an order of magnitude inside the **1.6 mHa** chemical-accuracy
  threshold and nearly four orders tighter than the **~300 mHa** functional spread, with an ansatz **4 to 14x** shallower in
  two-qubit gates than unitary coupled cluster. The fragment-level well-posedness condition is met inside the active space
  (epsilon_VQE / Delta_E_xc below 2e-4).
- **Machinery validated, gate KX-L1-A17.** A four-qubit hydrogen-like VQE returns **-2.0550466** Ha against the exact
  **-2.0550505** Ha, a residual of **3.9e-6** Ha, about 400 times inside chemical accuracy, confirming the integral
  generation, the Jordan-Wigner mapping, the ansatz and the optimizer.
- **The fault-tolerant extension, gate KX-L3-A2.** Scaling from a fragment to a full alloy or REBCO cell moves the problem
  to quantum phase estimation at about **1e9** Toffoli gates and about **238** logical qubits, a single-run wall-clock of
  about **12 days** at a 1 kHz logical-Toffoli throughput. A fault-tolerant resource that does not yet exist, reported as a
  cost.
- **The offline-kernel ladder, gates BR-SX-07 / BR-SX-06.** The alloy-chemistry phase estimation at about 1e9 Toffoli gates
  is the most tractable offline kernel, far below the equilibrium linear-solve kernel at about **1e17** T-gates and the
  operations/design QUBO scheduling kernel at about **1e19 to 1e23** T-gates. All are staged strictly offline as
  calibration-only work.
- **The classical frontier it must beat, gate KX-L1-A16.** The tensor-network / matrix-product-state truncation error
  decays exponentially in bond dimension, **4.7e-3** at rank 4, **2.9e-6** at rank 8 (0.19x the dense storage), **2.2e-10**
  at rank 16. That this classical frontier is so strong is why the contribution is a decision tool, not an advantage claim.

## The honest gate (kept)
1. **No quantum advantage is claimed.** The fragment results are obtained on classical statevector emulation of the quantum
   circuits; the demonstrated capability is that an adaptive VQE ansatz resolves the correlated 3d energetics inside
   chemical accuracy with shallow circuits, verified classically. The full-cell calculation, where a quantum computer would
   be genuinely necessary, is fault-tolerant-gated and reported as a cost.
2. **The single-determinant variant stalls (BR-SX-07).** A restricted single-plus-double ADAPT pool stalls at **24 mHa** on
   the strongly multireference vacancy limit, an order of magnitude above chemical accuracy. The negative is kept as an
   operational guardrail: the full-pool construction is required there.

## Contents of this package
```
KFE-102_README.md             this file
KFE-102_CITATION.cff          machine-readable citation
KFE-102_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-102_RELATED.md            human-readable interlink index
KFE-102_PROVENANCE.md         codes, canon anchor, firewall, v1->v2 changelog
KFE-102_REPRODUCE.md          environment + step-by-step re-run
KFE-102_DATA_DICTIONARY.md    field definitions for every data file
KFE-102_NOTICE.md             copyright, rights, competing-interests (public-safe)
KFE-102_CONTACT.md            public contact
KFE-102_LICENSE               Apache-2.0 (code / scripts)
KFE-102_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-102_MANIFEST.txt          file list
KFE-102_CHECKSUMS.sha256      integrity hashes
inputs/                       the frozen public-canon anchor deck
data/                         the public-safe result CSVs
figures/                      the three package figures (PNG + SVG) and an index
scripts/                      figure generator, reproduce notebook, canon checker
```

## Reproduce
See `KFE-102_REPRODUCE.md`. The figure generator regenerates the three package figures from the CSVs in `data/`, and the
reproduce notebook regenerates the per-fragment residual figure end-to-end from the frozen anchors.

## Code family
KODEX is published at **https://github.com/KronosFE/kronos-quantum** and re-runs each anchor alongside the standard
community tooling: a GPU-resident ADAPT-VQE statevector eigensolver with Jordan-Wigner mapping; classical one- and
two-electron integrals, mean-field orbitals, and CASSCF/CCSD and exact-diagonalization reference for the variational
chemistry; a community plane-wave DFT/DFT+U stack across the functional set for the functional spread; and an analytic
fault-tolerant (qubitization-plus-surface-code) resource estimator.

## Archives
- Zenodo (this record): https://doi.org/10.5281/zenodo.24546944
- Edition front door: https://www.kronosfusionenergy.com/publications
