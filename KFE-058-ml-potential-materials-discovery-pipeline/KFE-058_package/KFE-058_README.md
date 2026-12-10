# KFE-058: A Machine-Learning Interatomic-Potential to Activation-Transport Pipeline for Low-Activation Fusion Alloy Discovery

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.51.
DOI **10.5281/zenodo.24546869** (supersedes 10.5281/zenodo.22645797).
Author: P. I. Ford. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
The reusable **discovery method** behind the Kronos low-activation plasma-facing alloys. Choosing a plasma-facing alloy
for a fusion plant is a search against two filters in genuine tension: thermodynamic stability, which favours heavy,
cohesive refractory metals, and neutron activation, which favours light, short-activating elements. Finding a
mechanically good alloy first and checking its activation last wastes the search if the activation turns out to be
unacceptable. This record formalises and demonstrates a **three-stage pipeline** that carries activation as a
first-class filter, co-equal with stability, from the first stage:

1. a CHGNet universal machine-learning interatomic-potential **screen** of 3,162 candidate compositions to 2,853
   single-phase body-centred-cubic survivors, at near-DFT accuracy and roughly three orders of magnitude lower cost;
2. a plane-wave density-functional-theory **confirm** that re-bases the strongly negative machine-learned ranking to a
   near-neutral, entropy-stabilized set and, in doing so, measures the surrogate error; and
3. an OpenMC to FISPACT/ALARA activation **down-select** that keeps only compositions at or below the accepted waste
   class at 100 years.

This is a **presentation and packaging** release of the public baseline, with minor corrections to wording and stated values. Every public number is held exactly to the
frozen v1 deposit; nothing is re-derived, and no value is changed. The alloy *results* are reported in the companion
low-activation-alloy records; this record reports and validates the *method*.

## The headline anchors (public canon)
- **The pipeline, gate KX-L1-A4.** A three-stage screen, confirm and activation down-select with a fixed seed
  (**20260726**) and the ENDF/B-VIII.0 cross-section library, deterministic up to Monte-Carlo statistics.
- **Stage 1, gate BR-SX-01.** A CHGNet screen of **3,162** compositions keeps **2,853** single-phase BCC survivors; the
  four primary leads rank at **minus 0.393** (blanket), minus 0.286 (divertor), minus 0.231 (first wall) and
  minus 0.209 eV/atom (DEC electrode) on the CHGNet proxy (BR-L2-A8).
- **Stage 2 surrogate error, gate BR-L2-A9.** Against DFT the CHGNet formation energies run **0.1 to 0.3 eV/atom**
  over-bound, with a flagged **minus 0.41 eV/atom** blanket outlier (an Al-Ti intermetallic off the BCC manifold) and a
  swapped first-wall/DEC order; the central divertor lead relaxes in 12 ionic steps to +0.0156 eV/atom, two-code
  cross-validated at +0.0147 and +0.016 (agree to 0.002), with a tungsten BCC smoke test at minus 12.76 eV/atom.
- **Stage 2 re-basing, gate BR-L2-A35.** DFT confirms a near-neutral set from **+0.021** (blanket) to **minus 0.015**
  eV/atom (tantalum-free DEC), flagship WTaVTi equiatomic at **+0.003**; the configurational-entropy term
  T dS_conf (about **0.25 eV/atom** at a fabrication temperature of order 1800 K) dwarfs every enthalpy, so each lead is
  a single-phase solid solution.
- **Stage 3 activation, gates ENV-A2, BR-L1-A10.** At a bounding activation flux **6.30e16** n/cm2/s (about 110x the design first-wall flux 5.63e14, BR-L2-A23; 4.04e15 above 10 MeV,
  175-group VITAMIN-J, 315 inventory rows), the clean **{W,Ta,V,Ti,Cr}** palette follows ILW+ to LLW to clearable by
  **100 years** with a long-lived fraction of **0.0**, Class C or below with no greater-than-Class-C; the dirty Nb/Zr/Mo
  references stay ILW+ with a long-lived fraction of **1.0**.
- **Design point, gate BR-L1-A12.** I_p 9.66 MA, B_0 8.0 T, centrepost 16.84 T, R_0 1.20 m, aspect ratio 2.5,
  delta -0.30, kappa 2.0, Q 3.076, P_fus 85.04 MW; the 14 MeV source is normalized to this power.

## The honest gate
One gate is carried openly. The stage-1 stability score is a formation energy against **elemental references only**, a
**hull proxy** rather than a true convex-hull test against competing binary and intermetallic phases, so it can misrank
near-degenerate compositions and, for off-BCC chemistries such as the Al-rich blanket lead, mis-state the magnitude by
up to about **0.4 eV/atom**. This is exactly why the DFT confirm stage is **load-bearing**, not optional. Two further
open items are named plainly: full thermodynamic qualification requires a finite-temperature free-energy calculation
against competing phases and, ultimately, experimental single-phase confirmation (carried in the materials companions);
and the stage-3 activation model here is a single-spectrum, first-wall-flux inventory whose class boundaries would shift
with the local spectrum, with the full three-dimensional rigorous-two-step shutdown-dose mapping carried in the
neutronics companion. Neither caveat weakens the method, whose value is that it surfaces both the surrogate error and
the activation filter early, where they can steer the search, rather than late.

## Contents of this package
```
KFE-058_README.md             this file
KFE-058_CITATION.cff          machine-readable citation
KFE-058_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-058_RELATED.md            human-readable interlink index
KFE-058_PROVENANCE.md         codes, canon anchor, firewall, v1->v2 changelog
KFE-058_REPRODUCE.md          environment + step-by-step re-run
KFE-058_DATA_DICTIONARY.md    field definitions for every data file
KFE-058_NOTICE.md             copyright + rights + no-competing-interests
KFE-058_LICENSE               Apache-2.0 (code / scripts)
KFE-058_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-058_CONTACT.md            public contact -> /contact
KFE-058_MANIFEST.txt          file list (generated)
KFE-058_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-058_public_anchors.json
data/     KFE-058_canonical_anchors.csv · KFE-058_chgnet_screen.csv · KFE-058_surrogate_offset.csv · KFE-058_dft_confirmed.csv · KFE-058_activation.csv · KFE-058_attrition.csv · KFE-058_inventory_1yr.csv · KFE-058_gates.csv/.json
figures/  KFE-058_fig1_offset.{png,svg} · KFE-058_fig2_confirmed.{png,svg} · KFE-058_fig3_activation.{png,svg} · KFE-058_figures_index.csv
scripts/  KFE-058_make_figures.py · KFE-058_verify_canon.py · KFE-058_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-058_make_figures.py        # regenerate all three figures from data/
python3 KFE-058_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property content, and no legal
or review meta. All numerical values are frozen public-canon anchors, each carrying its gate serial; the serials resolve
in the Physics De-Risking Register (KFE-001). The breeder makes no net-electricity claim, and economics is reported
separately and is not part of this deposit. The heavy relaxations ran on a GPU high-performance-computing campaign, with
the reduced-order and inventory post-processing on an in-house verification node; no hardware model or vendor is named,
and no compute-cost information is part of this record.

Contact: **https://www.kronosfusionenergy.com/contact**
