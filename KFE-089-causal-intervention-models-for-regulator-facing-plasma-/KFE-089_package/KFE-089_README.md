# KFE-089: Causal Intervention Models for Regulator-Facing Plasma Control

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.82.
DOI **10.5281/zenodo.24546921** (supersedes 10.5281/zenodo.22645825).
Author: P. I. Ford. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
A controller that holds a nuclear plasma must answer, on every cycle, two questions a regulator will ask: **what will
this action do**, and **why did you take it**. Both are causal questions, and a control action is not an observation but
an **intervention**. This record makes the causal structure of the Kronos digital twin of the **Hyperion** breeder
explicit: its nodes are physical states, its edges are the physics couplings, and its mechanisms are physics operators,
so a control action is an executable do-calculus intervention `do(u)` whose interventional distribution the twin computes
directly, and every decision carries a gradient-based attribution to the states that drove it. The paper writes the
structural causal model, the truncated-factorisation identity, the control-barrier quadratic program that certifies the
intervention, and the integrated-gradient and Sobol attributions as explicit equations, and demonstrates three
subsystems to pre-registered acceptance.

This is a **presentation and packaging** release of the public baseline, with minor corrections to wording and stated values. Every public number is held exactly to the
frozen v1 deposit; nothing is re-derived, and no value is changed.

## The headline anchors (public canon)
- **A certified intervention, gate KX-L1-A13.** The certified `do(u)` clamp on the normalised pressure
  (`u` in **[1.061, 1.250]**) caps the normalised pressure at the safety barrier **3.500** with **0 of 100** barrier
  crossings and a certified minimum barrier value **h_min = +0.000** (forward invariance), against a maximum of
  **4.200** and **50 of 100** crossings without intervention (h_min = **-0.700**). The applied command never reaches the
  actuator floor **0.5**, so the certificate is not authority-limited on this sequence. The design point reproduces at
  Q **3.076**, P_fus **85.04 MW**, normalised pressure **1.532**, stored energy **16.06 MJ**, confinement time
  **0.358 s**.
- **The differentiable mechanisms the explanations are read from, gates KX-L1-A11 / A12 / A20.** A physics-informed
  equilibrium operator reconstructs the poloidal flux to RMS **0.139%** of range against a free-boundary Grad-Shafranov
  reference (target **< 1%**, prior **1.79%**, operator residual **0.32%**, maximum **4.39%** at the X-point) at a
  **2877x** speedup (**0.87 ms** vs about **2.5 s**); a graph-network state estimator reaches AUC **0.980**, above the
  single-channel matched filters (**0.917** strain-rate, **0.977** magnetization), with TPR **0.729** at a **1%**
  false-positive rate; the fused precursor is **0.992** and is reproduced across implementations to five significant
  figures (**0.99166** vs **0.99165**).
- **Population-level causal attribution, gate KX-L1-A5.** A variance-based (Sobol) decomposition over a **40,000**-sample
  ensemble assigns **88.5%** of the breeder-Q variance to the confinement factor H_98 first-order
  (S1 = **0.885**, S_T = **0.905**); the core ion temperature is a distant second (**0.116**, **0.184**) and the tritium
  output is governed by the breeding ratio (**0.628**, **0.685**). The ensemble is calibrated: the anchor Q = **3.076**
  sits inside the 5th/95th band **1.34 to 8.51** about a mean **3.847**, and the confinement posterior is
  H_98 = **1.007** plus or minus **0.030**.
- **The safety case as a causal object, gate KX-L1-A13.** Each independent prevention barrier of the hazard bow-tie is a
  do-intervention that severs a path to the loss-of-control top event; with every barrier active the mutilated graph
  d-separates the threats from the top event, so no single failure crosses the tie. This is the truncated factorisation
  applied to the safety graph rather than the control graph.

## The honest gate
One honest gate bounds the claims. The interventions are validated against the twin and the attributions against the
mechanisms they explain, all at **reduced-order, design-point-anchored** fidelity: the normalised-pressure dynamics are a
one-dimensional surrogate, and the state-estimator ROC is computed on synthetic signals. The one confirming step is a
**hardware-in-the-loop audit** that replays live decisions against as-built diagnostics and checks each logged
attribution against the mechanism that produced it. Whole-set Hamilton-Jacobi reachability and a Simplex
runtime-assurance layer are the defined assurance-grade rungs above the demonstrated per-step forward invariance. The
per-decision explainer runs now at **twin-testable maturity** and is carried at **advisory authority** until that audit
is complete; full command authority remains gated on it.

## Contents of this package
```
KFE-089_README.md             this file
KFE-089_CITATION.cff          machine-readable citation
KFE-089_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-089_RELATED.md            human-readable interlink index
KFE-089_PROVENANCE.md         codes, canon anchor, firewall, v1->v2 changelog
KFE-089_REPRODUCE.md          environment + step-by-step re-run
KFE-089_DATA_DICTIONARY.md    field definitions for every data file
KFE-089_NOTICE.md             copyright + rights + no-competing-interests
KFE-089_LICENSE               Apache-2.0 (code / scripts)
KFE-089_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-089_CONTACT.md            public contact -> /contact
KFE-089_MANIFEST.txt          file list (generated)
KFE-089_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-089_public_anchors.json
data/     KFE-089_canonical_anchors.csv · KFE-089_clamp.csv · KFE-089_barrier.csv · KFE-089_equilibrium.csv · KFE-089_detection.csv · KFE-089_sobol.csv · KFE-089_posterior.csv · KFE-089_gates.csv/.json
figures/  KFE-089_fig1_clamp.{png,svg} · KFE-089_fig2_sobol.{png,svg} · KFE-089_fig3_detection.{png,svg} · KFE-089_figures_index.csv
scripts/  KFE-089_make_figures.py · KFE-089_verify_canon.py · KFE-089_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-089_make_figures.py        # regenerate all three figures from data/
python3 KFE-089_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property content, and no legal
or review meta. All numerical values are frozen public-canon anchors, each carrying its serial; the serials resolve in
the Physics De-Risking Register (KFE-001). The product lines are named by function: the breeder (Hyperion) is the machine
this control layer serves, a neutron source with a fuel mission and no net-electricity claim; the burner (Aegis and
MetroVolt) is a separate machine. The breeder centrepost (16.84 T) and the burner plug coil (26.49 T) are held distinct
throughout. The surrogates were trained and evaluated on a GPU high-performance-computing campaign; no hardware model or
vendor is named, and no compute-cost information is part of this record. Economics, siting and service-level content are
reported separately and are not part of this deposit.

Contact: **https://www.kronosfusionenergy.com/contact**
