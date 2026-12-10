# KFE-012: Neoclassical Transport, Poloidal Flows, and Impurity Screening in a Compact Spherical-Tokamak Breeder

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.5.
DOI **10.5281/zenodo.24546760** (supersedes 10.5281/zenodo.22645832).
Authors: P. I. Ford, G. L. Kulcinski. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
The collisional baseline that sits beneath the turbulent transport of **Hyperion**, the compact
negative-triangularity spherical-tokamak breeder. Even when turbulence is quenched, neoclassical transport sets
two design margins: the self-driven **bootstrap current**, which decides how much external current drive a
solenoid-free steady state needs, and whether the core **screens or accumulates high-Z impurities**. This record
computes both from first principles with a drift-kinetic NEO solve, rather than from an analytic shortcut.

This is a **presentation and packaging** release of the public baseline, with minor corrections to wording and stated values. Every public number is held exactly to
the frozen v1 deposit; nothing is re-derived, and no value is changed.

## The headline anchors (public canon)
- **Bootstrap from kinetic theory, gate BR-L2-A16.** A drift-kinetic NEO solve returns a parallel bootstrap
  current **0.811 / 0.843 / 0.873** times the Sauter analytic value at r/a = 0.5 / 0.6 / 0.7, reproducing the
  register's roughly **83%-of-Sauter** anchor from first principles (0.843 sits on the anchor).
- **The offset is collisionality.** The core is in the banana regime (nu*_e ~ 0.012), where Sauter over-predicts;
  the ~17% reduction shrinks monotonically toward unity as collisionality rises outward (ratio 0.811 -> 0.873),
  the signature of real low-collisionality physics.
- **Analytic-model bracket.** NEO (1.042e-2 code units at r/a 0.6) lands inside the factor-2.5 spread between the
  banana-limit Hirshman-Hinton value (4.05e-3) and the Sauter / Koh values (~1.24e-2), pinning the number to ~5%.
- **Trapped fraction, gate BR-L2-A16.** f_t = 0.685 (r/a 0.6) and 0.727 (r/a 0.7) from the Miller field
  distribution, above the circular estimate, as expected at A = 2.5 and kappa = 2.0.
- **Poloidal flow.** The banana-regime main-ion poloidal-flow coefficient k_i ~ 1.17, the collisional flow
  baseline the rotation study builds on.
- **Impurity screening, gate BR-L2-A29.** The core collisionality places the breeder in the banana regime where
  the temperature-screening coefficient H > 0, so a peaked ion-temperature profile drives high-Z impurities
  outward; coupling to ADAS cooling curves (tungsten 5.7e-32 W.m3 at 15 keV, 0.19 MW/ppm) bounds the tolerable
  core tungsten to **<= ~3 ppm** (add-on below ~0.6 MW).

## The honest finding
The bootstrap **ratio** to Sauter is a clean first-principles result. The integrated **magnitude**
f_bs = 0.155 (self-driven ~1.5 MA, external ~8.2 MA, gate BR-L2-A6) is a deferred strengthening item: a crude
three-surface local integral returns f_bs ~ 0.075-0.087, within what the flat-density profile, three-point
integration and approximate normalization explain. The confirming calculation is a full-profile, multi-species
NEO run from a converged free-boundary equilibrium.

## Contents of this package
```
KFE-012_README.md             this file
KFE-012_CITATION.cff          machine-readable citation
KFE-012_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-012_RELATED.md            human-readable interlink index
KFE-012_PROVENANCE.md         codes, canon anchor, firewall, v1->v2 changelog
KFE-012_REPRODUCE.md          environment + step-by-step re-run
KFE-012_DATA_DICTIONARY.md    field definitions for every data file
KFE-012_NOTICE.md             copyright + rights + no-competing-interests
KFE-012_LICENSE               Apache-2.0 (code / scripts)
KFE-012_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-012_CONTACT.md            public contact -> /contact
KFE-012_MANIFEST.txt          file list (generated)
KFE-012_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-012_public_anchors.json
data/     KFE-012_canonical_anchors.csv · KFE-012_neo_bootstrap.csv · KFE-012_model_bracket.csv · KFE-012_impurity_cooling.csv · KFE-012_gates.csv/.json
figures/  KFE-012_fig1_bootstrap_ratio.{png,svg} · KFE-012_fig2_model_bracket.{png,svg} · KFE-012_fig3_impurity_headroom.{png,svg} · KFE-012_figures_index.csv
scripts/  KFE-012_make_figures.py · KFE-012_verify_canon.py · KFE-012_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-012_make_figures.py        # regenerate all three figures from data/
python3 KFE-012_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property content, and no
legal or review meta. All numerical values are frozen public-canon design-point anchors, each carrying its gate
serial; the serials resolve in the Physics De-Risking Register (KFE-001). The breeder makes no net-electricity
claim, and economics is reported separately and is not part of this deposit. The computationally dominant solves
ran on a GPU high-performance-computing campaign; the neoclassical and analytic solves run on commodity CPU, with
no hardware model or vendor named and no compute-cost information reported.

Contact: **https://www.kronosfusionenergy.com/contact**
