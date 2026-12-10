# KFE-020: Toroidal Rotation, Flow-Shear Stabilization and Error-Field Correction in a Compact Spherical-Tokamak Breeder

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.13.
DOI **10.5281/zenodo.24546806** (supersedes 10.5281/zenodo.22645907).
Authors: P. I. Ford, G. L. Kulcinski. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
The active-stabilization layer of **Hyperion**, the compact negative-triangularity spherical-tokamak breeder.
A machine that operates near its no-wall stability limit is not held there passively. Toroidal rotation, sheared
E x B flow, and the correction of residual error fields are the layer that keeps a quiet core quiet and keeps a
rotating plasma from braking into a locked mode. This record assembles that layer from first principles on one
frozen design point: it solves the stability base, anchors the rotation profile in a full drift-kinetic bootstrap
calculation, quantifies the intrinsic error-field tolerance, and specifies the flow-shear, locked-mode and
vertical-stability controllers with pre-set acceptance criteria.

This is a **presentation and packaging** release of the public baseline, with minor corrections to wording and stated values. Every public number is held exactly to
the frozen v1 deposit; nothing is re-derived, and no value is changed.

## The headline anchors (public canon)
- **Design point, gate BR-L2-A19.** The Kronos Hyperion breeder at its frozen point: I_p 9.66 MA, delta -0.30,
  B_0 8.0 T (centrepost 16.84 T), kappa 2.0, R_0 1.20 m, aspect ratio 2.5, Q 3.076, P_fus 85.04 MW.
- **Stability base and binding constraint, gate BR-L2-A19.** The confinement region (outside q=1, psi_N > 0.72)
  is Mercier-stable with the margin growing from +0.23 to +47 edgeward and infinite-n ballooning-stable at
  alpha_max ~ 0.55. The binding constraint is the n=1 external kink: beta_N 2.13 sits below the no-wall Troyon
  limit with a **1.31x** margin (1.64x to the ideal wall); on the native beta definition (2.44) the margin reads
  1.15x.
- **Rotation from first principles, gate BR-L2-A16.** A full linearized-Fokker-Planck NEO calculation gives a
  parallel bootstrap current **0.811 / 0.843 / 0.873x** the Sauter value at r/a 0.5 / 0.6 / 0.7 in the banana
  regime (nu*_e ~ 0.012), removing a systematic ~17% over-prediction (the register's "~83% of Sauter").
- **Error-field tolerance, gate BR-CX-33.** High operating density raises the 2/1 locked-mode penetration
  threshold to b_th ~ **9.8e-4**; at <=1 mm coil assembly the intrinsic resonant field stays a factor **2.3**
  below it, so the breeder is intrinsically error-field tolerant and can run without resonant-magnetic-perturbation
  (RMP) coils.
- **Flow-shear window, gate BR-L2-A16.** The reduced-model E x B shearing rate exceeds the companion-gyrokinetic
  marginal growth-rate band over the outer confinement region, so the suppression criterion is reachable with the
  intrinsic diamagnetic field alone.
- **Vertical mode, gate BV-03.** Open-loop gamma_tau_w **8.05** at kappa 2.0 (gamma_z ~ 677/s); a PD controller
  (fast pole -964/s) arrests a 5 mm displacement within **3.5 ms** with a ~49 MVA converter.

## The honest findings
Three gates are stated openly. First, the global n=1 margin is a Troyon-coefficient comparison, not an
eigenvalue; the owed computation is a full global delta-W resistive-wall-mode eigenvalue solve (DCON/MARS, gate
BR-L2-A19-RW) with rotation and wall-coupling terms. Second, the disruption current-quench window (tau_CQ ~ 7-19
ms, gate BR-L2-A10) is an L/R estimate grounded in the verified NIMROD equilibrium; the resistive semi-implicit
advance did not converge to a dynamic quench on this build, so no simulated tau_CQ is claimed. Third, the E x B
suppression window and the error-field threshold are reduced-model and empirical respectively. None changes the
qualitative picture; each is a fidelity upgrade, not a reversal.

## Contents of this package
```
KFE-020_README.md             this file
KFE-020_CITATION.cff          machine-readable citation
KFE-020_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-020_RELATED.md            human-readable interlink index
KFE-020_PROVENANCE.md         codes, canon anchor, firewall, v1->v2 changelog
KFE-020_REPRODUCE.md          environment + step-by-step re-run
KFE-020_DATA_DICTIONARY.md    field definitions for every data file
KFE-020_NOTICE.md             copyright + rights + no-competing-interests
KFE-020_LICENSE               Apache-2.0 (code / scripts)
KFE-020_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-020_CONTACT.md            public contact -> /contact
KFE-020_MANIFEST.txt          file list (generated)
KFE-020_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-020_public_anchors.json
data/     KFE-020_canonical_anchors.csv · KFE-020_margins.csv · KFE-020_bootstrap.csv · KFE-020_error_field.csv · KFE-020_vertical.csv · KFE-020_gates.csv/.json
figures/  KFE-020_fig1_kink_ladder.{png,svg} · KFE-020_fig2_bootstrap.{png,svg} · KFE-020_fig3_error_field.{png,svg} · KFE-020_figures_index.csv
scripts/  KFE-020_make_figures.py · KFE-020_verify_canon.py · KFE-020_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-020_make_figures.py        # regenerate all three figures from data/
python3 KFE-020_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property content, and no
legal or review meta. All numerical values are frozen public-canon design-point anchors, each carrying its gate
serial; the serials resolve in the Physics De-Risking Register (KFE-001). The breeder makes no net-electricity
claim, and economics is reported separately and is not part of this deposit. The computationally dominant
drift-kinetic, gyrokinetic and extended-MHD solves ran on a GPU high-performance-computing campaign, cross-checked
on an in-house verification node, with no hardware model or vendor named.

Contact: **https://www.kronosfusionenergy.com/contact**
