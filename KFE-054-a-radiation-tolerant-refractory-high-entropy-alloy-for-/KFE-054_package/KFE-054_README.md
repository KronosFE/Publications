# KFE-054: A Radiation-Tolerant Refractory High-Entropy Alloy for Fusion Plasma-Facing Components

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.47.
DOI **10.5281/zenodo.24546865** (supersedes 10.5281/zenodo.22645868).
Author: P. I. Ford. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
The plasma-facing materials basis for **Hyperion**, the compact negative-triangularity spherical-tokamak breeder, and
for the hot surfaces of the wider Kronos line. A compact breeder's surfaces must keep their strength at high
temperature, absorb 14 MeV neutron damage without swelling or embrittling, and decay to a clearable waste class, and no
legacy plasma-facing alloy meets that combination at once. This record identifies one radiation-tolerant refractory
high-entropy alloy (RHEA), the chromium-free equiatomic W-Ta-V-Ti solid solution, establishes the physics that makes it
single-phase and radiation-tolerant, and gives a scalable two-route processing path. The alloy is the survivor of a
two-stage screen, a CHGNet machine-learning interatomic-potential pass over 3,162 candidate compositions (2,853
mechanically admissible) followed by density-functional-theory confirmation on special quasi-random structures.

This is a **presentation and packaging** release of the public baseline, with minor corrections to wording and stated values. Every public number is held exactly to the
frozen v1 deposit; nothing is re-derived, and no value is changed.

## The headline anchors (public canon)
- **The flagship alloy, gate BR-L2-A35.** The chromium-free equiatomic W-Ta-V-Ti solid solution has a converged DFT
  formation energy of **+0.003 eV/atom**, near-neutral by design. The configurational entropy is R ln4 =
  **11.53 J/mol/K**, the atomic-size mismatch is **4.05%** and the valence-electron concentration is **5.00**, all
  inside the single-phase-BCC window, and the entropy-stabilization ratio Omega = Tm dSmix / |dHf| reaches **about 111**
  at a melting point of **2,777 K**, two orders of magnitude above the Omega = 1.1 threshold.
- **The screen, gate BR-SX-01.** A CHGNet machine-learning interatomic-potential screen of **3,162** compositions keeps
  **2,853** body-centred-cubic-admissible candidates and four low-activation leads before any DFT is spent.
- **Two-code cross-validation, gate BR-L2-A9.** The central formation energy is reproduced by two independent plane-wave
  solvers (+0.0147 and +0.016 eV/atom), agreeing to **0.002 eV/atom** and converging the value to near-neutral.
- **Helium swelling, gate BR-L2-A26.** Reaction-rate theory gives **0.024%** volumetric swelling in tungsten and
  **0.017%** in a ferritic Fe-9Cr comparator at **226 appm** helium per full-power-year, far below the **1 to 5 percent**
  plasma-facing limit; a dense population of about 0.63 nm bubbles that never coarsen into voids, corroborated by a
  fleet kinetic-Monte-Carlo run.
- **Displacement production, gate BR-L2-A24.** A 15 keV cascade produces only **52.7** NRT displacements in tungsten
  against **108.8** in iron; the first-wall damage rate the alloy tolerates is **18.85 to 19.66 dpa/fpy** (BR-L1-A13,
  BR-SX-02).
- **Ductility, gate BR-SX-05.** A reduced-order elastic screen finds every screened composition Born-stable and ductile,
  Pugh B/G in **[1.83, 2.22]**, above the 1.75 ductile/brittle line.
- **Activation, gates BR-L1-A10, ENV-A2.** The clean {W,Ta,V,Ti,Cr} palette decays from ILW+ at one year to clearable
  by **100 years** with a long-lived fraction of **zero**; the contrast is a Nb/Zr/Mo-bearing comparator that plateaus
  at ILW+ indefinitely.
- **Design point, gate BR-L1-A12.** I_p 9.66 MA, B_0 8.0 T, centrepost 16.84 T, R_0 1.20 m, aspect ratio 2.5,
  delta -0.30, kappa 2.0, Q 3.076, P_fus 85.04 MW.

## The honest gate
One gate is carried openly. This is a **computationally grounded design, not a qualified material**. The formation
energies are near-neutral, marginally positive for the tantalum-bearing members, so thermodynamic stability rests on the
finite-temperature entropy term rather than a strongly negative enthalpy; the single-phase claim is a free-energy
argument that a **dense-mesh DFT refinement is confirming to the final digit**, and the **full DFT elastic tensor** that
would replace the reduced-order Pugh screen is deferred to a dedicated calculation. The confirming measurement is
experimental: **synthesized coupons** with XRD single-phase verification and post-irradiation examination of swelling
and mechanical properties, along the two processing routes. Until those coupons exist the alloy is a computationally
grounded design; the value of the present work is that it makes the target composition, its stability physics, and its
manufacturing route explicit enough to test.

## Contents of this package
```
KFE-054_README.md             this file
KFE-054_CITATION.cff          machine-readable citation
KFE-054_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-054_RELATED.md            human-readable interlink index
KFE-054_PROVENANCE.md         codes, canon anchor, firewall, v1->v2 changelog
KFE-054_REPRODUCE.md          environment + step-by-step re-run
KFE-054_DATA_DICTIONARY.md    field definitions for every data file
KFE-054_NOTICE.md             copyright + rights + no-competing-interests
KFE-054_LICENSE               Apache-2.0 (code / scripts)
KFE-054_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-054_CONTACT.md            public contact -> /contact
KFE-054_MANIFEST.txt          file list (generated)
KFE-054_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-054_public_anchors.json
data/     KFE-054_canonical_anchors.csv · KFE-054_family.csv · KFE-054_omega.csv · KFE-054_swelling.csv · KFE-054_displacement.csv · KFE-054_activation.csv · KFE-054_gates.csv/.json
figures/  KFE-054_fig1_formation.{png,svg} · KFE-054_fig2_omega.{png,svg} · KFE-054_fig3_swelling.{png,svg} · KFE-054_figures_index.csv
scripts/  KFE-054_make_figures.py · KFE-054_verify_canon.py · KFE-054_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-054_make_figures.py        # regenerate all three figures from data/
python3 KFE-054_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property content, and no legal
or review meta. All numerical values are frozen public-canon anchors, each carrying its gate serial; the serials resolve
in the Physics De-Risking Register (KFE-001). The breeder makes no net-electricity claim, and economics is reported
separately and is not part of this deposit. The heavy electronic-structure and cascade solves ran on a GPU
high-performance-computing campaign, with the reduced-order radiation, elasticity and analytic layers cross-checked on
an in-house verification node; no hardware model or vendor is named, and no compute-cost information is part of this
record.

Contact: **https://www.kronosfusionenergy.com/contact**
