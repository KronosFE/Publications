# KFE-097: Resource-Honest Quantum Computing for Fusion

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.90.
DOI **10.5281/zenodo.24546939** (supersedes 10.5281/zenodo.22645718).
Authors: P. I. Ford, G. L. Kulcinski. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
A disciplined account of what quantum computing can do for a fusion program now, and what it cannot do until fault
tolerance arrives, set against a specific machine: the **Hyperion** compact spherical-tokamak breeder (design point
I_p **9.66 MA**, Q **3.076**, P_fus **85.04 MW**, negative triangularity **-0.30**) and its distinct D-3He tandem-mirror
burner. The record carries two grounded demonstrations, one genuinely measured capability, a resource frontier, and two
pre-registered honest negatives. It claims no quantum advantage at any demonstrated scale.

This is a **presentation and packaging** release of the public baseline, with minor corrections to wording and stated values. Every public number is held exactly to the
frozen v1 deposit; nothing is re-derived, and no value is changed.

## The headline anchors (public canon)
- **Landau damping on five qubits, gate KX-L3-A6.** Linearized Vlasov-Poisson is cast in an asymmetrically-weighted
  Fourier-Hermite basis, folding in the Poisson closure to a Hermitian generator whose unitary evolution is a legitimate
  Hamiltonian-simulation target. A 5-qubit circuit returns a Landau rate of **-0.164** against the analytic **-0.153** omega_p (7 percent
  steeper) and reproduces the analytic rate to **1 to 7 percent** across three wavenumbers; the root-finder benchmark of
  the analytic dispersion, **1.4157 - 0.1534 i**, matches the textbook root **1.4156 - 0.1533 i**.
- **ADAPT-VQE at chemical accuracy, gate BR-SX-07.** An adaptive variational eigensolver reaches better than **1.6 mHa**
  on every transition-metal alloy fragment (TiH **0.0022**, VH+ **0.0001**, VH0 **0.0037**, CrH **0.0008**, FeH
  **0.00003**, CrH CAS(5,5) **0.0475** mHa), nearly four orders of magnitude below the **~300 mHa** density-functional
  exchange-correlation spread, with a fixed-ansatz depth **4 to 14x** shallower than unitary coupled cluster. A 4-qubit
  hydrogen-like anchor returns **-2.0550466** Ha against the exact **-2.0550505** Ha (KX-L1-A17).
- **Measured quantum sensing, gate KX-L1-A22.** An in-winding NV-diamond magnetometer at **0.189 pT Hz^-1/2** (125 kHz,
  per-shot noise about 67 pT) resolves a **100 mT** superconducting-quench step at a per-shot signal-to-noise ratio of
  about **1.5e9**, single-shot detectable.
- **The classical frontier is cheaper, gates KX-L1-A16 / BR-SX-06.** A quantum-inspired matrix-product-state kinetic
  solver runs **21.2x** faster than the dense solve at bond dimension 7, is the only feasible method past bond dimension
  10, and reaches an L2 error of **2.2e-10** at bond dimension 16; classical optimization dominates to n=120 variables and
  QAOA shows no measured advantage.
- **The resource frontier, gates KX-L3-A6 / A2 / A7.** The linear collisionless kinetic operator is an early-fault-tolerant
  target (**11 to 19** logical qubits, 1e5 to 1e6 non-Clifford gates, about 2029); exact alloy electronic structure by
  phase estimation sits at **238** logical qubits and about 1e9 Toffoli gates; the HHL/QLSA equilibrium solve costs about
  **1.8e17** T-gates with read-in and read-out counted; and the nonlinear five-dimensional gyrokinetic problem remains a
  post-2035 target.

## The honest gate (two pre-registered negatives, kept)
1. **Noisy hardware shows no advantage.** Under a representative noise model the field-energy observable decoheres to the
   maximally-mixed floor 1/32 (about 0.031) within a few hundred two-qubit gates, and the damping signature is lost. The
   encoding is exact and the ideal circuit is correct, but present-day hardware cannot run it.
2. **NV sensitivity is forfeited in-vessel (KX-L3-A5).** The femto/pico-tesla sensitivity that makes NV magnetometry
   attractive as a plasma-edge diagnostic is lost in the reactor vessel, so the sensor is kept only as an in-winding
   quench precursor and is not claimed as an in-vessel plasma diagnostic.

A third limitation is kept: a restricted single-plus-double ADAPT pool stalls at **24 mHa** on the multireference
vacancy-defect limit, an order of magnitude above chemical accuracy.

## Contents of this package
```
KFE-097_README.md             this file
KFE-097_CITATION.cff          machine-readable citation
KFE-097_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-097_RELATED.md            human-readable interlink index
KFE-097_PROVENANCE.md         codes, canon anchor, firewall, v1->v2 changelog
KFE-097_REPRODUCE.md          environment + step-by-step re-run
KFE-097_DATA_DICTIONARY.md    field definitions for every data file
KFE-097_NOTICE.md             copyright + rights + no-competing-interests
KFE-097_LICENSE               Apache-2.0 (code / scripts)
KFE-097_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-097_CONTACT.md            public contact -> /contact
KFE-097_MANIFEST.txt          file list (generated)
KFE-097_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-097_public_anchors.json
data/     KFE-097_canonical_anchors.csv · KFE-097_landau.csv · KFE-097_dispersion.csv · KFE-097_noise.csv · KFE-097_vqe.csv · KFE-097_dft_vqe.csv · KFE-097_nv.csv · KFE-097_tensor.csv · KFE-097_qaoa.csv · KFE-097_resource.csv · KFE-097_roadmap.csv · KFE-097_gates.csv/.json
figures/  KFE-097_fig1_landau.{png,svg} · KFE-097_fig2_vqe.{png,svg} · KFE-097_fig3_resource.{png,svg} · KFE-097_figures_index.csv
scripts/  KFE-097_make_figures.py · KFE-097_verify_canon.py · KFE-097_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-097_make_figures.py        # regenerate all three figures from data/
python3 KFE-097_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property content, and no legal
or review meta. All numerical values are frozen public-canon anchors, each carrying its serial; the serials resolve in
the Physics De-Risking Register (KFE-001). The product lines are named by function: the breeder (Hyperion) is a neutron
source with a fuel mission and no net-electricity claim; the burner (Aegis and MetroVolt) is a separate machine. The
breeder centrepost (16.84 T) and the burner plug coil (26.49 T) are held distinct throughout. The circuit, chemistry and
baseline solves ran on a GPU high-performance-computing campaign; no hardware model or vendor is named, and no
compute-cost information is part of this record. The contribution is a set of validated encodings, a rigorous numerical
formulation, and an honest, dated resource map, not a claim of quantum advantage.

Contact: **https://www.kronosfusionenergy.com/contact**
