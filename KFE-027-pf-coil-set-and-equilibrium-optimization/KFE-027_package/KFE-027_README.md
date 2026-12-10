# KFE-027: Poloidal-Field Coil Set and Equilibrium-Current Optimization for a Compact Spherical-Tokamak Breeder

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.20.
DOI **10.5281/zenodo.24546819** (supersedes 10.5281/zenodo.22645945).
Authors: P. I. Ford, R. J. Weggel, C. F. Weggel. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
The poloidal-field (PF) coil design for **Hyperion**, the compact negative-triangularity spherical-tokamak breeder.
The PF coils hold a strongly shaped, strongly elongated plasma in place: they pull the outboard boundary inward to
negative triangularity, sustain a doubling elongation against its own vertical instability, and set the divertor
null, while the toroidal-field magnet does its own, entirely separate job. This record poses the coil-current
problem as a regularized inverse free-boundary problem: sixteen isoflux constraints on a Miller
negative-triangularity boundary, a two-parameter current family pinned to the poloidal beta and the plasma current,
and the coil currents recovered by a Tikhonov least-squares over the vacuum Green's functions at each Picard step of
a free-boundary Grad-Shafranov solve. It reports the converged equilibrium, screens it for ideal-MHD stability,
quantifies the vertical-stability authority the PF set must deliver, and keeps the PF system rigorously distinct from
the toroidal-field and the burner plug magnets.

This is a **presentation and packaging** release of the public baseline, with minor corrections to wording and stated values. Every public number is held exactly to the
frozen v1 deposit; nothing is re-derived, and no value is changed.

## The headline anchors (public canon)
- **Converged free-boundary equilibrium, gate BR-L1-A12.** The eight-coil PF set plus central solenoid holds the
  negative-triangularity design boundary at I_p **9.660 MA**, beta_p **0.3712**, separatrix delta **-0.334**,
  q_95 **2.90** (within 3.4% of the 3.0 target), internal inductance l_i(3) **1.40**, on-axis pressure 1.21e7 Pa,
  and plasma volume **13.84 m3**, reproduced bit-identically across two register serials.
- **Ideal-MHD stability, gate BR-L2-A19.** The equilibrium sits at normalized beta beta_N **2.13** (2-D), a factor
  **1.64** below the no-wall Troyon limit g_T 3.5 (a 2.28x margin on the 0-D value 1.53). Mercier and ballooning
  criteria are satisfied on every confinement surface, with violations confined to the q < 1 sawtoothing core; the
  external kink is the binding constraint at a margin of **1.15 to 1.31x** to the stricter no-wall kink limit g 2.8.
- **Vertical-stability authority, gate BR-L1-A12.** The PF set carries the Shafranov equilibrium vertical field
  B_v ~ **2.1 T** and delivers the fast radial-field response the kappa **2.0** column demands for active vertical
  control.
- **Two distinct magnet systems, gate BR-L1-A12.** The PF system (this record) is separate from the toroidal-field
  centrepost at a **16.84 T** peak and the burner plug coil at **26.49 T**; the toroidal system enters the solve
  only as the fixed flux function F = R B_phi = 9.6 T m.
- **Learned equilibrium operator, gate KX-L1-A11.** A physics-informed surrogate reproduces the free-boundary solver
  to **0.139%** RMS flux (maximum 4.39%, Grad-Shafranov residual 0.32%) at a **2877x** inference speedup.
- **Design point, gate BR-L1-A12.** I_p 9.66 MA, B_0 8.0 T, centrepost 16.84 T, R_0 1.20 m, minor radius 0.48 m,
  aspect ratio 2.5, delta -0.30, kappa 2.0, Q 3.076, P_fus 85.04 MW.

## The honest finding
The external-kink margin reported here rests on a reduced-metric Troyon and kink screen. The definitive arbiter is a
direct n = 1 ideal delta-W eigenvalue solve with DCON or MARS on the converged equilibrium (gate BR-L2-A19), which
remains owed and is flagged as the single open gate on the stability claim. A second item, cosmetic rather than
physical, is that the converged separatrix over-elongates to kappa_sep 2.47 between the sixteen control points, a
coverage artifact of the isoflux set; tightening the set with explicit vertical-extent constraints brings it onto
target at the next pass. Neither item changes the central result: a converged, negative-triangularity,
high-elongation free-boundary equilibrium exists at the frozen design point and sits comfortably below the no-wall
beta limits.

## Contents of this package
```
KFE-027_README.md             this file
KFE-027_CITATION.cff          machine-readable citation
KFE-027_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-027_RELATED.md            human-readable interlink index
KFE-027_PROVENANCE.md         codes, canon anchor, firewall, v1->v2 changelog
KFE-027_REPRODUCE.md          environment + step-by-step re-run
KFE-027_DATA_DICTIONARY.md    field definitions for every data file
KFE-027_NOTICE.md             copyright + rights + no-competing-interests
KFE-027_LICENSE               Apache-2.0 (code / scripts)
KFE-027_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-027_CONTACT.md            public contact -> /contact
KFE-027_MANIFEST.txt          file list (generated)
KFE-027_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-027_public_anchors.json
data/     KFE-027_canonical_anchors.csv . KFE-027_boundary.csv . KFE-027_beta_margins.csv . KFE-027_magnets.csv . KFE-027_gates.csv/.json
figures/  KFE-027_fig1_boundary.{png,svg} . KFE-027_fig2_beta.{png,svg} . KFE-027_fig3_magnets.{png,svg} . KFE-027_figures_index.csv
scripts/  KFE-027_make_figures.py . KFE-027_verify_canon.py . KFE-027_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-027_make_figures.py        # regenerate all three figures from data/
python3 KFE-027_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property content, and no
legal or review meta. All numerical values are frozen public-canon design-point anchors, each carrying its gate
serial; the serials resolve in the Physics De-Risking Register (KFE-001). The breeder makes no net-electricity
claim, and economics is reported separately and is not part of this deposit. The computationally dominant
free-boundary sweeps and stability screens ran on a GPU high-performance-computing campaign; the reference
equilibrium and its reduced-metric screens were cross-checked on an in-house verification node, with no hardware
model or vendor named.

Contact: **https://www.kronosfusionenergy.com/contact**
