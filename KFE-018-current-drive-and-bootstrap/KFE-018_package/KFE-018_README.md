# KFE-018: Bootstrap-Aligned Steady-State Current Sustainment Without a Central Solenoid

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.11.
DOI **10.5281/zenodo.24546774** (supersedes 10.5281/zenodo.22645758).
Authors: P. I. Ford, G. L. Kulcinski. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
The steady-state current-sustainment balance of **Hyperion**, the compact negative-triangularity
spherical-tokamak breeder. A breeder whose product is tritium, helium-3 and a steady 14 MeV neutron output has to
run continuously, so it has no inductive transformer to renew its plasma current: the full current must be held by
the self-generated neoclassical bootstrap current plus external non-inductive drive, and the power that drive
consumes is a real, named charge against the platform. This record writes that balance down from first principles,
evaluates the bootstrap term two ways, sizes the drive mix, and bounds the sensitivity of the answer.

This is a **presentation and packaging** release of the public baseline, with minor corrections to wording and stated values. Every public number is held exactly to
the frozen v1 deposit; nothing is re-derived, and no value is changed.

## The headline anchors (public canon)
- **Frozen operating point, gate BR-L1-A7.** I_p 9.66 MA, Q 3.076, P_fus 85.04 MW, B_0 8.0 T, centrepost 16.84 T,
  R_0 1.20 m, aspect ratio 2.5 (epsilon 0.40 at the boundary), delta -0.30, kappa 2.0, q_95 3.0, line density
  4.0e20 m^-3 (Greenwald fraction 0.3), T_i0 15 keV.
- **Current balance, gates BR-L2-A6 / BR-CX-07.** Of the 9.66 MA total, the pressure-driven bootstrap current
  self-supplies **1.50 MA** (bootstrap fraction **f_bs 0.155**) and external non-inductive drive supplies the
  remaining **8.16 MA**. The device is **current-drive-dominated**: 84.5 percent of the current is externally
  sustained, booked at **118.5 MW** of NBCD for an aggregate efficiency **0.33e20 A W^-1 m^-2**.
- **First-principles bootstrap, gate BR-L2-A16.** A NEO drift-kinetic calculation with the full linearised
  Fokker-Planck collision operator gives NEO/Sauter parallel-current ratios of **0.811 / 0.843 / 0.873** at r/a
  0.5 / 0.6 / 0.7. At the operating collisionality (nu*_e about 0.012, banana regime) NEO sits about 16 percent
  below the Sauter fit, which is the expected low-collisionality reduction rather than a discrepancy.
- **Why the ST fraction is modest.** The bootstrap fraction scales as f_bs ~ c_bs sqrt(epsilon) beta_p. A
  spherical tokamak carries a large current at low poloidal beta (beta_p about 0.25, Peng-Strickler regime), so
  despite a large sqrt(epsilon) the device is current-drive-dominated rather than bootstrap-dominated.
- **Bounded drive bill.** Across the entire plausible bootstrap-fraction range (0.075 to 0.282) the required drive
  power moves only between about 101 and 130 MW, within about -15 to +10 percent of the booked 118.5 MW. The bootstrap
  magnitude is a second-order lever on the drive bill, never a first-order threat to sustainment.
- **Solenoid-free ramp, gate BR-CX-07.** The plasma self-generates about 19.6 Wb of poloidal flux (L_p about 2.03
  uH) with no central solenoid, and the current-drive-limited ramp reaches flat-top in about 43.4 s (three
  resistive redistribution times, tau_R about 14.5 s) with zero flat-top loop voltage.

## The honest finding
One gate is genuinely open. The bootstrap **amplitude** f_bs 0.155 is the Sauter/toolkit value; the
first-principles NEO runs confirm the NEO/Sauter **ratio** but were performed at three local surfaces with
simplifying approximations. A full-profile drift-kinetic calculation with a real equilibrium and proper
flux-surface integration (gate BR-L2-A16-FP) is the registered follow-on. Because the device is
current-drive-dominated, the entire plausible amplitude range maps to only a 10 percent change in the drive power,
so this open item does not endanger the platform; it is named openly rather than buried.

## Contents of this package
```
KFE-018_README.md             this file
KFE-018_CITATION.cff          machine-readable citation
KFE-018_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-018_RELATED.md            human-readable interlink index
KFE-018_PROVENANCE.md         codes, canon anchor, firewall, v1->v2 changelog
KFE-018_REPRODUCE.md          environment + step-by-step re-run
KFE-018_DATA_DICTIONARY.md    field definitions for every data file
KFE-018_NOTICE.md             copyright + rights + no-competing-interests
KFE-018_LICENSE               Apache-2.0 (code / scripts)
KFE-018_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-018_CONTACT.md            public contact -> /contact
KFE-018_MANIFEST.txt          file list (generated)
KFE-018_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-018_public_anchors.json
data/     KFE-018_canonical_anchors.csv · KFE-018_current_balance.csv · KFE-018_bootstrap_profile.csv · KFE-018_power_sensitivity.csv · KFE-018_gates.csv/.json
figures/  KFE-018_fig1_current_balance.{png,svg} · KFE-018_fig2_bootstrap_profile.{png,svg} · KFE-018_fig3_power_vs_fbs.{png,svg} · KFE-018_figures_index.csv
scripts/  KFE-018_make_figures.py · KFE-018_verify_canon.py · KFE-018_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-018_make_figures.py        # regenerate all three figures from data/
python3 KFE-018_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property content, and no
legal or review meta. All numerical values are frozen public-canon design-point anchors, each carrying its gate
serial; the serials resolve in the Physics De-Risking Register (KFE-001). The breeder makes no net-electricity
claim; the non-inductive drive power is a physics quantity (recirculating power), and economics is reported
separately and is not part of this deposit. The computationally dominant drift-kinetic and transport calculations
ran on a GPU high-performance-computing campaign; the analytic surrogate and the current-balance reduction were
carried on an in-house verification node, with no hardware model or vendor named.

Contact: **https://www.kronosfusionenergy.com/contact**
