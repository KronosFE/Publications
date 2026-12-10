# KFE-096: Bayesian Optimal Experimental Design and Multi-Fidelity Data Fusion

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.89.
DOI **10.5281/zenodo.24546936** (supersedes 10.5281/zenodo.22645895).
Author: P. I. Ford. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
Designing a compact fusion machine means running many expensive simulations, and the most expensive of them, nonlinear
gyrokinetic transport, cannot be run everywhere in the operating envelope. A finite simulation budget therefore has to
be spent where it is worth the most. This record formalises and demonstrates a Bayesian design system for the Kronos
machines, built on three ideas that share one probabilistic core:

- a **Gaussian-process surrogate** that states its own uncertainty everywhere;
- an **information-optimal acquisition rule** (expected improvement, the myopic surrogate for Lindley's
  expected-information-gain criterion) that chooses the next evaluation; and
- a **Bayesian calibration step** that turns a noisy measurement into a bounded, self-quantifying posterior over a
  physics parameter.

On this demonstrated kernel the record builds two layers, each gated by a pre-registered acceptance test: an **optimal
experimental design (OED)** acquisition loop shown to beat random selection, and a **multi-fidelity data-fusion** layer
(the Kennedy-O'Hagan autoregressive model) that reaches the same optimum at strictly lower high-fidelity spend.

This is a **presentation and packaging** release of the public baseline, with minor corrections to wording and stated values. Every public number is held exactly to the
frozen v1 deposit; nothing is re-derived, and no value is changed.

## The headline anchors (public canon)
- **Demonstrated kernel, gate KX-L1-A14.** A surrogate-accelerated Bayesian optimiser, run for **200** expected-
  improvement evaluations over the three-dimensional envelope (f_G in **0.25 to 0.35**, T_i0 in **12 to 18** keV, H_98
  in **0.90 to 1.10**) around the ratified breeder anchor (Q **3.076**, P_fus **85.04 MW**, I_p **9.66 MA**, negative
  triangularity **-0.30**), reproduces the anchor at (0.30, 15 keV, 1.0).
- **Calibrated posterior, gate KX-L1-A14.** From a single gain observation carrying **5%** noise, the Bayesian update
  returns a posterior on the confinement multiplier of **H_98 = 1.007 +/- 0.030**, with an effective sample size of
  **26** of 200 (the Kong-Liu-Wong diagnostic).
- **Exploration edge, gate KX-L1-A14.** Allowed to explore, the same optimiser drives to the envelope edge **Q = 8.32**
  at (0.335, 12, 1.1), where P_fus falls to **61 MW**: exactly why bounded priors and calibration back to the anchor are
  the right discipline.
- **OED acceptance test, gate KX-L1-A14.** Over **12** independent replicates, information-driven expected-improvement
  selection reaches the box optimum an order of magnitude faster than random selection.
- **Multi-fidelity acceptance test, gate KX-L1-A14.** The fused reduced-order-plus-gyrokinetic search reaches the same
  optimum at a small fraction of the single-fidelity high-fidelity spend.
- **Burner transfer, gate KX-L1-A14-BU.** The identical kernel transfers to the D-3He tandem-mirror burner: **40**
  initial points plus **160** expected-improvement evaluations confirm the ratified engineering gain **Q_E = 1.318**.

## The honest gate
The demonstrated calibration recovers a **single** physics parameter, the confinement multiplier H_98, chosen because
the companion global-sensitivity study identifies it as the breeder's dominant driver. The joint multi-parameter
calibration (H_98 together with the density and temperature peaking, impurity content and confinement-scaling
coefficients) is the built-to-pattern extension carried by the same kernel; the posterior then lives on a higher-
dimensional manifold whose identifiability and parameter-correlation structure must be established run by run. That
joint calibration, and its validation against multi-channel gyrokinetic data, is the follow-on, not an in-scope claim.

## Contents of this package
```
KFE-096_README.md             this file
KFE-096_CITATION.cff          machine-readable citation
KFE-096_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-096_RELATED.md            human-readable interlink index
KFE-096_PROVENANCE.md         codes, canon anchor, firewall, v1->v2 changelog
KFE-096_REPRODUCE.md          environment + step-by-step re-run
KFE-096_DATA_DICTIONARY.md    field definitions for every data file
KFE-096_NOTICE.md             copyright + rights + no-competing-interests
KFE-096_LICENSE               Apache-2.0 (code / scripts)
KFE-096_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-096_CONTACT.md            public contact -> /contact
KFE-096_MANIFEST.txt          file list (generated)
KFE-096_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-096_public_anchors.json
data/     KFE-096_canonical_anchors.csv · KFE-096_bo_convergence.csv · KFE-096_calibration.csv · KFE-096_oed_vs_random.csv · KFE-096_multifidelity.csv · KFE-096_calibration_noise.csv · KFE-096_burner_transfer.csv · KFE-096_architecture.csv · KFE-096_gates.csv/.json
figures/  KFE-096_fig1_bo_convergence.{png,svg} · KFE-096_fig2_calibration_posterior.{png,svg} · KFE-096_fig3_multifidelity_cost.{png,svg} · KFE-096_figures_index.csv
scripts/  KFE-096_make_figures.py · KFE-096_verify_canon.py · KFE-096_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-096_make_figures.py        # regenerate all three figures from data/
python3 KFE-096_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property content, and no legal
or review meta. All numerical values are frozen public-canon anchors, each carrying its serial; the serials resolve in
the Physics De-Risking Register (KFE-001). The product lines are named by function: the breeder (Hyperion) is the machine
the design system is anchored to, with a fuel mission and no net-electricity claim; the same Bayesian kernel closes the
loop on the separate D-3He tandem-mirror burner with its own frozen anchors. The breeder centrepost (16.84 T) and the
burner plug coil (26.49 T) are held distinct throughout. All runs used a GPU high-performance-computing campaign; no
hardware model or vendor is named, and no compute-cost information is part of this record. Economics are reported
separately and are not part of this deposit.

Contact: **https://www.kronosfusionenergy.com/contact**
