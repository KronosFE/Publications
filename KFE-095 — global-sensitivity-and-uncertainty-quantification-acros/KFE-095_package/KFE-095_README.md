# KFE-095: Global Sensitivity and Uncertainty Quantification across the Breeder and Burner Design Planes

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.88.
DOI **10.5281/zenodo.24546932** (supersedes 10.5281/zenodo.22645893).
Authors: P. I. Ford, G. L. Kulcinski. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
A single **global** uncertainty-quantification and sensitivity study of the two Kronos design anchors. A frozen design
point is a distribution, not a number, so this record answers two questions for each machine at once: where does the
anchor sit once every physical input is varied jointly across its prior, and which input actually drives the spread.
The vehicle is direct Monte-Carlo, two independent 40,000-sample ensembles propagated through the same reduced-order
power- and particle-balance evaluators that fix the design points, on a GPU high-performance-computing campaign, with a
variance-based (Sobol) sensitivity decomposition and a Pearson-correlation screen.

This is a **presentation and packaging** release of the public baseline, with minor corrections to wording and stated values. Every public number is held exactly to the
frozen v1 deposit; nothing is re-derived, and no value is changed.

## The headline anchors (public canon)
- **Both anchors sit interior to their ensembles.** The breeder gain is right-skewed with mean **3.85** (standard
  deviation **4.21**, P5 to P95 **1.34 to 8.51**); the design anchor Q **3.076** lies **below** the mean, a conservative
  interior choice rather than an optimistic tail. Breeder fusion power is tightly centred, mean **85.5 MW** against the
  anchor **85.04 MW** (KX-L1-A5).
- **The burner clears engineering breakeven on every sample.** Mean engineering gain **1.317**, median **1.304**, with
  the anchor Q_E **1.318** at the centre and the whole sampled envelope above unity, P(Q_E>1) = **1.0** across all
  40,000 samples; the parasitic-neutron-fraction anchor **5.44 percent** is matched by an ensemble mean **5.39 percent**,
  and the ion confining potential holds at **246.0 keV** (KX-L1-A5-BU).
- **One dominant driver per machine.** Breeder gain is confinement-limited: the first-order Sobol index of the H98
  confinement multiplier is **0.885** with total effect **0.905** (HX-03), reconstructed by the Saltelli estimator at
  about **0.92**. Burner gain is core-pressure-limited: engineering gain correlates with core beta at **0.93**, far above
  ion temperature at **-0.33** (KX-L1-A5-BU). The Pearson screen agrees with the variance ranking (r(Q, H98) = **0.60**,
  understating the share only because the near-ignition response is convex).
- **Verification.** The breeder evaluator returns Q **3.075** at nominal inputs against the frozen **3.076**, the Saltelli
  estimate recovers the frozen Sobol target, and the burner exceedance P(Q_E>1) = 1.0 is recovered exactly. Fixed seed
  **20260726**; no evaluations failed in either 40,000-sample run.

## The honest gate
One assumption bounds the burner result. The 40,000-sample burner ensemble holds the plug-to-central density ratio
**fixed** and excludes central-cell radial transport (the dedicated transport study BU-L2-A6). When the plug density is
unfrozen, a separate Sobol analysis (HX-05) makes the plug-density ratio the first-order driver (S1 about **0.41**),
interacting strongly with core beta (S_T about **0.87**); and a recirculation-resolved net-power uncertainty study
(AG-DR-02) returns P(net>0) about **0.73**, with the net gain sitting closer to the Q_E = 1 line. The fixed-plug
engineering-gain conclusion is robust across the sampled envelope; the two statements are complementary, not
contradictory, and the recirculation-resolved closure is developed in the companion burner paper (KFE-068).

## Contents of this package
```
KFE-095_README.md             this file
KFE-095_CITATION.cff          machine-readable citation
KFE-095_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-095_RELATED.md            human-readable interlink index
KFE-095_PROVENANCE.md         codes, canon anchor, firewall, v1->v2 changelog
KFE-095_REPRODUCE.md          environment + step-by-step re-run
KFE-095_DATA_DICTIONARY.md    field definitions for every data file
KFE-095_NOTICE.md             copyright + rights + no-competing-interests
KFE-095_LICENSE               Apache-2.0 (code / scripts)
KFE-095_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-095_CONTACT.md            public contact -> /contact
KFE-095_MANIFEST.txt          file list (generated)
KFE-095_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-095_public_anchors.json
data/     KFE-095_canonical_anchors.csv | KFE-095_mc_summary.csv | KFE-095_sensitivity.csv | KFE-095_priors.csv | KFE-095_convergence.csv | KFE-095_gates.csv/.json
figures/  KFE-095_fig1_distributions.{png,svg} | KFE-095_fig2_sensitivity.{png,svg} | KFE-095_fig3_convergence.{png,svg} | KFE-095_figures_index.csv
scripts/  KFE-095_make_figures.py | KFE-095_verify_canon.py | KFE-095_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-095_make_figures.py        # regenerate all three figures from data/
python3 KFE-095_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property content, and no legal
or review meta. All numerical values are frozen public-canon anchors, each carrying its serial; the serials resolve in
the Physics De-Risking Register (KFE-001). The product lines are named by function: the breeder (Hyperion) is a compact
spherical-tokamak neutron source with a fuel mission and no net-electricity claim; the burner is the separate D-3He
tandem-mirror machine that carries the engineering-gain story. The breeder centrepost (16.84 T) and the burner plug coil
(26.49 T) are held distinct throughout. The two Monte-Carlo ensembles and the variance-based Sobol computation ran on a
GPU high-performance-computing campaign; no hardware model or vendor is named, and no compute-cost information is part of
this record. Economics, siting and service-level content are reported separately and are not part of this deposit.

Contact: **https://www.kronosfusionenergy.com/contact**
