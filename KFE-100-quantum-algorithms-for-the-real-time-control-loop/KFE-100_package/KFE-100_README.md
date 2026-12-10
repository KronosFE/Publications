# KFE-100: Quantum Algorithms for the Real-Time Control Loop

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.93.
DOI **10.5281/zenodo.24546942** (supersedes 10.5281/zenodo.22645925).
Authors: P. I. Ford, G. L. Kulcinski. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
A designed, resource-honest quantum-algorithm stack for the real-time control loop of the **Hyperion** breeder, with
an explicit accounting of where a quantum *computer* (as distinct from a quantum sensor) could accelerate the loop, and
where it provably could not. Four control-loop tasks are written as formal quantum problems: an HHL-class linear solver
for live Grad-Shafranov equilibrium reconstruction; a quantum-kernel state-estimator for disruption and
runaway-electron precursors; a Hamiltonian simulation of edge and scrape-off-layer turbulence for a predictive
detachment controller; and a quantum-ML surrogate for live transport prediction. Each is placed against the classical
frontier through an explicit **advantage inequality**.

The headline result is a **negative** one and it is stated once, verbatim: there is no measured quantum advantage on
these control problems today. The quantum-ML classifier *loses* discriminating power as it scales, with the area under
the ROC falling from **0.817** at four qubits to **0.691** at eight (the calibrated signature of exponential kernel
concentration), and a fault-tolerant kernel evaluation is **9 to 11 orders of magnitude** slower than the classical
route. The control loop stays classical and authoritative; the working quantum element is a demonstrated in-winding
NV-diamond sensor; the solver-class designs are staged behind an explicit acceptance bar.

This is a **presentation and packaging** release of the public baseline, with minor corrections to wording and stated values. Every public number is held exactly to the
frozen v1 deposit; nothing is re-derived, and no value is changed.

## The headline anchors (public canon)
- **The designed stack (BR-QX-01 / 03 / 05 / 06).** HHL / QLSA equilibrium reconstruction, quantum-kernel disruption
  state-estimation, and edge-turbulence Hamiltonian simulation are fault-tolerant-gated designs; the quantum-ML
  transport surrogate is the one component characterizable today.
- **The measured no-advantage result (BR-SX-08).** The quantum-ML classifier AUC falls from **0.817** (four qubits) to
  **0.691** (eight qubits); a fault-tolerant kernel evaluation is **9 to 11 orders of magnitude** slower than the
  classical route. The decay is the calibrated signature of exponential kernel concentration, at a per-qubit variance
  decay **alpha about 0.14**.
- **Fault-tolerant resource estimates (KX-L3).** A linearised kinetic instance needs **11 to 19** logical qubits
  (KX-L3-A6); the six-dimensional kinetic encoding **about 44** logical qubits and **about 19 days** of single-instance
  runtime (KX-L3-A1); the alloy-chemistry QPE reference **about 238** logical qubits and **about 12 days** (KX-L3-A2);
  and a full-field Grad-Shafranov solve is on the order of **1e17** Toffoli-equivalent T-gates (KX-L3), twelve orders of
  magnitude beyond the sub-millisecond loop budget at an optimistic magic-state throughput of 1e8 per second.
- **The classical frontier the quantum route must beat (KX-L1-A16).** Geometric multigrid solves the sparse elliptic
  equilibrium system in work linear in the degrees of freedom, a sub-millisecond neural-operator surrogate reconstructs
  the flux in control latency, and a quantum-inspired matrix-product-state solver delivers a **21.2x** acceleration of
  the reference kinetic solve at bond dimension 7. These, not a quantum computer, are the near-term accelerators.
- **The demonstrated quantum element (KX-L1-A22).** An in-winding NV-diamond magnetometer resolves a magnet-quench
  precursor at **0.189 pT Hz^-1/2** over a **125 kHz** bandwidth. The productive near-term quantum contribution to the
  loop is already identified and demonstrated, and it is a sensor, not a solver.
- **The staged roadmap (KX-L3-A7).** The classical HPC loop is authoritative through first plasma; early fault-tolerant
  linear kinetics is placed at about 2029; nonlinear five-dimensional gyrokinetics is placed beyond 2035. Solver-class
  algorithms are admitted to the loop only when they clear the advantage inequality.

## The honest gate
One gate bounds the solver-class claims: the HHL equilibrium reconstruction, the disruption state-estimation, and the
edge-turbulence Hamiltonian simulation all require fault-tolerant quantum hardware at a logical-qubit scale (tens for the
kinetic instances) that does not yet exist, so they remain resource-scoped designs rather than running components. The
one component measured today, the quantum-ML surrogate, is shown not to help. A program that reports only its designs
overstates its position; one that reports only the negative understates a real staged asset. Reporting both is the point.

## Contents of this package
```
KFE-100_README.md             this file
KFE-100_CITATION.cff          machine-readable citation
KFE-100_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-100_RELATED.md            human-readable interlink index
KFE-100_PROVENANCE.md         codes, canon anchor, firewall, v1->v2 changelog
KFE-100_REPRODUCE.md          environment + step-by-step re-run
KFE-100_DATA_DICTIONARY.md    field definitions for every data file
KFE-100_NOTICE.md             copyright + rights + no-competing-interests
KFE-100_LICENSE               Apache-2.0 (code / scripts)
KFE-100_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-100_CONTACT.md            public contact -> /contact
KFE-100_MANIFEST.txt          file list (generated)
KFE-100_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-100_public_anchors.json
data/     KFE-100_canonical_anchors.csv · KFE-100_qml.csv · KFE-100_resource.csv · KFE-100_advantage.csv · KFE-100_condition.csv · KFE-100_tgate.csv · KFE-100_roadmap.csv · KFE-100_gates.csv/.json
figures/  KFE-100_fig1_qml_scaling.{png,svg} · KFE-100_fig2_resource.{png,svg} · KFE-100_fig3_advantage.{png,svg} · KFE-100_figures_index.csv
scripts/  KFE-100_make_figures.py · KFE-100_verify_canon.py · KFE-100_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-100_make_figures.py        # regenerate all three figures from data/
python3 KFE-100_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property content, and no legal
or review meta. All numerical values are frozen public-canon anchors, each carrying its serial; the serials resolve in
the Physics De-Risking Register (KFE-001). The product lines are named by function: the breeder (Hyperion) is the machine
this control loop serves, with a fuel mission and no net-electricity claim; the burner (Aegis and MetroVolt) is a
separate machine. The breeder centrepost (16.84 T) and the burner plug coil (26.49 T) are held distinct. Every number
was produced on a GPU high-performance-computing campaign; no hardware model or vendor is named, and no compute-cost
information is part of this record. Economics and roadmap economics are reported separately and are not part of this
deposit. The code family is published at **https://github.com/KronosFE/kronos-quantum**.

Contact: **https://www.kronosfusionenergy.com/contact**
