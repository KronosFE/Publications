# KFE-019: From Breakdown to Flat-Top, Solenoid-Free Startup and Disruption-Free Ramp Access for a Compact Spherical-Tokamak Breeder

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.12.
DOI **10.5281/zenodo.24546783** (supersedes 10.5281/zenodo.22645760).
Authors: P. I. Ford, G. L. Kulcinski. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
The startup-and-ramp foundation of **Hyperion**, the compact negative-triangularity spherical-tokamak breeder.
A spherical tokamak has almost no inboard room for a central solenoid, so it cannot induce and ramp its plasma
current the way a conventional tokamak does. Startup is therefore a first-order physics and engineering
constraint, not a solved preliminary. This record states the governing equations of a solenoid-free start, closes
the volt-second and current budget against the frozen anchors, and shows a disruption-free ramp corridor that
stays below the density limit and above the external-kink boundary, with a runaway-electron avalanche budget met
by a precursor stack.

This is a **presentation and packaging** release of the public baseline, with minor corrections to wording and stated values. Every public number is held exactly to
the frozen v1 deposit; nothing is re-derived, and no value is changed.

## The headline anchors (public canon)
- **Design point, gate BR-L1-A7.** The non-inductive flat-top is I_p 9.66 MA at fusion gain Q 3.076,
  P_fus 85.04 MW, normalized beta 1.53, on-axis field 8.0 T (centrepost peak 16.84 T), R_0 1.20 m, aspect ratio
  2.5, minor radius 0.48 m, elongation 2.0, negative triangularity -0.30, confinement time 0.358 s at H_98 1.0.
- **Volt-second budget, gate BR-CX-07.** The inductive flux partitions into an external 14.5 Wb, an internal
  5.8 Wb, an inductive total **20.3 Wb** that matches the register anchor (~20 Wb), and a resistive (Ejima)
  5.8 Wb. The inductive total agrees with the empirical Ejima rule (2.0 Wb/MA, giving 19.3 Wb) to within 5%.
- **Non-inductive current balance, gates BOM-07 / BR-L2-A6.** A driven current of **8.16 MA** (118.5 MW of 1 MeV
  negative-ion beams at figure of merit gamma_CD 0.331) plus a bootstrap current of **1.50 MA** (fraction 0.155)
  close the 9.66 MA balance exactly: 8.16 + 1.50 = 9.66 MA. The machine is current-drive-dominated (85% driven).
- **Ramp trajectory, gate BR-CX-07.** A reduced current-diffusion integrator reaches **95%** of flat-top in
  **42 s** at a disruption-benign **0.22 MA/s** with the inductive loop voltage below **1.4 V**; the corridor
  holds the Greenwald fraction at 0.30 (a factor 3.3 below the limit) and keeps q_95 above the q=2 surface,
  relaxing to the monotonic flat-top profile (q_0 ~ 1.1, q_95 3.0).
- **Pre-ionization access, gate BOM-08.** The fundamental electron-cyclotron frequency at 8.0 T is 224 GHz; the
  underdense core (omega_pe/omega_ce 0.80) absorbs the O-mode and the overdense edge is reached by the electron
  Bernstein wave via O-X-B conversion.
- **Runaway envelope, gates BR-SX-10 / BR-CX-31.** The runaway-electron avalanche plateau band is 4.8-8.2 MA; an
  always-armed shattered-pellet-injection system requires a 30 ms warning lead, which the physics-informed
  (31 ms) and fused-magnet (47.2 ms) precursors clear, while the fast 8.5 ms graph-neural warning is corroborating
  rather than a sole trigger.

## The honest findings
Two gates bound the claims and are carried openly, not averaged away.
1. **The ramp is a quantified strategy, not a demonstrated controlled sequence.** The flux budget, current-drive
   closure, density and q corridors, and precursor margins are each computed and each traces to a frozen anchor,
   but the ramp has not been closed in a self-consistent, disturbance-rejecting, closed-loop simulation; that is
   the deliverable of the ramp-controller companion and is booked as a carried engineering risk.
2. **The bootstrap fraction carries a model-to-model spread.** The Sauter formulation gives f_bs 0.155 (gate
   BR-L2-A6), while an independent drift-kinetic integration and a 0-D scaling place it lower, near 0.056-0.075
   at reduced-order geometry (gate BR-L2-A16). The direction is consistent (all agree the machine is
   current-drive-dominated) and favourable to the startup case; a full-profile reconciliation is a named open item.

## Contents of this package
```
KFE-019_README.md             this file
KFE-019_CITATION.cff          machine-readable citation
KFE-019_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-019_RELATED.md            human-readable interlink index
KFE-019_PROVENANCE.md         codes, canon anchor, firewall, v1->v2 changelog
KFE-019_REPRODUCE.md          environment + step-by-step re-run
KFE-019_DATA_DICTIONARY.md    field definitions for every data file
KFE-019_NOTICE.md             copyright + rights + no-competing-interests
KFE-019_LICENSE               Apache-2.0 (code / scripts)
KFE-019_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-019_CONTACT.md            public contact -> /contact
KFE-019_MANIFEST.txt          file list (generated)
KFE-019_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-019_public_anchors.json
data/     KFE-019_canonical_anchors.csv · KFE-019_flux_budget.csv · KFE-019_current_balance.csv · KFE-019_ramp_trajectory.csv · KFE-019_qprofile.csv · KFE-019_runaway_precursor.csv · KFE-019_convergence.csv · KFE-019_gates.csv/.json
figures/  KFE-019_fig1_flux_budget.{png,svg} · KFE-019_fig2_current_build.{png,svg} · KFE-019_fig3_runaway_precursor.{png,svg} · KFE-019_figures_index.csv
scripts/  KFE-019_make_figures.py · KFE-019_verify_canon.py · KFE-019_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-019_make_figures.py        # regenerate all three figures from data/
python3 KFE-019_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property content, and no
legal or review meta. All numerical values are frozen public-canon design-point anchors, each carrying its gate
serial; the serials resolve in the Physics De-Risking Register (KFE-001). The breeder makes no net-electricity
claim, and economics is reported separately and is not part of this deposit. The computationally dominant
workloads (free-boundary equilibrium sequences, orbit-following, runaway-avalanche scans, and precursor-network
training) ran on a GPU high-performance-computing campaign; the reduced integrator and tridiagonal flux solve run
at interactive speed on an in-house verification node, with no hardware model or vendor named.

Contact: **https://www.kronosfusionenergy.com/contact**
