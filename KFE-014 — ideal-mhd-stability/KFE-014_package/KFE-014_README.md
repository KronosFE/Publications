# KFE-014: Free-Boundary Equilibrium and Ideal-MHD Stability of a Compact Spherical-Tokamak Breeder

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.7.
DOI **10.5281/zenodo.24546764** (supersedes 10.5281/zenodo.22645740).
Authors: P. I. Ford, G. L. Kulcinski. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
The equilibrium-and-stability foundation of **Hyperion**, the compact negative-triangularity spherical-tokamak
breeder. A design point is physical only if it corresponds to a self-consistent free-boundary equilibrium that
is stable to the fast ideal-magnetohydrodynamic (MHD) modes, which grow on the microsecond Alfven time and which
no control system can catch. This record builds that equilibrium from the design currents and shape, certifies it
mesh-independent, and tests it against each classical ideal limit (Mercier, ballooning, Troyon and the external
kink), then resolves the one feature the design flags: the elongation that couples to the axisymmetric vertical
mode.

This is a **presentation and packaging** release of the public baseline, with minor corrections to wording and stated values. Every public number is held exactly to
the frozen v1 deposit; nothing is re-derived, and no value is changed.

## The headline anchors (public canon)
- **Free-boundary equilibrium, gate BR-L1-A12.** FreeGS reproduces the frozen design point (I_p 9.66 MA, B_0 8.0
  T, centrepost 16.84 T, R_0 1.20 m, aspect ratio 2.5, delta -0.30) with poloidal beta 0.371, edge safety factor
  q_95 2.90, internal inductance 1.40, and normalized beta beta_N 2.13.
- **Mesh independence, gate HX-06.** A Richardson grid-convergence audit across 129/257/513 meshes returns an
  observed order p = 0.89 and a fine-grid convergence index of 0.10%, with total mesh sensitivity below 0.4%.
- **Global pressure margin (Troyon), gate BR-L1-A12.** beta_N 2.13 against the no-wall Troyon limit of ~3.5 is a
  factor **1.64** of margin; a 40,000-sample Monte-Carlo mean of 1.53 sits further below still.
- **External-kink margin (binding), gate BR-L2-A19.** Against the more restrictive no-wall kink limit of ~2.8,
  evaluated over the operating band 2.13-2.44, the binding margin is **1.15-1.31x**, with q_95 2.90 above the
  resonant q = 2 surface.
- **Local stability, gate BR-L2-A19.** Mercier D_I = 1/4 - D_M > 0 and s-alpha ballooning stability on every
  confinement surface with q > 1; the q < 1 core carries only the benign sawtooth.
- **Vertical mode, gates BV-03 / BR-CX-06.** Open-loop growth gamma_tau_w 8.05 at kappa 2.0 (critical kappa_c ~
  2.8); a PD controller arrests a seed displacement within **3.5 ms** against the 1.5 ms open-loop growth; a
  feedback ceiling of gamma_tau_w 15 admits kappa_max ~ 2.37 (19% headroom).
- **Real-time equilibrium, gate KX-L1-A11.** A physics-informed neural surrogate reproduces the FreeGS ground
  truth at RMS flux error 0.139% and a 2877x speed-up for the kilohertz control loop.

## The honest finding
The external-kink margin is reported against the no-wall limit as a ratio of normalized-beta values, not as the
growth rate of a full resistive-wall eigenmode. The full low-mode-number resistive-wall n=1 energy-principle
eigenvalue solve (DCON/MARS, gate BR-L2-A19-RW) with a realistic conducting structure is a deferred strengthening
item, named openly, and is the natural next step. Separately, the free-boundary elongation (2.47) exceeds the
nominal 2.0 and is reconciled by the shaping-coil (poloidal-field) optimization rather than by this stability
audit.

## Contents of this package
```
KFE-014_README.md             this file
KFE-014_CITATION.cff          machine-readable citation
KFE-014_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-014_RELATED.md            human-readable interlink index
KFE-014_PROVENANCE.md         codes, canon anchor, firewall, v1->v2 changelog
KFE-014_REPRODUCE.md          environment + step-by-step re-run
KFE-014_DATA_DICTIONARY.md    field definitions for every data file
KFE-014_NOTICE.md             copyright + rights + no-competing-interests
KFE-014_LICENSE               Apache-2.0 (code / scripts)
KFE-014_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-014_CONTACT.md            public contact -> /contact
KFE-014_MANIFEST.txt          file list (generated)
KFE-014_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-014_public_anchors.json
data/     KFE-014_canonical_anchors.csv · KFE-014_margins.csv · KFE-014_vertical.csv · KFE-014_grid_convergence.csv · KFE-014_gates.csv/.json
figures/  KFE-014_fig1_margins.{png,svg} · KFE-014_fig2_vertical.{png,svg} · KFE-014_fig3_grid_convergence.{png,svg} · KFE-014_figures_index.csv
scripts/  KFE-014_make_figures.py · KFE-014_verify_canon.py · KFE-014_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-014_make_figures.py        # regenerate all three figures from data/
python3 KFE-014_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property content, and no
legal or review meta. All numerical values are frozen public-canon design-point anchors, each carrying its gate
serial; the serials resolve in the Physics De-Risking Register (KFE-001). The breeder makes no net-electricity
claim, and economics is reported separately and is not part of this deposit. The computationally dominant training
and stability scans ran on a GPU high-performance-computing campaign; the reference equilibrium and extended-MHD
solves were cross-checked on an in-house verification node, with no hardware model or vendor named.

Contact: **https://www.kronosfusionenergy.com/contact**
