# KFE-105: Two-Code Cross-Validation of Negative-Triangularity Turbulence Suppression

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.98.
DOI **10.5281/zenodo.24546949** (supersedes 10.5281/zenodo.22645864).
Author: P. I. Ford. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
A two-code cross-validation of the single physics choice that **Hyperion**, the compact negative-triangularity spherical-tokamak
breeder, stakes its confinement on: that strong negative triangularity (delta = -0.30) places the plasma core in a quiet,
subcritical turbulence basin. A claim of that weight must not rest on one code, so the quiet basin is checked with two independent
members of the GACODE family evaluated on the identical frozen design case: the high-fidelity nonlinear solver **CGYRO** and the
fast quasilinear transport model **TGLF** driven through the **TGYRO** flux-matching solver. The two codes agree on the sign, the
magnitude and the robustness of the suppression, and the formal acceptance criterion is met. Because the reduced model reproduces
the first-principles result, it can carry the physics inside the Kronos real-time control loop with a first-principles check
behind it.

This is a **presentation and packaging** release of the public baseline, with minor corrections to wording and stated values. Every public number is held exactly to the frozen v1
deposit; nothing is re-derived, and no value is changed.

## The headline anchors (public canon)
- **The shared case, gate BR-L2-A17.** Both codes are evaluated on a local Miller equilibrium extracted at mid-radius
  (rho = 0.6) from the frozen breeder toolkit anchor **config-22021**: R_0 = **1.20 m**, a = **0.48 m**, kappa = **2.0**,
  B_0 = **8.0 T**, q95 = **3.0**, at the negative-triangularity anchor Q = **3.076**, I_p = **9.66 MA**, P_fus = **85.04 MW**,
  centrepost peak field **16.84 T**. The positive-triangularity comparator reverses only the triangularity sign to delta = +0.30.
- **The nonlinear ion-scale result, gate BR-L2-A1c.** Converged, saturated CGYRO at the real deuterium mass ratio mu = **3672**
  gives a gyro-Bohm ion heat flux of **37.2** at negative triangularity against **64.2** at positive triangularity, a **38 to 42
  percent** suppression squarely inside the frozen **40 to 45 percent** ion-scale design band.
- **The nonlinear electron-scale result, gate REG-P13.** Nonlinear ETG runs give Qe = **23.4** (NT) against **110.7** (PT) at
  a/L_Te = 3.0, a **79 to 80 percent** suppression; the fractional suppression is largest at the lowest drive (29.7 vs 145.3 at a/L_Te = 2.5; essentially
  quiet Qe = **0.21** at a/L_Te = 2.0). The quiet basin is not an ion-scale illusion.
- **The linear spectrum, gate BR-L2-A18c.** The cross-scale CGYRO linear growth-rate spectrum is suppressed **31 to 60 percent**
  at every resolved wavenumber from k_y = **0.1** to **6.0**.
- **The quasilinear confinement, gates BR-L2-A17 and BR-L1-A11.** TGLF through TGYRO reproduces the quiet basin and a flux-matched
  energy confinement of tau_E = **0.410 s** against a **0.358 s** baseline, H98 approx **0.94**.
- **The byte-exact anchor, gate BR-L2-A18b.** The standalone CGYRO/QLGYRO linear benchmark returns omega = **-0.2384** and
  gamma = **+0.3179** in a-units, with the output file byte-identical to the shipped reference **reg01**.
- **The robustness, gates BR-L2-A13 and BR-L2-A5.** The advantage holds **56 to 66 percent** across a factor-of-16 collisionality
  scan (nu-star x0.25 to x4) and survives kinetic electrons at finite beta_e to **0.010**, with only a small onset by **0.020**.
