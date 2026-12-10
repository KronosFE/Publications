# KFE-015: Vertical Stability at High Elongation in a Compact Spherical-Tokamak Breeder

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.8.
DOI **10.5281/zenodo.24546765** (supersedes 10.5281/zenodo.22645834).
Author: P. I. Ford. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
The vertical-stability and control case for **Hyperion**, the compact negative-triangularity spherical-tokamak
breeder. Elongation is the lever that lets a compact machine hold a multi-mega-ampere current, and the same
magnetic shape that elongates the plasma leaves it unstable to a rigid vertical displacement, an axisymmetric mode
with no restoring force from the plasma itself. This record poses the vertical-control problem formally, from the
massless rigid-displacement force balance through the passive-vessel circuit to a proportional-derivative feedback
loop closed on the poloidal-field coils, and answers four quantitative questions: how fast the open-loop mode is,
whether feedback arrests it and with what margin, how much elongation headroom remains and how the converter
rating scales toward it, and whether the disruption endpoint is a bounded structural load.

This is a **presentation and packaging** release of the public baseline, with minor corrections to wording and stated values. Every public number is held exactly to
the frozen v1 deposit; nothing is re-derived, and no value is changed.

## The headline anchors (public canon)
- **Equilibrium substrate, gate BR-L1-A12.** The analysis is evaluated on the canonical free-boundary
  Grad-Shafranov equilibrium (I_p 9.66 MA, B_0 8.0 T, centrepost 16.84 T, R_0 1.20 m, aspect ratio 2.5,
  delta -0.334; beta_p 0.371, q_95 2.90, l_i 1.40, beta_N 2.13), which supplies the mutual-inductance gradients,
  the field decay index and hence the destabilizing stiffness and the wall coupling.
- **Open-loop mode, gate BV-03.** On an SS316 vacuum vessel of wall time tau_w 11.9 ms, the normalized vertical
  growth at kappa 2.0 is gamma_tau_w **8.05**, a destabilizing-wall coupling k-hat **0.890** (89% of the way to
  the ideal-wall limit), a growth rate of **677 /s** and a growth time of **1.48 ms**, NSTX-class.
- **Feedback control, gate BV-03.** A proportional-derivative law on the PF coils has a stiffness threshold
  K_p* **30302 V/m** and a damping threshold K_d* ~ **1156** (analytic and eigenvalue thresholds agree to better
  than 1%); at the operating gains the closed-loop poles are a fast **-964 /s** (arrest) and a slow -14 /s. A 5 mm
  seed peaks at **8.1 mm** at **3.54 ms** and reverses; the PF converter is rated at about **49 MVA**
  (10.1 kV, 4.9 kA, 5.0 kA/ms).
- **Elongation headroom, gate BR-CX-06.** gamma_tau_w(kappa) = 6.44/(kappa_c - kappa), critical kappa_c ~ **2.8**;
  the feedback ceiling gamma_tau_w 15 admits kappa_max ~ **2.37**, so kappa 2.0 sits **19%** below the
  controllable limit, with the converter rating rising super-linearly from **49 to 91 MVA**.
- **VDE endpoint, gate QS-14.** For a current quench tau_CQ 7-19 ms (NIMROD L/R estimate) at I_p ~ 9.62 MA, the
  halo current is ~ **2.9 MA** (halo fraction ~0.30, ITER-class), the peak vertical force ~ **23 MN**, with
  sideways ~19 MN and eddy ~16 MN inside the same envelope: a bounded structural specification.
- **Real-time equilibrium, gate KX-L1-A11.** A physics-informed neural surrogate reproduces the FreeGS ground
  truth at RMS flux error **0.139%** and a **2877x** speed-up, making the equilibrium substrate available inside
  the real-time control loop.

## The honest finding
The vertical model is a reduced massless rigid-displacement two-state RZIp model with a lumped active coil and a
single passive-wall eigenmode, order-correct and calibrated to the canonical equilibrium. The confirming
calculation is a distributed vessel-eddy eigenmodel of the CREATE-L / CREATE-NL+ / CarMa class, run over a family
of free-boundary equilibria, which resolves the full passive-structure current distribution and the as-built
PF-coil geometry without the single-mode lumping (gate BR-L2-A19-RW). Relatedly, the current-quench window is an
equilibrium-grounded L/R estimate from NIMROD, not a converged dynamic-quench simulation. Neither is expected to
move the conclusion; both would replace the reduced anchors with as-built values.

## Contents of this package
```
KFE-015_README.md             this file
KFE-015_CITATION.cff          machine-readable citation
KFE-015_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-015_RELATED.md            human-readable interlink index
KFE-015_PROVENANCE.md         codes, canon anchor, firewall, v1->v2 changelog
KFE-015_REPRODUCE.md          environment + step-by-step re-run
KFE-015_DATA_DICTIONARY.md    field definitions for every data file
KFE-015_NOTICE.md             copyright + rights + no-competing-interests
KFE-015_LICENSE               Apache-2.0 (code / scripts)
KFE-015_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-015_CONTACT.md            public contact -> /contact
KFE-015_MANIFEST.txt          file list (generated)
KFE-015_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-015_public_anchors.json
data/     KFE-015_canonical_anchors.csv · KFE-015_gates.csv/.json · KFE-015_response.csv · KFE-015_elongation.csv · KFE-015_vde_loads.csv
figures/  KFE-015_fig1_response.{png,svg} · KFE-015_fig2_elongation.{png,svg} · KFE-015_fig3_vde_loads.{png,svg} · KFE-015_figures_index.csv
scripts/  KFE-015_make_figures.py · KFE-015_verify_canon.py · KFE-015_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-015_make_figures.py        # regenerate all three figures from data/
python3 KFE-015_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property content, and no
legal or review meta. All numerical values are frozen public-canon design-point anchors, each carrying its gate
serial; the serials resolve in the Physics De-Risking Register (KFE-001). The breeder makes no net-electricity
claim, and economics is reported separately and is not part of this deposit. The computationally dominant
equilibrium and extended-MHD work ran on a GPU high-performance-computing campaign; the reduced-order gates of this
paper run on an in-house verification node, with no hardware model or vendor named.

Contact: **https://www.kronosfusionenergy.com/contact**
