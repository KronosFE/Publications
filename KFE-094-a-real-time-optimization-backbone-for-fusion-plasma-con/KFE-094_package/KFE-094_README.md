# KFE-094: A Real-Time Optimization Backbone for Fusion Plasma Control

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.87.
DOI **10.5281/zenodo.24546929** (supersedes 10.5281/zenodo.22645899).
Author: P. I. Ford. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
Real-time control of a compact, high-power-density spherical tokamak is a constrained optimization that must be
solved to a certified answer inside each control period, every period. This record formalises the optimization
**backbone** that makes this tractable for the **Hyperion** breeder (design point I_p **9.66 MA**, Q **3.076**,
P_fus **85.04 MW**, negative triangularity **-0.30**, on-axis field **8 T**, centrepost peak field **16.84 T**) and
demonstrates three of its four engines at the kernel level, each derived as an explicit mathematical program:

- a **control-barrier quadratic program** that renders the operating set forward-invariant;
- a **reduced-basis (POD-Galerkin) kinetic solver** at the Schmidt-Eckart-Young-Mirsky-optimal error rate;
- a **coupled setpoint optimizer** that returns the admissible operating-current window under physical limits; and
- an **adjoint-sensitivity engine** that supplies the exact, parameter-dimension-independent gradients the other three
  consume.

This is a **presentation and packaging** release of the public baseline, with minor corrections to wording and stated values. Every public number is held exactly to the
frozen v1 deposit; nothing is re-derived, and no value is changed.

## The headline anchors (public canon)
- **Certified control-barrier QP, gate KX-L1-A13.** On a seeded perturbation ramp, the unclamped greedy loop reaches
  normalised beta **4.20** and violates the ceiling on **50/100** steps; the CBF-clamped loop holds a maximum
  **3.500** with minimum barrier value **+0.000** and **0/100** violations, using only a bounded, non-saturating command
  **u in [1.06, 1.25]** that never reaches the **0.5** floor. Forward invariance of the safe set is proven by a
  comparison-lemma argument (Theorem 1) and confirmed numerically; the barrier gain is **alpha = 2.0 s^-1**.
- **Reduced-basis kinetic solver, gate KX-L1-A16.** On a **128x64** Bhatnagar-Gross-Krook problem the relative error
  falls from **4.7e-3** at rank 4 to **2.9e-6** at rank 8 and **2.2e-10** at rank 16, the rank-8 solve carried in
  **0.1875 (~0.19x)** the dense storage. The accuracy-controlled speed-up scales as O(mn/r^2), the quantitative basis
  for the **~100x** real-time target at rank 8.
- **Coupled setpoint window, gate KX-L1-A21.** The admissible current window is **I_p in [8.779, 9.656] MA**: the
  fluence-limited upper edge (centrepost damage **18.85 dpa/fpy**) reproduces the design point **9.66 MA**, and the
  MHD edge (**q95 = 3.3**) sets the lower edge. The tritium floor (**1.87 kg/yr**) is non-binding across the window
  (minimum **3.17 kg/yr**).
- **Adjoint-sensitivity engine, gates SH-032 / SH-184.** The adjoint (reverse-mode) gradients match finite differences
  to better than **1e-3** in the infinity norm, at a cost independent of the parameter dimension (one forward plus one
  adjoint solve against P+1 forward solves for finite differences); the finite-difference error is minimised near
  **1e-8** and never reaches the adjoint's exactness.

The four engines sit in the eight-layer (**L0-L7**) Kronos control stack under a hard real-time latency budget:
solvers and governor above a sub-millisecond FPGA boundary with synchronised actuator gates below **10 us**, so the
optimization layers advise while the boundary enforces.

## The honest gate
The demonstrated kernels are at the **reduced-model level**: the control-barrier clamp is a one-dimensional,
design-point-anchored surrogate of the normalised-beta power-balance dynamics, and the reduced-basis result is on a
canonical Bhatnagar-Gross-Krook test problem rather than the full six-dimensional gyrokinetic field. The full-plant,
multivariable solvers are built to these demonstrated patterns and gated by the within-period acceptance tests; the
closed-form scalar clamp generalises to the multivariable QP only under the standard relative-degree-one assumption,
which higher-order barrier constructions relax at additional cost. Bridging from the demonstrated kernels to the full
plant is the acceptance-gated engineering sequence, not an in-scope claim.

## Contents of this package
```
KFE-094_README.md             this file
KFE-094_CITATION.cff          machine-readable citation
KFE-094_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-094_RELATED.md            human-readable interlink index
KFE-094_PROVENANCE.md         codes, canon anchor, firewall, v1->v2 changelog
KFE-094_REPRODUCE.md          environment + step-by-step re-run
KFE-094_DATA_DICTIONARY.md    field definitions for every data file
KFE-094_NOTICE.md             copyright + rights + no-competing-interests
KFE-094_LICENSE               Apache-2.0 (code / scripts)
KFE-094_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-094_CONTACT.md            public contact -> /contact
KFE-094_MANIFEST.txt          file list (generated)
KFE-094_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-094_public_anchors.json
data/     KFE-094_canonical_anchors.csv · KFE-094_cbf_clamp.csv · KFE-094_reduced_basis.csv · KFE-094_setpoint_window.csv · KFE-094_adjoint_check.csv · KFE-094_latency_budget.csv · KFE-094_backbone.csv · KFE-094_gates.csv/.json
figures/  KFE-094_fig1_cbf_clamp.{png,svg} · KFE-094_fig2_reduced_basis.{png,svg} · KFE-094_fig3_setpoint_window.{png,svg} · KFE-094_figures_index.csv
scripts/  KFE-094_make_figures.py · KFE-094_verify_canon.py · KFE-094_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-094_make_figures.py        # regenerate all three figures from data/
python3 KFE-094_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property content, and no legal
or review meta. All numerical values are frozen public-canon anchors, each carrying its serial; the serials resolve in
the Physics De-Risking Register (KFE-001). The product lines are named by function: the breeder (Hyperion) is the
machine this backbone is anchored to, with a fuel mission and no net-electricity claim; the same four engines close the
loop on the separate D-3He tandem-mirror burner with its own frozen anchors. The breeder centrepost (16.84 T) and the
burner plug coil (26.49 T) are held distinct throughout. The reduced-basis, adjoint and setpoint solves ran on a GPU
high-performance-computing campaign; no hardware model or vendor is named, and no compute-cost information is part of
this record. Economics are reported separately and are not part of this deposit.

Contact: **https://www.kronosfusionenergy.com/contact**
