# KFE-065: Central-Cell Radial Transport and Interchange/Ballooning MHD Stability in a D–³He Tandem-Mirror Burner

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.58.
DOI **10.5281/zenodo.24546876** (supersedes 10.5281/zenodo.22645854).
Authors: P. I. Ford, R. J. Weggel, C. F. Weggel. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
The two gates that come **before** confinement in **Aegis**, the D–³He tandem-mirror burner of the Kronos line.
Axial confinement is the headline number of a tandem mirror, but it is physically meaningful only after the central
cell is shown to be stable against sideways (interchange/ballooning) MHD motion and after its loss-cone distribution is
shown not to drive velocity-space microinstabilities. This record formalises those gates as explicit equations and
pre-registered acceptance inequalities, evaluates them at the frozen operating point with first-principles
particle-in-cell and kinetic-dispersion calculations, quantifies the global robustness of the point, and closes the
one carried-open channel, central-cell cross-field transport, with an explicit gyro-Bohm sideways-loss budget.

This is a **presentation and packaging** release of the public baseline, with minor corrections to wording and stated values. Every public number is held exactly to the
frozen v1 deposit; nothing is re-derived, and no value is changed.

## The headline anchors (public canon)
- **MHD interchange/ballooning gate, gate AG-DR-03.** The central-cell pressure sits at **beta_c = 0.55**, a factor
  **1.82** below the hard beta = 1 ideal limit and adjacent to the demonstrated gas-dynamic-trap value near 0.6.
  Interchange-unstable in isolation (a/rho_i about **144**, so the finite-Larmor-radius window is only weakly open), the
  cell is held by a min-B anchor that supplies the good-curvature line integral and, through the same coefficient, keeps
  the ballooning eigenvalue positive.
- **DCLC warm-fill threshold, gate BU-L2-A5.** The drift-cyclotron loss-cone growth rate falls monotonically with warm
  fill and crosses zero near **5.9%**, reproducing the kinetic-dispersion and PIC value of **6.25% (= 1/16)** within
  model accuracy. This is a marginal threshold, so a maintained warm-ion fill is a stabilisation requirement rather than
  headroom.
- **AIC growth-rate map, gates BU-L2-A7, AG-CX-07.** The anisotropy-driven Alfven ion-cyclotron branch is not quenched
  by the warm fill. Three independent 1D-hybrid PIC runs find the normalised growth rate flat at **0.037 +/- 0.003**
  across warm-fill fractions 0 to 10 percent (four of four fits, R-squared at least **0.987**): a bounded, fully-mapped
  plug-gate, not a surprise.
- **Ambipolar plug potential, gate BU-L1-A1.** The Boltzmann plug potential is **e phi_c/T_e = ln 16 = 2.77** at the
  design density ratio of **16**, which sets the Pastukhov confinement enhancement; the plug design potential is
  **phi_i = 248.75 keV** behind a **26.49 T** plug coil. Holding the 16-fold ratio is the physical gate on axial
  confinement, carried explicitly.
- **Global robustness, gate KX-L1-A5-BU.** A 40,000-sample global Monte-Carlo returns engineering gain **Q_E = 1.317
  +/- 0.14** with **P(Q_E > 1) = 1.000** and zero failed evaluations; the output means sit within a percent of the
  frozen design anchor (Q_E 1.318, f_n 5.44 percent). The dominant driver is **beta_c (rank correlation 0.93)**, exactly
  the quantity the MHD stabilisation protects.
- **Sideways-loss budget, gate BU-L2-A6.** Central-cell cross-field transport is bounded between the Bohm and gyro-Bohm
  diffusivities; at the design radius a about **1.6 m** the gyro-Bohm sideways confinement time is **tau_perp ~ 0.35 s**
  against about **2 ms** in the pessimistic Bohm bound, the large scale separation **rho_* ~ 1/144** placing the sideways
  loss two orders of magnitude below Bohm.

## The honest gate
One item is open by design. The central-cell radial (cross-field) transport model is a reduced gyro-Bohm/Bohm closure,
not a converged nonlinear turbulence calculation, and it is deliberately excluded from the global UQ; it is being
finalised against the central-cell radial-transport controller (BU-L2-A6). Two secondary caveats follow the same line:
the central-cell **beta_c = 0.55** that drives the gain is a stabilised input held by the anchor rather than a fully
MHD-solved equilibrium at every excursion, and the warm fill that stabilises the DCLC loss-cone leaves the residual
Alfven-ion-cyclotron branch mapped above, a plug-gate caveat, not a showstopper.

## Contents of this package
```
KFE-065_README.md             this file
KFE-065_CITATION.cff          machine-readable citation
KFE-065_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-065_RELATED.md            human-readable interlink index
KFE-065_PROVENANCE.md         codes, canon anchor, firewall, v1->v2 changelog
KFE-065_REPRODUCE.md          environment + step-by-step re-run
KFE-065_DATA_DICTIONARY.md    field definitions for every data file
KFE-065_NOTICE.md             copyright + rights + no-competing-interests
KFE-065_LICENSE               Apache-2.0 (code / scripts)
KFE-065_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-065_CONTACT.md            public contact -> /contact
KFE-065_MANIFEST.txt          file list (generated)
KFE-065_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-065_public_anchors.json
data/     KFE-065_canonical_anchors.csv · KFE-065_mhd_beta.csv · KFE-065_dclc.csv · KFE-065_aic.csv · KFE-065_uq.csv · KFE-065_sideways.csv · KFE-065_gates.csv/.json
figures/  KFE-065_fig1_mhd_beta.{png,svg} · KFE-065_fig2_microstability.{png,svg} · KFE-065_fig3_uq.{png,svg} · KFE-065_figures_index.csv
scripts/  KFE-065_make_figures.py · KFE-065_verify_canon.py · KFE-065_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-065_make_figures.py        # regenerate all three figures from data/
python3 KFE-065_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property content, and no legal
or review meta. All numerical values are frozen public-canon anchors, each carrying its gate serial; the serials
resolve in the Physics De-Risking Register (KFE-001). Function-first naming throughout: the burner (Aegis and MetroVolt)
and the breeder (Hyperion) are named by function, neither machine is framed as a net-power plant, and the engineering
gain Q_E 1.318 is a model closure conditioned on the plug gate; the breeder is a separate machine with a fuel mission
and makes no net-electricity claim. Economics is reported separately and is not part of this deposit. The sampling and
kinetic solves ran on a GPU high-performance-computing campaign; no hardware model or vendor is named, and no
compute-cost information is part of this record.

Contact: **https://www.kronosfusionenergy.com/contact**
