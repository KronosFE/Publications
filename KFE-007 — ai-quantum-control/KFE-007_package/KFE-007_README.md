# KFE-007: AI and Quantum Computing for Fusion

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 1.5.
DOI **10.5281/zenodo.24546750** (supersedes 10.5281/zenodo.22645702).
Author: P. I. Ford. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
The umbrella account of the Kronos computational and control program, held in three technology-readiness
tiers that are kept strictly apart. Tier 1, physics-informed machine learning, is deployable now inside the
control loop because a certified safety projection clamps its output. Tier 2, quantum sensing, is a near-term
diagnostic that sharpens the state estimate the loop consumes. Tier 3, quantum computation, is an offline
calibration tier with no resource crossover for fusion this decade. The contribution is a certifiable system
and method, not new plasma physics.

This is a **presentation and packaging** release of the public baseline, with minor corrections to wording and stated values. Every public number is held exactly
to the frozen v1 deposit; nothing is re-derived, and no value is changed.

## The headline results (public canon)
- **Certified safety clamp (CBF projection).** A model-predictive controller acts inside a control-barrier
  safety projection whose forward invariance is proved analytically; **0 safe-set escapes over 100
  trajectories against 50 unclamped**, and a companion **0 of 5000** over three simultaneous barriers.
- **Latency-split enforcement.** A hardware look-up-table floor acts in **0.055 us** beneath a ~42 us
  software tier; a fault-injection campaign catches **3000 of 3000** injected unsafe actions with 0 escapes
  across 150,000 steps.
- **Learned surrogates, each clearing a pre-registered bar.** A physics-informed network reconstructs the
  negative-triangularity Grad-Shafranov equilibrium to **0.139% RMS** (target 1%) at **2877x** speed-up; a
  differentiable flux surrogate reaches **R^2 0.998** and recovers the frozen anchor Q = 3.076 as 2.998; a
  graph network reaches **AUC 0.980**; a fused quench-precursor detector reaches **AUROC 0.992** with a 47.2
  ms warning against 2.6 ms raw.
- **Quantum sensing (near-term).** NV-diamond magnetometry at **0.189 pT/sqrt(Hz)**, a diagnostic
  enhancement, not a loop replacement.
- **Quantum computation (resource-honest).** The linear-kinetic operator needs **11-19 logical qubits**
  (early fault-tolerant, ~2029+/-2); the 6-D kinetic and exact-alloy problems need ~44 and **~238** logical
  qubits; a measured QML negative (AUC 0.817 -> 0.691 as the feature map widens 4 -> 8 qubits) and a QAOA
  negative are kept in the record.
- Verified against the frozen canonical anchors: breeder Q = 3.076 at 85.04 MW, I_p 9.66 MA, centrepost
  16.84 T; burner Q_E 1.318, plug 26.49 T, f_n 5.44%. Two distinct magnets.

## Contents of this package
```
KFE-007_README.md             this file
KFE-007_CITATION.cff          machine-readable citation
KFE-007_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-007_RELATED.md            human-readable interlink index
KFE-007_PROVENANCE.md         codes, canon anchor, firewall, v1->v2 changelog
KFE-007_REPRODUCE.md          environment + step-by-step re-run
KFE-007_DATA_DICTIONARY.md    field definitions for every data file
KFE-007_NOTICE.md             copyright + rights + no-competing-interests
KFE-007_LICENSE               Apache-2.0 (code / scripts)
KFE-007_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-007_CONTACT.md            public contact -> /contact
KFE-007_MANIFEST.txt          file list (generated)
KFE-007_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-007_public_anchors.json
data/     KFE-007_canonical_anchors.csv · KFE-007_gates.csv/.json · KFE-007_cbf_clamp.csv · KFE-007_tier1_results.csv · KFE-007_quantum_resources.csv
figures/  KFE-007_fig1_cbf_clamp.{png,svg} · KFE-007_fig2_tier1_bars.{png,svg} · KFE-007_fig3_quantum_ladder.{png,svg} · KFE-007_figures_index.csv
scripts/  KFE-007_make_figures.py · KFE-007_verify_canon.py · KFE-007_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-007_make_figures.py        # regenerate all three figures from data/
python3 KFE-007_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property content, and
no legal or review meta. All numerical values are frozen public-canon design-point anchors and frozen re-run
results, each carrying its gate serial; the serials resolve in the Physics De-Risking Register (KFE-001). The
quantum-computation results are reported as they are, including measured negatives, and economics is reported
separately and is not part of this deposit.

Contact: **https://www.kronosfusionenergy.com/contact**
