# KFE-099: Quantum Machine-Learning Surrogates, Entanglement-Enhanced Magnetometry and Fault-Tolerant Resource Estimates for Fusion

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.92.
DOI **10.5281/zenodo.24546941** (supersedes 10.5281/zenodo.22645905).
Authors: P. I. Ford, R. J. Weggel, C. F. Weggel. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
A **resource-honest** map of where the quantum toolbox helps a compact spherical-tokamak breeder (Hyperion) and its
D-3He tandem-mirror burner, and where it does not, formalised as three coupled estimation problems and computed on a
single GPU high-performance-computing campaign. The framing is achievement-first and resource-honest: reporting where a
quantum method does not help is the deliverable, and it is what keeps a fusion roadmap honest.

This is a **presentation and packaging** release of the public baseline, with minor corrections to wording and stated values. Every public number is held exactly to the
frozen v1 deposit; nothing is re-derived, and no value is changed.

## The headline anchors (public canon)
- **Front A, quantum machine learning (BR-SX-08).** A quantum-kernel transport classifier has its AUC **fall** with
  encoding width, **0.817** at four qubits to **0.691** at eight (noiseless statevector), the signature of exponential
  kernel concentration; the off-diagonal Gram variance concentrates as exp(-gamma n) and resolving it costs an
  exponential shot budget. At a realistic **37**-logical-qubit problem (8.5e3 T-gates per circuit) a classical Gram
  (at most **0.09 s**) beats the simulated quantum kernel (at least **48 s**), and the fault-tolerant projection is
  **9 to 11** orders of magnitude slower. A classical neural-operator surrogate is the correct engineering choice.
- **Front B, quantum-enhanced sensing (KX-L1-A18, KX-L1-A22, KX-L3-A5).** From the quantum Fisher information the
  standard quantum limit scales as N^(-1/2) and the Heisenberg limit as N^(-1), so the entanglement gain is sqrt(N); at
  **100** probes a factor of ten. The entanglement-advantage knee sits at a normalised signal **sigma* = 0.14**. Every
  Kronos in-bore diagnostic sits **below** the knee, where entanglement buys only **+0.00077** AUC; only above-knee
  error-field mapping rewards a Heisenberg-limited protocol, carrying the sensitivity from **5.7e-7** to **5.7e-8** T.
  For the breeder centrepost at **16.84 T**, an NMR/EPR probe is the absolute monitor (at or below 1 ppm, the 1.68 mT
  task), a SQUID and an NV-diamond ensemble (about 1 pT per root hertz, gyromagnetic ratio **28.03 GHz/T**) carry the
  about 1 mT quench precursor. The centrepost is kept formally distinct from the **26.49 T** burner plug coil.
- **Front C, fault-tolerant resource estimates (KX-L3-A6, KX-L3-A7).** A **50**-row resource ledger recomputed from the
  Grover iteration count and the surface-code footprint with **zero discrepancy**. One dated near-term niche: linear
  Vlasov kinetics at **11 to 19** logical qubits around **2029**. Nonlinear five-dimensional gyrokinetics is beyond
  **2035** (1e9 to 1e13 T-gates); exact alloy/REBCO phase estimation needs about **238** logical qubits and about 1e9
  Toffoli gates; the HHL equilibrium solve reaches about **1e17** T-gates (calibration-only); fleet-scale Grover search
  is **never** practical (**1.8e18** iterations).
- **Two classical wins (KX-L1-A17, BR-SX-07, KX-L1-A16).** A materials variational eigensolver reproduces a model ground
  state to **3.9e-6** Ha and reaches chemical accuracy on 3d alloy fragments (Ti, V, Cr, Fe) with **4 to 14x** shallower
  circuits than unitary coupled cluster (no advantage claimed, a calibration tool); a tensor-network kinetic solver
  compresses the distribution function to **2.2e-10** at bond rank 16 and **0.19x** dense storage. Both run today on the
  classical campaign.

## The honest bottom line
Nothing on the design critical path waits on quantum hardware. The single open item is **temporal, not technical**: the
near-term niche depends on vendor logical-qubit milestones referenced from public roadmaps and carrying slippage risk;
the 2029 date is a reference window re-checked at each annual review, not a Kronos commitment, and because no design
decision depends on it, slippage changes only the benchmark schedule, not the machine.

## Contents of this package
```
KFE-099_README.md             this file
KFE-099_CITATION.cff          machine-readable citation
KFE-099_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-099_RELATED.md            human-readable interlink index
KFE-099_PROVENANCE.md         codes, canon anchor, firewall, v1->v2 changelog
KFE-099_REPRODUCE.md          environment + step-by-step re-run
KFE-099_DATA_DICTIONARY.md    field definitions for every data file
KFE-099_NOTICE.md             copyright + rights + no-competing-interests
KFE-099_LICENSE               Apache-2.0 (code / scripts)
KFE-099_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-099_CONTACT.md            public contact -> /contact
KFE-099_MANIFEST.txt          file list (generated)
KFE-099_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-099_public_anchors.json
data/     KFE-099_canonical_anchors.csv · KFE-099_qml_scaling.csv · KFE-099_gram_time.csv · KFE-099_sensors.csv ·
          KFE-099_knee.csv · KFE-099_sql_hl.csv · KFE-099_ftqc_ledger.csv · KFE-099_chemistry.csv · KFE-099_tensor.csv ·
          KFE-099_track.csv · KFE-099_gates.csv/.json
figures/  KFE-099_fig1_qml.{png,svg} · KFE-099_fig2_sensing.{png,svg} · KFE-099_fig3_ftqc.{png,svg} ·
          KFE-099_figures_index.csv
scripts/  KFE-099_make_figures.py · KFE-099_verify_canon.py · KFE-099_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-099_make_figures.py        # regenerate all three figures from data/
python3 KFE-099_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property content, and no legal
or review meta. All numerical values are frozen public-canon anchors, each carrying its serial; the serials resolve in
the Physics De-Risking Register (KFE-001). The product lines are named by function: the breeder (Hyperion) is the
neutron-producing machine whose magnets this sensing chain serves, with a fuel mission and no net-electricity claim; the
burner (Aegis and MetroVolt) is a separate machine. The breeder centrepost (16.84 T) and the burner plug coil (26.49 T)
are held distinct throughout. The statevector and sweep solves ran on a GPU high-performance-computing campaign; no
hardware model or vendor is named, and no compute-cost information is part of this record. Economics, siting and
service-level content are reported separately and are not part of this deposit.

Contact: **https://www.kronosfusionenergy.com/contact**
