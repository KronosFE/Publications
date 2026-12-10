# KFE-079: Neural-Operator Flux Surrogates for Control-Latency Transport

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.72.
DOI **10.5281/zenodo.24546906** (supersedes 10.5281/zenodo.22645803).
Authors: P. I. Ford and G. L. Kulcinski. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
The **transport channel** of the Kronos predictive control twin: an emulator that returns the turbulent-transport
response of the Hyperion breeder at control latency, anchored to first-principles gyrokinetics, differentiable
end-to-end, and guarded by a monitor that knows when it is out of its depth. A nonlinear gyrokinetic flux is many orders
of magnitude too slow for a control loop, and even a quasilinear model is a heavy call at kilohertz rates; the resolution
is a **learned flux operator**. This record formalises transport emulation as the learning of a solution operator
between function spaces, demonstrates a closed-form reduced surrogate that already clears the accuracy and latency
targets, and sets the acceptance-gated path to the full-profile neural operator.

This is a **presentation and packaging** release of the public baseline, with minor corrections to wording and stated values. Every public number is held exactly to the
frozen v1 deposit; nothing is re-derived, and no value is changed.

## The headline anchors (public canon)
- **Demonstrated flux surrogate, gate BR-L2-A12.** A degree-three ridge operator over the operating variables
  (Greenwald fraction, core ion temperature, confinement multiplier) reaches a held-out coefficient of determination
  **R2 = 0.998** and an RMSE of **0.088** in Q across a factor-of-ten range (**Q in [1.19, 12.44]**), with a
  pre-registered worst case of **0.35**, fit on **500** training and **100** held-out samples over 20 monomial features.
  At the frozen design point it returns **2.998** against the anchor **3.076**, a sub-percent offset on a number it was
  never given.
- **Linear-gyrokinetic anchor, gates BR-L2-A18, A18b/c.** A native CGYRO linear spectrum byte-reproduces its reference
  growth rate **gamma = +0.318 c_s/a** (eigenvalue omega = -0.2384, gamma = +0.3179, byte-identical to the bundled
  reference), and negative triangularity suppresses the linear drive by **31 to 60%** across the resolved spectrum
  k_y rho_s in [0.1, 6.0].
- **Nonlinear ground truth, gates BR-L2-A1/A13.** The reference nonlinear CGYRO solve, saturated at the real mass ratio
  (m_i/m_e = **3672**), returns a negative-triangularity turbulent-transport suppression of about **40%** at the ion
  scale and about **80%** at the electron scale, robust across a factor-of-sixteen collisionality span, with the
  operating gradient at the **Dimits knee** (a/L_T about 2.0 to 2.3) inside a sub-Dimits quiet basin.
- **Flux-driven confinement, gate BR-L1-A11.** A flux-driven integrated (TGYRO) solve returns an energy confinement
  time **tau_E = 0.410 s** at an effective **H98 of about 0.94**, supporting the design point against a companion
  analytic estimate of 0.358.
- **Control latency, gate KX-L1-A11.** The companion physics-informed equilibrium operator returns a solver-grade
  poloidal-flux map in **0.87 ms**, a **2877-fold** speedup over the free-boundary Grad-Shafranov solve, at an RMS flux
  error of **0.139%**, inside the 0.5% target and below an earlier 1.79%.
- **Design point, gate BR-L1-A12.** Q 3.076, P_fus 85.04 MW, I_p 9.66 MA, B_0 8.0 T, centrepost 16.84 T, R_0 1.20 m,
  aspect ratio 2.5, delta -0.30, kappa 2.0.

## The honest gate
The demonstrated surrogate is a **reduced operating-variable operator** over the design box; the **full-profile neural
operator** against held-out gyrokinetics is the one open modelling item, and its acceptance bound (flux normalised RMSE
below **5%** at a shadow lead-time of at least **50 ms**) is pre-registered rather than yet measured. One honest physics
caveat attaches to the ground truth: the flux-driven TGYRO solve at the negative-triangularity marginal point shows
limit-cycle behaviour with a residual of **0.61**, so the tau_E anchor is reported as *supported* rather than converged
to machine tolerance. The manifold-abstention monitor is the designed mitigation: it is precisely the marginal,
off-anchor regime where the manifold distance grows and authority is handed to the deterministic floor.

## Contents of this package
```
KFE-079_README.md             this file
KFE-079_CITATION.cff          machine-readable citation
KFE-079_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-079_RELATED.md            human-readable interlink index
KFE-079_PROVENANCE.md         codes, canon anchor, firewall, v1->v2 changelog
KFE-079_REPRODUCE.md          environment + step-by-step re-run
KFE-079_DATA_DICTIONARY.md    field definitions for every data file
KFE-079_NOTICE.md             copyright + rights + no-competing-interests
KFE-079_LICENSE               Apache-2.0 (code / scripts)
KFE-079_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-079_CONTACT.md            public contact -> /contact
KFE-079_MANIFEST.txt          file list (generated)
KFE-079_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-079_public_anchors.json
data/     KFE-079_canonical_anchors.csv · KFE-079_surrogate_metrics.csv · KFE-079_degree_selection.csv · KFE-079_gk_spectrum.csv · KFE-079_latency.csv · KFE-079_gates.csv/.json
figures/  KFE-079_fig1_latency.{png,svg} · KFE-079_fig2_degree.{png,svg} · KFE-079_fig3_spectrum.{png,svg} · KFE-079_figures_index.csv
scripts/  KFE-079_make_figures.py · KFE-079_verify_canon.py · KFE-079_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-079_make_figures.py        # regenerate all three figures from data/
python3 KFE-079_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property content, and no legal
or review meta. All numerical values are frozen public-canon anchors, each carrying its gate serial; the serials resolve
in the Physics De-Risking Register (KFE-001). The breeder makes no net-electricity claim, and economics is reported
separately and is not part of this deposit. The gyrokinetic and surrogate training ran on a GPU high-performance-computing
campaign, with the reduced-order and analytic layers on an in-house node; no hardware model or vendor is named, and no
compute-cost information is part of this record.

Contact: **https://www.kronosfusionenergy.com/contact**
