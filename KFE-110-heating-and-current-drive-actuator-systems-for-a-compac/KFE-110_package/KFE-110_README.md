# KFE-110: Heating and Current-Drive Actuator Systems for a Compact Spherical-Tokamak Breeder

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.103.
DOI **10.5281/zenodo.24546957** (supersedes 10.5281/zenodo.22645872).
Authors: P. I. Ford, G. L. Kulcinski. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
The heating and current-drive (H&CD) actuator system for the **Hyperion** breeder, derived from its duty rather
than assembled from a hardware catalogue. In a solenoid-poor spherical tokamak almost the entire plasma current must
be sustained non-inductively, so current drive, not heating, is the pacing duty. This record fixes that duty from the
frozen design point, writes the four sources (NBI, ECH/ECCD, ICRF, LHCD) as explicit governing equations, poses the
allocation of power across them as a constrained optimisation whose shadow prices make drive efficiency the binding
quantity, gives the coupled fixed-point numerical formulation and the GPU code stack behind every number, and specifies
six real-time controllers each with an explicit acceptance test and a maturity-gated path to authority.

This is a **presentation and packaging** release of the public baseline, with minor corrections to wording and stated values. Every public number is held exactly to the
frozen v1 deposit; nothing is re-derived, and no value is changed.

## The headline anchors (public canon)
- **The duty, from the design point (BR-L1-A1).** Sustain I_p **9.66 MA** at R_0 **1.20 m**, B_0 **8 T**, elongation
  **2.0** in a negative-triangularity (**-0.30**) regime at Q **3.076** and P_fus **85.04 MW**. The gain-basis heating
  is P_aux = P_fus/Q = **27.6 MW**.
- **Bootstrap fraction (BR-L2-A6).** A first-principles neoclassical drift-kinetic solution gives f_bs = **0.155**
  (NEO 0.15501), cross-checked against the Sauter parallel bootstrap (BR-L2-A16). The large trapped fraction
  (f_t ~ **0.63** at epsilon **0.40**) enhances the coefficients, but flat profiles and a low q_95 = **3.0** keep the
  value modest.
- **The current-drive duty (BOM-07).** With f_bs = 0.155, the actuators must drive I_CD = (1 - f_bs) I_p =
  **8.16 MA**. At a normalized drive efficiency gamma_CD = **0.331** (inside the **0.20 to 0.40** physical band) this
  needs an injected drive power P_CD = **118.5 MW**, more than four times the 27.6 MW gain-basis heating. The breeder
  is therefore a current-drive-dominated, deliberately subcritical neutron source; drive **efficiency**, not raw power, is the quantity to optimise.
- **Electron-cyclotron landscape (BOM-08).** Fundamental f_ce = **224 GHz** at 8 T, O-mode cutoff f_pe = **180 GHz**
  for n_e20 = **4.00**; the controlling ratio wpe/wce = **0.80** gives an underdense core (O-/X-mode accessible) and an
  overdense edge (electron-Bernstein-wave coupling).
- **Impurity-radiation budget (BR-L2-A29).** Tungsten radiates **0.19 MW** of core line radiation per ppm of
  concentration, a factor **39** above argon; the heating cluster schedules against this budget.
- **Port and window (BOM-06, KX-L1-A21).** The equatorial-port-area demand **0.720 m^2** saturates the **0.719 m^2**
  envelope, NBI-dominated at **67 percent**, with the beam dog-leg costing **-0.4 percent** on the local
  tritium-breeding ratio; the admissible current window is I_p in **[8.779, 9.656] MA** over q_95 in [2.7, 3.3],
  bounded above by the centrepost damage ceiling **18.85 dpa per full-power year**.

## The honest gate
One assumption bounds the claims. The governing physics and the design-point figures (f_bs = 0.155, I_CD = 8.16 MA,
gamma_CD = 0.331, the frequency landscape, and the port and radiation budgets) are reproduced, frozen register anchors.
The six controllers are specified and validated against high-fidelity plant-twin simulation but **not yet on hardware**;
hardware-in-the-loop validation on the actuator benches (the negative-ion beam source at full energy, the 224 GHz
gyrotron, and the ICRF antenna under time-varying loading) is the confirming step, entered on the same maturity gate
that governs every controller in the architecture. The 224 GHz gyrotron in particular is at the frontier of tube
development and is flagged as a technology-readiness item.

## Contents of this package
```
KFE-110_README.md             this file
KFE-110_CITATION.cff          machine-readable citation
KFE-110_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-110_RELATED.md            human-readable interlink index
KFE-110_PROVENANCE.md         codes, canon anchor, firewall, v1->v2 changelog
KFE-110_REPRODUCE.md          environment + step-by-step re-run
KFE-110_DATA_DICTIONARY.md    field definitions for every data file
KFE-110_NOTICE.md             copyright + rights + no-competing-interests
KFE-110_LICENSE               Apache-2.0 (code / scripts)
KFE-110_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-110_CONTACT.md            public contact -> /contact
KFE-110_MANIFEST.txt          file list (generated)
KFE-110_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-110_public_anchors.json
data/     KFE-110_canonical_anchors.csv · KFE-110_current_budget.csv · KFE-110_power_ledger.csv · KFE-110_cd_efficiency.csv · KFE-110_ech.csv · KFE-110_radiation.csv · KFE-110_window.csv · KFE-110_complement.csv · KFE-110_controllers.csv · KFE-110_gates.csv/.json
figures/  KFE-110_fig1_budget.{png,svg} · KFE-110_fig2_cd_efficiency.{png,svg} · KFE-110_fig3_radiation.{png,svg} · KFE-110_figures_index.csv
scripts/  KFE-110_make_figures.py · KFE-110_verify_canon.py · KFE-110_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-110_make_figures.py        # regenerate all three figures from data/
python3 KFE-110_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property content, and no legal
or review meta. All numerical values are frozen public-canon anchors, each carrying its serial; the serials resolve in
the Physics De-Risking Register (KFE-001). The product lines are named by function: the breeder (Hyperion) is the
machine this actuator system serves, with a fuel mission and no net-electricity claim; the burner (Aegis and MetroVolt)
is a separate machine. The breeder centrepost (16.84 T) and the burner plug coil (26.49 T) are held distinct
throughout, and the breeder's and burner's RF duties are never conflated. The training and sweep solves ran on a GPU
high-performance-computing campaign; no hardware model or vendor is named, and no compute-cost information is part of
this record. Economics, siting and service-level content are reported separately and are not part of this deposit.

Contact: **https://www.kronosfusionenergy.com/contact**
