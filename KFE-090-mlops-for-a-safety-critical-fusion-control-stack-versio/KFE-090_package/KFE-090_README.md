# KFE-090: MLOps for a Safety-Critical Fusion Control Stack

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.83.
DOI **10.5281/zenodo.24546923** (supersedes 10.5281/zenodo.22645827).
Author: P. I. Ford. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
The machine-learning-operations layer of the Kronos control stack for the **Hyperion** breeder, formalised around one
organising principle: no model reaches control authority without reproducing the frozen physics anchors, bit-stably. A
model that touches a nuclear plant must earn its authority the way any safety-critical software does, by passing an
explicit, reproducible gate before it acts. This record states the frozen-anchor promotion gate as a machine-checkable
predicate, derives the physics-balanced training objective and the data-parallel multi-GPU update that make a
gate-passing model, formalises lineage as a content-addressed graph hardened into a signed, hash-chained ledger, and
casts drift, canary and rollback as a sequential decision, then demonstrates the gate and every feeding component to
acceptance on the campaign.

This is a **presentation and packaging** release of the public baseline, with minor corrections to wording and stated values. Every public number is held exactly to the
frozen v1 deposit; nothing is re-derived, and no value is changed.

## The headline anchors (public canon)
- **The promotion gate reproduces bit-stably, gates KX-L1-A10 / KX-L1-A6.** The reduced-order engine reproduces
  **19 of 19** frozen anchors and an independent formal verification suite (MMS / GCI / Sobol / PCMM) clears the same
  **19 of 19**, byte-for-byte, under configuration 22021 (breeder) and M-45 (burner), bit-stable across the in-house HPC
  node, the GPU HPC campaign and a cold-reproduction environment built from the manifest alone (**3 environments**).
- **The physics-balanced equilibrium surrogate, gate KX-L1-A11.** RMS **0.139%** of range against a free-boundary
  Grad-Shafranov solver, inside the **1%** target and improving a prior unbalanced attempt at **1.79%**, with a
  Grad-Shafranov operator residual **0.32%**, at a **2877x** speedup (**0.87 ms** vs **about 2.5 s**); it converges
  without term collapse.
- **The learned ensemble estimator, gate KX-L1-A12.** Area under the ROC **0.980** on the frozen weak-fault study, above
  the magnetization (**0.977**) and strain-rate (**0.917**) channels, approaching the matched-filter fusion ceiling
  (**0.9917**); true-positive rate **0.729** at a **1%** false-positive rate.
- **Calibration recovers the anchor, gate KX-L1-A14.** A surrogate-accelerated Bayesian optimisation reproduces the
  anchor exactly (Q **3.076**, P_fus **85.04 MW**) and returns an ABC-calibrated confinement posterior
  **H98 = 1.007 +/- 0.030** over **200** evaluations (effective sample size about **26 of 120**), recovering H98 about 1.
- **Design point (public canon).** I_p **9.66 MA**, Q **3.076**, P_fus **85.04 MW**, major radius **1.20 m**, minor
  radius **0.48 m**, aspect ratio **2.5**, elongation **2.0**, triangularity **-0.30**, on-axis field **8 T**, breeder
  centrepost peak field **16.84 T**; the burner plug coil at **26.49 T** is a distinct magnet, and both appear in the
  19-anchor set.

## The honest gate
The pipeline and every component that feeds it are demonstrated on the campaign and in simulation; on-plant integration
with the operational-technology network (live-diagnostic ingest, a canary on real pulse data, fleet-scale scheduling) is
the one remaining step, and it inherits the frozen-anchor gate, the bit-stability requirement and the drift/rollback loop
unchanged. The Bayesian-optimisation corner (Q **8.316** at reduced P_fus **61.37 MW**) sits on the prior bounds and is
flagged as a bound-limited artifact, not promoted; the ratified anchor stands. Three fleet-scale extensions (federated
fleet learning, certified adversarial robustness, an independent replication-and-red-team program) are stated as roadmap,
not result. None bears on the demonstrated gate.

## Contents of this package
```
KFE-090_README.md             this file
KFE-090_CITATION.cff          machine-readable citation
KFE-090_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-090_RELATED.md            human-readable interlink index
KFE-090_PROVENANCE.md         codes, canon anchor, firewall, v1->v2 changelog
KFE-090_REPRODUCE.md          environment + step-by-step re-run
KFE-090_DATA_DICTIONARY.md    field definitions for every data file
KFE-090_NOTICE.md             copyright + rights + no-competing-interests
KFE-090_LICENSE               Apache-2.0 (code / scripts)
KFE-090_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-090_CONTACT.md            public contact -> /contact
KFE-090_MANIFEST.txt          file list (generated)
KFE-090_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-090_public_anchors.json
data/     KFE-090_canonical_anchors.csv · KFE-090_gate.csv · KFE-090_pinn.csv · KFE-090_auc.csv · KFE-090_calibration.csv · KFE-090_components.csv · KFE-090_gates.csv/.json
figures/  KFE-090_fig1_gate.{png,svg} · KFE-090_fig2_pinn.{png,svg} · KFE-090_fig3_auc.{png,svg} · KFE-090_figures_index.csv
scripts/  KFE-090_make_figures.py · KFE-090_verify_canon.py · KFE-090_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-090_make_figures.py        # regenerate all three figures from data/
python3 KFE-090_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property content, and no legal
or review meta. All numerical values are frozen public-canon anchors, each carrying its serial; the serials resolve in
the Physics De-Risking Register (KFE-001). The product lines are named by function: the breeder (Hyperion) is the machine
this control stack serves, with a fuel mission and no net-electricity claim; the burner (Aegis and MetroVolt) is a
separate machine. The breeder centrepost (16.84 T) and the burner plug coil (26.49 T) are held distinct throughout. The
training and sweep solves ran on a GPU high-performance-computing campaign; no hardware model or vendor is named, and no
compute-cost information is part of this record. Economics, siting and service-level content are reported separately and
are not part of this deposit.

Contact: **https://www.kronosfusionenergy.com/contact**
