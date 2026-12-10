# KFE-047: Real-Time Detachment Control for a Super-X Divertor in a Compact Spherical-Tokamak Breeder

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.40.
DOI **10.5281/zenodo.24546856** (supersedes 10.5281/zenodo.22645874).
Author: P. I. Ford. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
The real-time detachment control for the power exhaust of **Hyperion**, the compact negative-triangularity
spherical-tokamak breeder. A compact, high-power-density breeder concentrates its entire exhaust behind a small first
wall, so detachment is not an operating option but a design requirement, and holding it at full power against
disturbances is a real-time control problem. This record establishes the plant from a converged edge solve, shows why
deuterium alone cannot detach at design power so that impurity seeding is mandatory, states the impurity budget seeding
must respect, and specifies and demonstrates the three coupled controllers that hold the resulting window behind a
certified radiative-collapse guard.

This is a **presentation and packaging** release of the public baseline, with minor corrections to wording and stated values. Every public number is held exactly to the
frozen v1 deposit; nothing is re-derived, and no value is changed.

## The headline anchors (public canon)
- **The detachment plant, gate BR-L2-A21.** A converged UEDGE edge solve scoped to the breeder drives the Super-X target
  from an attached **14.4 eV**, through a marginal **5.28 eV** on the 5 eV threshold, to a cold **1.05 eV** at onset,
  where the divertor-to-upstream density ratio reaches **31.0**, agreeing with an independent one-dimensional arbiter
  (about **27**) to within **15%**.
- **Seeding is mandatory, gate BR-L2-A21.** Scaling the two-point-model onset to the design parallel heat flux near
  **12 GW/m2** places the deuterium-only detachment density at **one to two times** the Greenwald value
  (n_GW about 1.3e21 m-3), an operating point above the density limit and therefore physically inaccessible. Density
  alone cannot detach the breeder Super-X divertor at design exhaust.
- **The impurity budget, gate BR-L2-A29.** Coronal cooling curves give argon a small core loss
  (**1.45e-33 W m3** at 15 keV) that rises about **13 times** toward the 100 eV edge, so argon radiates where it is
  wanted; tungsten radiates hard everywhere (**5.70e-32 W m3** at 15 keV, mean charge about 62). The tungsten add-on is
  **0.19 MW per ppm**, so holding core tungsten below **3 ppm** keeps the add-on under 13% of the **4.670 MW** core
  radiation budget (bremsstrahlung 3.117 MW, synchrotron 1.553 MW; Z_eff 1.158).
- **The geometric margin, gates HX-14, BR-CX-02, BR-L2-A11-SUM.** The Super-X leg cuts the attached target **8-fold**
  from **1370** to **171 MW/m2** (heat-flux width 0.21 mm, parallel flux 27.4 GW/m2), a further radiative dissipation of
  about **94%** brings it below the **10 MW/m2** limit (detachment near 91%), and a double null splits the surface load a
  further **1.8-fold** (8.0 to **4.4 MW/m2**). Stacking the levers walks the required core argon seed fraction from
  **6.4%** down a ladder to a core-tolerable **0.5%** or less.
- **The control complement, gates CTRL-FRONT, CTRL-GUARD.** Three coupled controllers hold the window: a
  detachment-front regulator with two-point-model feedforward that holds the target at a **3 eV** set-point, a
  radiated-power-fraction controller regulating the 0.90 to 0.94 dissipation window, and a radiative-collapse guard cast
  as a control-barrier quadratic program. On a reduced-order model calibrated to the frozen anchors the regulator holds
  detachment through a **+35%** exhaust-power transient that reattaches the open loop, and the guard caps an over-seed
  command (set-point step 0.75 to 0.92) exactly on the collapse boundary.
- **Supporting levers, gates BR-L2-A27, BR-L1-A9.** A strike-point sweeper rests on a deuterium-on-tungsten sputter
  yield of **1.35e-2** atoms per ion with sub-monolayer-per-pulse net erosion; a heat-flux limiter acts against a blanket
  that carries **95.2 MW** with passive decay-heat rejection below **710 degC**.
- **Design point, gate BR-L1-A12.** I_p 9.66 MA, B_0 8.0 T, centrepost 16.84 T, R_0 1.20 m, aspect ratio 2.5, delta
  -0.30, kappa 2.0, Q 3.076, P_fus 85.04 MW.

## The honest findings
Two honest gates are carried openly. First, the closed-loop results are reduced-order demonstrations of the control
laws on a model calibrated to the frozen anchors, pre-registered targets for the confirming high-fidelity solve, and
are not plant or hardware measurements. Second, the detachment window rests on a converged but reduced UEDGE solve whose
onset ratio agrees with a one-dimensional arbiter to 15%; the absolute-threshold arbiter is the fully two-dimensional
SOLPS-ITER solve coupled to EIRENE, which is built (geometry and full deck) but grid-topology-blocked for the stacked
Super-X geometry, so no first-principles two-dimensional detachment number is quoted and nothing is fabricated in its
place. The present UEDGE result and the one-dimensional arbiter bracket its expected answer; it is the one open
confirming calculation.

## Contents of this package
```
KFE-047_README.md             this file
KFE-047_CITATION.cff          machine-readable citation
KFE-047_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-047_RELATED.md            human-readable interlink index
KFE-047_PROVENANCE.md         codes, canon anchor, firewall, v1->v2 changelog
KFE-047_REPRODUCE.md          environment + step-by-step re-run
KFE-047_DATA_DICTIONARY.md    field definitions for every data file
KFE-047_NOTICE.md             copyright + rights + no-competing-interests
KFE-047_LICENSE               Apache-2.0 (code / scripts)
KFE-047_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-047_CONTACT.md            public contact -> /contact
KFE-047_MANIFEST.txt          file list (generated)
KFE-047_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-047_public_anchors.json
data/     KFE-047_canonical_anchors.csv - KFE-047_detach_scan.csv - KFE-047_ladders.csv - KFE-047_closedloop.csv - KFE-047_gates.csv/.json
figures/  KFE-047_fig1_detach_scan.{png,svg} - KFE-047_fig2_ladders.{png,svg} - KFE-047_fig3_closedloop.{png,svg} - KFE-047_figures_index.csv
scripts/  KFE-047_make_figures.py - KFE-047_verify_canon.py - KFE-047_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-047_make_figures.py        # regenerate all three figures from data/
python3 KFE-047_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property content, and no
legal or review meta. All numerical values are frozen public-canon design-point anchors, each carrying its gate
serial; the serials resolve in the Physics De-Risking Register (KFE-001). The breeder makes no net-electricity
claim, and economics is reported separately and is not part of this deposit. The heavy first-principles and
Monte-Carlo work ran on a GPU high-performance-computing campaign, with the fast analytic control-side numerics
cross-checked on an in-house node; no hardware model or vendor is named.

Contact: **https://www.kronosfusionenergy.com/contact**
