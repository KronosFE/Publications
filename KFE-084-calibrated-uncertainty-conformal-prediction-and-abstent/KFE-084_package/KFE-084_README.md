# KFE-084: Calibrated Uncertainty, Conformal Prediction, and Abstention for Safety-Critical Fusion Control

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.77.
DOI **10.5281/zenodo.24546914** (supersedes 10.5281/zenodo.22645813).
Authors: P. I. Ford and G. L. Kulcinski. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
The **calibration and abstention layer** of the Kronos autonomous-control stack: the discipline that lets a learned
fusion controller carry honest, calibrated uncertainty and, when it is pushed past where that uncertainty holds, hand
authority back to a deterministic floor instead of guessing. In a nuclear control system a model that is confidently
wrong is more dangerous than one that admits it does not know. This record turns "calibrated uncertainty" from a slogan
into three mechanisms, each a mathematical guarantee with a pre-registered acceptance test, sitting on a demonstrated
uncertainty budget: a distribution-free conformal coverage guarantee, a quorum of independent epistemic detectors that
requires a majority to act, and a fail-closed hand-off to a certified deterministic floor, reached by a graded authority
ladder rather than a binary switch.

This is a **presentation and packaging** release of the public baseline, with minor corrections to wording and stated values. Every public number is held exactly to the
frozen v1 deposit; nothing is re-derived, and no value is changed.

## The headline anchors (public canon)
- **The calibrated uncertainty budget, gate KX-L1-A5.** A 40,000-sample Monte-Carlo propagation of the five operating
  uncertainties through the validated reduced-order plant model (seed 20260726). Every frozen anchor sits inside its
  band: the fusion gain is right-skewed with P5 and P95 of **1.34** and **8.51** about a mean of **3.85** (the frozen
  **3.076** below the mean, on the conservative side); fusion power **85.5 MW** (62.5 to 112.3); tritium production
  **3.86 kg per year** (2.75 to 5.17); and normalised beta tightly bounded at **1.33 to 1.75** about **1.53**.
- **One dominant, interpretable driver, gate HX-03.** The confinement multiplier H98 carries a rank correlation of
  **0.60** with the gain and, in the variance-based upgrade, owns a first-order Sobol index of **0.885** and a total
  index of **0.905** of the gain variance, an order of magnitude above every other input, with an interaction gap of
  only **0.020**.
- **Conformal coverage, gate KFE-CF-SH-073.** The normalised split-conformal wrapper tracks nominal coverage to a
  maximum deviation of **1.0%** across 1 - alpha in [0.70, 0.98], inside the pre-registered plus-or-minus **3%**
  acceptance band, where a naive Gaussian interval mis-covers the physical skew (for example 0.930 against a nominal
  0.95).
- **A quorum robust to a fooled detector, gate KFE-CF-SH-027.** A majority of three independent epistemic channels is
  required to act. Carrying a channel driven **20%** over-confident, the quorum stays near its uncorrupted curve (**0.36**
  against **0.32** selective risk at half coverage), where a loop that trusts the single fooled channel inflates to
  **0.45** against **0.19** for a healthy channel at 20% coverage.
- **A certified deterministic floor, gate KX-L1-A13.** The control-barrier clamp holds the safe set {beta_N <= **3.5**}
  forward-invariant: it catches **3,000 of 3,000** injected unsafe actions with **0** escapes over **150,000** control
  steps, capping at **3.50** against an unclamped **4.20**, barrier margin **+0.000**, control input in [1.06, 1.25].
- **Design point, gate BR-L1-A12.** Q 3.076, P_fus 85.04 MW, I_p 9.66 MA, B_0 8.0 T, centrepost 16.84 T, R_0 1.20 m,
  aspect ratio 2.5, delta -0.30, kappa 2.0, beta_N 1.53. The reduced-order plant evaluator reproduces the deterministic
  anchors Q = 3.0763, I_p = 9.656 MA, beta_N = 1.532.

## The honest gate
The finite-sample coverage guarantee rests on **exchangeability** between the calibration and deployment data, which a
genuine distribution shift on the plant can violate. The abstention layer is the designed response to exactly that
failure, but its threshold is calibrated against the current input set and against synthetic and reduced-order truth,
not yet against a shifted hardware distribution. Validating the threshold against on-device drift, or replacing
exchangeability with a shift-robust conformal variant, is a re-sampling and re-calibration exercise rather than a change
of method, and is the same work item as the cross-machine transfer-uncertainty study in the series. The graded authority
ladder is the runtime expression of that staged autonomy: the stack advises before it acts and acts only inside a
human-supervised envelope that widens as the twin is validated against the real machine.

## Contents of this package
```
KFE-084_README.md             this file
KFE-084_CITATION.cff          machine-readable citation
KFE-084_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-084_RELATED.md            human-readable interlink index
KFE-084_PROVENANCE.md         codes, canon anchor, firewall, v1->v2 changelog
KFE-084_REPRODUCE.md          environment + step-by-step re-run
KFE-084_DATA_DICTIONARY.md    field definitions for every data file
KFE-084_NOTICE.md             copyright + rights + no-competing-interests
KFE-084_LICENSE               Apache-2.0 (code / scripts)
KFE-084_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-084_CONTACT.md            public contact -> /contact
KFE-084_MANIFEST.txt          file list (generated)
KFE-084_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-084_public_anchors.json
data/     KFE-084_canonical_anchors.csv · KFE-084_budget.csv · KFE-084_sensitivity.csv · KFE-084_coverage.csv · KFE-084_quorum.csv · KFE-084_accept.csv · KFE-084_gates.csv/.json
figures/  KFE-084_fig1_budget.{png,svg} · KFE-084_fig2_coverage.{png,svg} · KFE-084_fig3_quorum.{png,svg} · KFE-084_figures_index.csv
scripts/  KFE-084_make_figures.py · KFE-084_verify_canon.py · KFE-084_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-084_make_figures.py        # regenerate all three figures from data/
python3 KFE-084_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property content, and no legal
or review meta. All numerical values are frozen public-canon anchors, each carrying its gate serial; the serials resolve
in the Physics De-Risking Register (KFE-001). The breeder makes no net-electricity claim, and economics is reported
separately and is not part of this deposit. The Monte-Carlo campaign and the heavier reference solvers ran on a GPU
high-performance-computing campaign, with the reduced-order propagation, the conformal calibration and the abstention
sweep on an in-house node; no hardware model or vendor is named, and no compute-cost information is part of this record.

Contact: **https://www.kronosfusionenergy.com/contact**