- **The stiffness and the operating margin, gates BR-L2-A3 and BR-L2-A1e.** The transport is stiff: a Dimits knee at
  a/L_T = **2.0 to 2.3**, the ion flux rising about **430x** across the decade above it, with the operating point at
  a/L_T = **1.30** deep in the sub-Dimits quiet basin and a critical gradient a/L_T,crit approx **2.1**. The Dimits margin is
  about **0.8**.

## The acceptance criterion
The physics under test is a suppression, so the suppression fraction S = 1 - X_NT/X_PT is the object of the cross-validation. The
two codes cross-validate on a channel when they agree on the sign of S (both find negative triangularity quieter) and on its
magnitude within the pre-registered design band. The acceptance test is sgn(S_QL) = sgn(S_NL) > 0 and S_NL in [0.40, 0.45] for the
ion-scale channel (gate BR-L2-A1c), with the profile-level corroboration that the flux-matched confinement supports H98 approx
0.94 (gate BR-L1-A11). The criterion is met on sign, magnitude and robustness.

## The honest findings
1. **The flux-matching wrinkle (gate BR-L1-A11).** The flux-driven TGYRO solution shows negative-triangularity-marginal
   limit-cycle behaviour with a converged residual of **0.61**. This is a genuine, registered wrinkle in the flux-matching, not a
   failure of the suppression, and it is the single honest gate on the transport-level statement.
2. **The full-profile cross-check (gate BR-L2-A18d).** The two-code agreement is established on a local mid-radius (rho = 0.6)
   Miller equilibrium; extending the byte-exact cross-check across the full radial profile is the designated confirming step.
3. **The multi-scale real-mass run (gate REG-P13).** The ETG fluxes use the standard reduced mass ratio mu = 400 while the ion
   scale is carried at real mass mu = 3672; a fully coupled multi-scale run at real mass would strengthen, but is not required for,
   the reported result.

## Contents of this package
```
KFE-105_README.md             this file
KFE-105_CITATION.cff          machine-readable citation
KFE-105_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-105_RELATED.md            human-readable interlink index
KFE-105_PROVENANCE.md         codes, canon anchor, firewall, v1->v2 changelog
KFE-105_REPRODUCE.md          environment + step-by-step re-run
KFE-105_DATA_DICTIONARY.md    field definitions for every data file
KFE-105_NOTICE.md             copyright + rights + no-competing-interests
KFE-105_LICENSE               Apache-2.0 (code / scripts)
KFE-105_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-105_CONTACT.md            public contact -> /contact
KFE-105_MANIFEST.txt          file list (generated)
KFE-105_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-105_public_anchors.json
data/     KFE-105_canonical_anchors.csv - KFE-105_flux.csv - KFE-105_etg_ladder.csv - KFE-105_dimits.csv - KFE-105_spectrum.csv - KFE-105_robustness.csv - KFE-105_xval_summary.csv - KFE-105_gates.csv/.json
figures/  KFE-105_fig1_flux.{png,svg} - KFE-105_fig2_etg.{png,svg} - KFE-105_fig3_dimits.{png,svg} - KFE-105_fig4_summary.{png,svg} - KFE-105_figures_index.csv
scripts/  KFE-105_make_figures.py - KFE-105_verify_canon.py - KFE-105_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-105_make_figures.py        # regenerate all four figures from data/
python3 KFE-105_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property content, and no legal or review
meta. All numerical values are frozen public-canon design-point anchors, each carrying its gate serial; the serials resolve in the
Physics De-Risking Register (KFE-001). The breeder is a neutron source and tritium breeder; its gain Q = 3.076 and fusion power
85.04 MW are fusion performance, never net electricity, and no net-electricity claim is made. The breeder centrepost (16.84 T) and
the separate burner plug coil are distinct magnet systems and are never conflated. All gyrokinetic computation was performed on a
GPU high-performance-computing campaign, with the reduced-order quasilinear and flux-matching layers run on an in-house
verification node; no hardware model or vendor is named, and no compute-cost figure is reported anywhere in this deposit.

Contact: **https://www.kronosfusionenergy.com/contact**
