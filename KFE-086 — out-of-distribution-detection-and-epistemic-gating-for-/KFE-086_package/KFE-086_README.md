# KFE-086: Out-of-Distribution Detection and Epistemic Gating for Autonomous Fusion Control

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.79.
DOI **10.5281/zenodo.24546916** (supersedes 10.5281/zenodo.22645819).
Authors: P. I. Ford, G. L. Kulcinski. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
The epistemic-gating layer of the **Kronos** autonomous fusion controller, formalised and reduced to a set of computable
inequalities. A learned controller extrapolates smoothly and confidently into regions where it has no evidence, and in a
nuclear system that confident wrongness off-distribution is the dominant failure mode. The safeguard is not a better
model but an honest one: a controller that measures the boundary of its own competence in real time and refuses authority
beyond it. This record maps the validated envelope from design closure, constructs two complementary out-of-distribution
detectors and a machine-readable extrapolation ledger, proportions authority to calibrated epistemic uncertainty wrapped
in a distribution-free conformal guarantee, and fuses the three into a single composite authority-throttle law with a
certified deterministic control-barrier floor.

This is a **presentation and packaging** release of the public baseline, with minor corrections to wording and stated values. Every public number is held exactly to the
frozen v1 deposit; nothing is re-derived, and no value is changed.

## The headline anchors (public canon)
- **The validated envelope is mapped, not asserted (KX-L1-A1).** The coupled design-closure physics is evaluated at nine
  corner-grid nodes and only the nodes where every physics gate passes are retained, fixing a bounding box in the
  observable gain and fusion-power pair: Q **2.735** to **3.460**, P_fus **58.6** to **118.9 MW**, with the frozen design
  point (Q **3.076**, P_fus **85.04 MW**) interior. Three of the nine corners run over the temperature-duty limit and fix
  the mapped extremes.
- **Two complementary out-of-distribution detectors (KFE-CF-SH-040).** A box-referenced geometric score (s below one
  interior, s equal to one at the boundary, s above one out-of-distribution) ties the live state to the physically
  validated envelope, and a convolutional-autoencoder reconstruction residual catches structured novelty a distance score
  can miss. The reconstruction threshold is calibrated to a **1%** false-positive rate by an empirical quantile, with a
  channel-indexed threshold family for graceful degradation under sensor dropout.
- **A machine-readable extrapolation ledger (KX-L1-A7, monitor KFE-CF-SH-075).** A kernel-weighted case density over a
  **nine-device** post-diction base spanning the breeder and the burner, returning, with each verdict, the devices and
  cases that support or fail to support a prediction. Dense support grants full authority, edge support reduced authority,
  no support the deterministic floor.
- **Calibrated epistemic uncertainty and a conformal guarantee (KX-L1-A14).** A deep-ensemble law of total variance
  splits predictive variance into aleatoric and epistemic parts and the gate reads the epistemic term; empirical coverage
  is held within **3%** of nominal and upgraded to a distribution-free guarantee, the prediction set covering the truth
  with probability at least one minus alpha in finite samples. The guarded confinement posterior is H98 = **1.007 +/-
  0.030**, a 95% credible interval of **[0.948, 1.066]** from a **200**-evaluation surrogate-accelerated
  Bayesian-optimization campaign.
- **The gate refuses the confident off-envelope extrapolation (KX-L1-A14).** The same campaign's unconstrained optimizer,
  allowed to widen the priors, proposes a bound-limited best-case gain of Q about **8.3** at P_fus about **61 MW**, far
  outside the envelope; the composite ceiling denies it authority.
- **A single composite min-rule and a certified floor (KX-L1-A6).** The authority ceiling is the minimum of the
  out-of-distribution, ledger and uncertainty gates, blended to a certified control-barrier floor that renders the safe
  set forward-invariant. The formal verification-and-validation suite discharges **19 of 19** anchors across the MMS, GCI,
  Sobol and PCMM classes.

## The honest gate
One confirming step remains. The reconstruction detector's threshold family is calibrated against the twin's validated
state distribution; tightening it against **machine** diagnostics is the natural first use of live data as the machine
accrues operating hours. Until then the gate is conservative by construction: an unfamiliar state defaults to the
deterministic floor, so the calibration gap can only make the controller more cautious, never less safe. The ledger
support kernel is likewise resolved from the nine-device post-diction base and sharpens as operating cases accumulate.

## Contents of this package
```
KFE-086_README.md             this file
KFE-086_CITATION.cff          machine-readable citation
KFE-086_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-086_RELATED.md            human-readable interlink index
KFE-086_PROVENANCE.md         codes, canon anchor, firewall, v1->v2 changelog
KFE-086_REPRODUCE.md          environment + step-by-step re-run
KFE-086_DATA_DICTIONARY.md    field definitions for every data file
KFE-086_NOTICE.md             copyright + rights + no-competing-interests
KFE-086_LICENSE               Apache-2.0 (code / scripts)
KFE-086_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-086_CONTACT.md            public contact -> /contact
KFE-086_MANIFEST.txt          file list (generated)
KFE-086_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-086_public_anchors.json
data/     KFE-086_canonical_anchors.csv · KFE-086_envelope.csv · KFE-086_authority_throttle.csv · KFE-086_h98_posterior.csv · KFE-086_ledger.csv · KFE-086_vv.csv · KFE-086_gates.csv/.json
figures/  KFE-086_fig1_envelope.{png,svg} · KFE-086_fig2_authority.{png,svg} · KFE-086_fig3_h98.{png,svg} · KFE-086_figures_index.csv
scripts/  KFE-086_make_figures.py · KFE-086_verify_canon.py · KFE-086_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-086_make_figures.py        # regenerate all three figures from data/
python3 KFE-086_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property content, and no legal
or review meta. All numerical values are frozen public-canon anchors, each carrying its serial; the serials resolve in
the Physics De-Risking Register (KFE-001). The product lines are named by function: the breeder (Hyperion) is the machine
whose autonomous control stack this layer guards, with a fuel mission and a neutron-source role and no net-electricity
claim; the burner (Aegis and MetroVolt) is a separate machine. The breeder centrepost (16.84 T) and the burner plug coil
(26.49 T) are held distinct throughout, and the nine-device extrapolation ledger keeps each machine's evidence on its own
account. The training and sweep solves ran on a GPU high-performance-computing campaign; no hardware model or vendor is
named, and no compute-cost information is part of this record. Economics, siting and service-level content are reported
separately and are not part of this deposit.

Contact: **https://www.kronosfusionenergy.com/contact**
