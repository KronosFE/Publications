# KFE-081: Model-Predictive Burn Control Inside a Certified Safe Envelope

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.74.
DOI **10.5281/zenodo.24546908** (supersedes 10.5281/zenodo.22645807).
Author: P. I. Ford. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
A burn controller for the compact spherical-tokamak **breeder (Hyperion)** that places a model-predictive performance
layer **inside a certified safe envelope**. A burn controller has two duties that pull against each other: hold the
fusion gain at its set-point against disturbances, and never let the plasma cross a stability limit. The first is a
performance problem, well suited to model-predictive control (MPC); the second is a safety problem, and a controller
merely tuned to stay clear of a limit offers no guarantee that it always will. We separate the two by construction: a
control-barrier-function (CBF) safety layer renders the safe set mathematically forward-invariant, and a
receding-horizon controller optimises freely for tracking inside that guaranteed-safe envelope, its every proposed
command filtered through the certificate before it acts. Safety is a structural property of the architecture, not a
property of how well the performance layer is tuned.

This is a **presentation and packaging** release of the public baseline, with minor corrections to wording and stated values. Every public number is held exactly to the
frozen v1 deposit; nothing is re-derived, and no value is changed.

## The headline anchors (public canon)
- **Design point, gate BR-L1-A1.** Q **3.076** (reduced-order 3.0763), P_fus **85.04 MW**, I_p **9.66 MA**,
  beta_N,0 **1.532**, B_0 **8.0 T**, elongation kappa **2.0**, triangularity delta **-0.30**, major radius R_0
  **1.20 m**, aspect ratio A **2.5**, tau_E **0.358 s**, H98 **1.000**, stored energy W **16.06 MJ**.
- **Certified safe envelope, gate KX-L1-A13.** With the barrier h = 3.5 - beta_N and class-K gain alpha = **2.0** per
  second, the CBF clamp renders {beta_N <= 3.5} forward-invariant. Against a seeded disturbance that drives an
  unclamped greedy controller (u 1.25) to beta_N **4.200** and across the barrier on **50 of 100** steps (min h
  **-0.700**), the clamp holds beta_N <= **3.500** with min h **+0.000** and **0 of 100** violations, using authority
  u = H98 in **[1.061, 1.250]** and never reaching the floor u_min **0.5**: the certificate is not authority-limited on
  this sequence.
- **Monte-Carlo verification, gate KX-L1-A13.** Over **3000 of 3000** adversarial over-limit requests the closed-form
  projection intercepts every one, **0 escapes** across **150,000** closed-loop steps (3000 episodes of 50 steps), with
  the barrier margin h = 3.5 - beta_N non-negative throughout (minimum **+0.301**).
- **Transport predictor, gate BR-L2-A12.** The ridge degree-three surrogate the MPC plans against reproduces the
  confinement gain at held-out **R2 0.9983** and **RMSE 0.088** in Q, recovering the anchor Q 3.0763; its Jacobian is
  analytic, giving the MPC an exact local gain for its quadratic program.
- **Deposited latency budget, gate KX-L1-A13.** The CBF projection is a hardware-enforced, non-preemptible slot of at
  most **10 microseconds** inside a fast loop bounded at a worst-case **50 microseconds**, beneath a deliberative tier
  that runs the MPC step at **5 to 50 ms** and a predictive-twin shadow leading the plant by **50 to 100 ms**.

## The honest finding
The demonstrated result is the **safety half** of the guarantee: the certified clamp (0 of 100 against 50 of 100) and
the Monte-Carlo interception (3000 of 3000, 0 escapes), with a demonstrated R2 0.9983 transport predictor. The
model-predictive burn layer, the formally-verified reference governor and the actuator-management ring are **specified**
against explicit acceptance criteria and validated on the reduced-order twin. The single open engineering item, named
honestly, is the hardware-in-the-loop extension of the identical barrier condition to the coupled multi-actuator plant,
where the scalar projection becomes a small vector quadratic program; it reuses the clamp condition unchanged, so the
structural safety guarantee transfers with the construction rather than having to be re-earned.

## Contents of this package
```
KFE-081_README.md             this file
KFE-081_CITATION.cff          machine-readable citation
KFE-081_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-081_RELATED.md            human-readable interlink index
KFE-081_PROVENANCE.md         codes, canon anchors, firewall, v1->v2 changelog
KFE-081_REPRODUCE.md          environment + step-by-step re-run
KFE-081_DATA_DICTIONARY.md    field definitions for every data file
KFE-081_NOTICE.md             copyright + rights + no-competing-interests
KFE-081_LICENSE               Apache-2.0 (code / scripts)
KFE-081_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-081_CONTACT.md            public contact -> /contact
KFE-081_MANIFEST.txt          file list (generated)
KFE-081_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-081_public_anchors.json
data/     KFE-081_canonical_anchors.csv - KFE-081_clamp_trajectory.csv - KFE-081_surrogate_parity.csv - KFE-081_latency_budget.csv - KFE-081_montecarlo.csv - KFE-081_event_taxonomy.csv - KFE-081_acceptance.csv - KFE-081_stack.csv - KFE-081_gates.csv/.json
figures/  KFE-081_fig1_envelope.{png,svg} - KFE-081_fig2_latency.{png,svg} - KFE-081_fig3_surrogate.{png,svg} - KFE-081_figures_index.csv
scripts/  KFE-081_make_figures.py - KFE-081_verify_canon.py - KFE-081_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-081_make_figures.py          # regenerate all three figures from data/
python3 KFE-081_verify_canon.py          # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property content, and no legal
or review meta. All numerical values are frozen public-canon anchors, each carrying its gate serial; the serials
resolve in the Physics De-Risking Register (KFE-001). The product lines are named by function: the breeder (Hyperion)
is the machine whose burn is controlled here and carries a fuel mission, making no net-electricity claim; the burner
(Aegis and MetroVolt) is the separate power machine, and the same MPC/CBF formulation transfers to it with the
burner energy-gain set-point Q_E 1.318 replacing Q. The transport dataset and surrogate training ran on a GPU
high-performance-computing campaign; no hardware model or vendor is named, and no compute-cost information is part of
this record. All reported latencies are enforcement and deliberation times, not throughput or cost figures.

Contact: **https://www.kronosfusionenergy.com/contact**
