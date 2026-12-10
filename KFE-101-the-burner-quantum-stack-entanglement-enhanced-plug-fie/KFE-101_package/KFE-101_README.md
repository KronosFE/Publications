# KFE-101: The Burner Quantum Stack

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.94.
DOI **10.5281/zenodo.24546943** (supersedes 10.5281/zenodo.22645927).
Author: P. I. Ford. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
A formal treatment, and a measured gate, for the two hard real-time problems of the Kronos **burner**, a D-3He tandem
magnetic mirror: reading the plug and mirror-throat fields accurately, and solving the velocity-space burn kinetics fast
enough to control. For **sensing**, plug-field diagnosis is cast as a quantum parameter-estimation problem; the
standard-quantum-limit and Heisenberg scalings follow from the quantum Fisher information, and the decision boundary at
which entanglement earns its complexity is located at a normalised diagnostic-noise knee of **0.1386**. For
**simulation**, the bounce-averaged Fokker-Planck burn operator is written and discretised, and its quantum-simulation
encoding (Carleman linearisation into a block-encoded generator advanced by qubitised Hamiltonian simulation) is given
with an honest logical-qubit and T-count estimate. The deliverable is a demonstrated classical-quantum sensor, a
resource-scoped design for each quantum component, and an explicit, measured rule for when either becomes worth building.

This is a **presentation and packaging** release of the public baseline, with minor corrections to wording and stated values. Every public number is held exactly to the
frozen v1 deposit; nothing is re-derived, and no value is changed. The resource-honest posture of the source, the
measured sub-knee null result and the fault-tolerant boundary, is kept in full.

## The headline anchors (public canon)
- **The plug field is read with orders of margin, gate KX-L1-A22.** A demonstrated single-nitrogen-vacancy (NV) ensemble
  magnetometer reaches **0.189 pT per root hertz** at a **125 kHz** readout bandwidth, from the ensemble Ramsey
  sensitivity with a conservative in-service chip. The **5.50 to 17.0 T** plug and mirror-throat fields and the roughly
  100 mT quench precursor stand nine to twelve orders of magnitude above that floor.
- **The metrological headroom, gate KX-L1-A18.** The standard-quantum-limit (N^-1/2) and Heisenberg (N^-1) branches
  follow from the quantum Cramer-Rao bound; anchored at N=100 and tau=1 us they give engineering floors of **5.7e-7 T**
  (SQL) and **5.7e-8 T** (Heisenberg). The square-root-of-N ratio is the entire metrological prize of entanglement.
- **The entanglement noise knee, gate BR-SX-08.** Casting live plug diagnosis as a binary detection problem, the
  entanglement classification gain has a knee at a normalised diagnostic noise of **0.1386**. Every Kronos plug
  diagnostic operates far below the knee (normalised noise of order 1e-3), where the directly measured entanglement
  benefit is **+0.00077 AUC**, indistinguishable from zero. The quantum-machine-learning surrogate shows the same
  no-advantage trend (AUC 0.817 to 0.691 from 4 to 8 qubits).
- **The classical solver holds the burn, gates BU-L1-A1 / KX-L1-A5-BU.** A conservative finite-volume discretisation of
  the bounce-averaged Fokker-Planck burn operator reproduces the frozen anchor **Q_E = 1.318** (P_fus **4298.5 MW**,
  f_n **5.44%**, phi_i **248.75 keV**, eta **0.70** (design basis; 0.49 floor)) to the reported precision, and a 4e4-sample global UQ returns
  **Q_E = 1.317 plus or minus 0.14** with P(Q_E greater than 1) = **1.0**. This classical solver is the authoritative
  burn-control baseline.
- **The quantum kinetic solver is a boundary, gates BR-SX-06 / KX-L3-A1 / KX-L3-A2.** Carleman linearisation and block
  encoding compress the velocity state to **log2 N** logical qubits, but the non-Clifford cost of a control-relevant
  instance lands in the bounded **1e19 to 1e23 T-gate** envelope, which requires fault-tolerant error correction. The
  sharpened offline anchors are an HHL-class equilibrium solve at about **1e17 T-gates**, a six-dimensional kinetic
  Hamiltonian simulation at about **44 logical qubits** and about **19 days**, and a materials electronic-structure solve
  at about **238 logical qubits** and about **12 days**. The qubit counts are modest; the binding constraint is circuit
  depth, that is runtime.

## The honest posture
The stack delivers a working sensor and solver now, two rigorously specified quantum designs, and an explicit, measured
rule, the noise knee and the fault-tolerant boundary, for when either quantum component becomes worth building. Each
quantum component (the entanglement-enhanced sensor BU-QX-01 and the quantum kinetic solver BU-QX-02) is admitted to
control authority only by clearing its pre-registered acceptance test against the authoritative classical baseline; until
then the deterministic clamp, the classical solver and the demonstrated NV sensor own the burn-control loop.

## Contents of this package
```
KFE-101_README.md             this file
KFE-101_CITATION.cff          machine-readable citation
KFE-101_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-101_RELATED.md            human-readable interlink index
KFE-101_PROVENANCE.md         codes, canon anchor, firewall, v1->v2 changelog
KFE-101_REPRODUCE.md          environment + step-by-step re-run
KFE-101_DATA_DICTIONARY.md    field definitions for every data file
KFE-101_NOTICE.md             copyright + rights + no-competing-interests
KFE-101_LICENSE               Apache-2.0 (code / scripts)
KFE-101_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-101_CONTACT.md            public contact -> /contact
KFE-101_MANIFEST.txt          file list (generated)
KFE-101_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-101_public_anchors.json
data/     KFE-101_canonical_anchors.csv - KFE-101_metrology.csv - KFE-101_knee.csv - KFE-101_resources.csv - KFE-101_fuel.csv - KFE-101_sensing.csv - KFE-101_gates.csv/.json
figures/  KFE-101_fig1_metrology.{png,svg} - KFE-101_fig2_knee.{png,svg} - KFE-101_fig3_resources.{png,svg} - KFE-101_figures_index.csv
scripts/  KFE-101_make_figures.py - KFE-101_verify_canon.py - KFE-101_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-101_make_figures.py        # regenerate all three figures from data/
python3 KFE-101_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property content, and no legal
or review meta. No economic, cost, or budget quantity is computed anywhere. All numerical values are frozen public-canon
anchors, each carrying its serial; the serials resolve in the Physics De-Risking Register (KFE-001). The product lines
are named by function: the burner is a D-3He tandem magnetic mirror; the engineering gain Q_E = 1.318 is its
recirculation-resolved figure of merit, and the burn is predominantly charged-particle (neutron fraction 5.44%). The
burner plug coil (26.49 T) and the breeder centrepost (16.84 T) are two distinct magnets, cited together only to keep
them separate; the breeder has a fuel mission and no net-electricity claim. All quantum and classical runs were carried
out on a GPU high-performance-computing campaign; no hardware model or vendor is named. The KODEX code family for this
quantum work is published at **https://github.com/KronosFE/kronos-quantum**.

Contact: **https://www.kronosfusionenergy.com/contact**
