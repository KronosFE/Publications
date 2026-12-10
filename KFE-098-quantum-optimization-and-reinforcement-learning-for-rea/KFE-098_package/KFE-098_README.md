# KFE-098: Quantum Optimization and Reinforcement Learning for Real-Time Plasma Control

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.91.
DOI **10.5281/zenodo.24546940** (supersedes 10.5281/zenodo.22645903).
Authors: P. I. Ford, G. L. Kulcinski. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
A formal treatment, and a **pre-registered negative on quantum advantage**, for the combinatorial-optimization
problems inside the real-time control cycle of the **Hyperion** breeder. Three problems recur across breeder design
and operation and each maps to a quadratic-unconstrained-binary-optimization (QUBO) problem: pulse-cadence scheduling
(a number-partitioning Ising model), blanket layout (a penalty-embedded assignment), and the control-relevant case,
coil-current / actuator scheduling, built on the free-boundary equilibrium shape-response Jacobian. Each is mapped to
two fault-tolerant primitives: a depth-three quantum approximate optimization ansatz (QAOA, p = 3) and a
Durr-Hoyer Grover minimum-finder. The deliverable is the honest, resource-grounded map of where quantum computing
does, and does not, pay for real-time fusion control.

This is a **presentation and packaging** release of the public baseline, with minor corrections to wording and stated values. Every public number is held exactly to the
frozen v1 deposit; nothing is re-derived, and no value is changed. The "without claimed advantage" honesty of the
source is kept in full.

## The headline anchors (public canon)
- **Fault-tolerant footprints in logical qubits and T-gates, gates KX-L3-A3 / KX-L3-A6.** At the frozen breeder design
  point (I_p **9.66 MA**, Q **3.076**, P_fus **85.04 MW**, triangularity **-0.30**, B_0 **8 T**, centrepost
  **16.84 T**) the design-scale QUBOs need **23 to 61** logical qubits and **5e3 to 5.5e7** T-gates, and the fleet /
  long-horizon cases **125** logical qubits. The physical count is **2 d^2** per logical qubit; even at the minimal
  distance d = 3 that is at least **414 to 1,098** physical qubits at design scale. A **50**-row resource table is
  recomputed from the Durr-Hoyer (**1.6***sqrt(2^n)) and surface-code formulas.
- **The resource boundary at fleet scale, gate KX-L3-A6.** A fleet-scale (**n = 120**) Grover minimum-finder, the
  only formulation carrying a provable quadratic speedup, needs **1.8e18** sequential oracle calls and **1.2e23**
  T-gates. The binding constraint is the non-Clifford time, not the qubit space; a boundary, not a route.
- **Classical dominance and the exact-solve regime, gate BR-SX-06.** Classical simulated annealing matches or beats
  QAOA on all three breeder QUBOs out to **n = 120** variables. Below the exact-to-heuristic crossover at
  **n = 12 to 16**, exhaustive enumeration returns the certified global optimum in **0.03 to 292 s** of wall time.
  The depth-three QAOA approximation ratio plateaus at **0.90 to 0.95**, and optimality is unverifiable past the
  statevector wall at **n = 24** (about **0.27 GB** at n=24, **17 GB** at n=30).
- **The control-relevant QUBO, gate BR-QX-02 / KX-L1-A21.** The coil-current / actuator-scheduling QUBO holds the
  plant inside the validated plasma-current band **8.78 to 10.73 MA** across q95 = 3.3 to 2.7, bracketing the
  **9.66 MA** anchor; it is solved classically at control latency by the real-time optimization backbone.
- **The quantum-RL benchmark gate, gates BR-QX-04 / KX-L3-A7.** Variational quantum reinforcement learning for shape
  and vertical-position control is posed as a constrained Markov decision process inside a control-barrier-certified
  safe set; a quantum policy is admitted to command authority only if it meets or beats the classical controller at
  equal wall-clock with the safety filter inviolate. It is placed on a dated schedule against an early fault-tolerant
  window about **2029** (plus or minus 2 years, **11 to 19** logical qubits); large fault-tolerant computation stays
  on the far side of **2035**, and the fleet-scale Grover QUBO is never practical.

## The honest posture
The QUBO encodings are the deliverable: they are the interface through which any future quantum advantage would arrive,
and their fault-tolerant footprints are now known to the logical qubit and the T-gate. The advantage claim is the
pre-registered negative: at the scales that matter, classical methods win today, and establishing precisely where the
crossover sits, and what hardware would move it, is itself the point, because it tells the program which parts of the
control stack should, and should not, wait on quantum computing. Nothing on the breeder control critical path waits on
quantum computing.

## Contents of this package
```
KFE-098_README.md             this file
KFE-098_CITATION.cff          machine-readable citation
KFE-098_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-098_RELATED.md            human-readable interlink index
KFE-098_PROVENANCE.md         codes, canon anchor, firewall, v1->v2 changelog
KFE-098_REPRODUCE.md          environment + step-by-step re-run
KFE-098_DATA_DICTIONARY.md    field definitions for every data file
KFE-098_NOTICE.md             copyright + rights + no-competing-interests
KFE-098_LICENSE               Apache-2.0 (code / scripts)
KFE-098_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-098_CONTACT.md            public contact -> /contact
KFE-098_MANIFEST.txt          file list (generated)
KFE-098_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-098_public_anchors.json
data/     KFE-098_canonical_anchors.csv · KFE-098_qubo.csv · KFE-098_tgate.csv · KFE-098_walltime.csv · KFE-098_resources.csv · KFE-098_roadmap.csv · KFE-098_gates.csv/.json
figures/  KFE-098_fig1_qubo.{png,svg} · KFE-098_fig2_tgate.{png,svg} · KFE-098_fig3_crossover.{png,svg} · KFE-098_figures_index.csv
scripts/  KFE-098_make_figures.py · KFE-098_verify_canon.py · KFE-098_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-098_make_figures.py        # regenerate all three figures from data/
python3 KFE-098_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property content, and no legal
or review meta. No economic, cost, or budget quantity is computed anywhere. All numerical values are frozen
public-canon anchors, each carrying its serial; the serials resolve in the Physics De-Risking Register (KFE-001). The
product lines are named by function: the breeder (Hyperion) is the machine this control work serves, with a fuel
mission and no net-electricity claim; the burner (Aegis and MetroVolt) is a separate machine, cited only to keep the
two magnets distinct. The breeder centrepost (16.84 T) and the burner plug coil (26.49 T) are held distinct
throughout. All quantum and classical runs were carried out on a GPU high-performance-computing campaign; no hardware
model or vendor is named. The KODEX code family for this quantum work is published at
**https://github.com/KronosFE/kronos-quantum**.

Contact: **https://www.kronosfusionenergy.com/contact**
