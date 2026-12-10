# KFE-049: Plasma-Material Interaction in a Compact Spherical-Tokamak Breeder

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.42.
DOI **10.5281/zenodo.24546858** (supersedes 10.5281/zenodo.22645885).
Author: P. I. Ford. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
The physical-sputtering source term for the plasma-facing surfaces of **Hyperion**, the compact
negative-triangularity spherical-tokamak breeder. The lifetime of a plasma-facing surface is set one incident ion at
a time: the ion flux erodes the wall by physical sputtering, part of the eroded material returns by redeposition, and
the difference, net erosion, fixes how long an armour tile lasts and how much high-Z material migrates into the
plasma. This record poses the erosion source term as a formal binary-collision transport problem, states the
governing scattering, threshold and altered-layer physics as explicit equations, solves a 36-case ion-on-surface
matrix with the Monte-Carlo binary-collision code RustBCA, and converts the yields into a recession budget closed
through the sheath.

This is a **presentation and packaging** release of the public baseline, with minor corrections to wording and stated values. Every public number is held exactly to the
frozen v1 deposit; nothing is re-derived, and no value is changed.

## The headline anchors (public canon)
- **The design point, gate BR-L1-A12.** I_p 9.66 MA, B_0 8.0 T, centrepost 16.84 T, R_0 1.20 m, aspect ratio 2.5,
  delta -0.30, kappa 2.0, Q 3.076, P_fus 85.04 MW, neutron wall load 1.885 MW/m2, first-wall neutron flux
  5.63e18 per m2 per s.
- **The sputter-yield matrix, gate BR-L2-A27.** A 36-case RustBCA matrix: three incident species (D, T, He) by three
  energies (100, 300, 1000 eV) by two incidence angles (0 and 60 degrees) by two targets (tungsten, divertor alloy).
- **Tungsten erodes slowly and below threshold.** The deuterium-on-tungsten peak yield is **1.35e-2 atoms per ion**,
  reproducing the accepted literature value of order 1e-2, and is **identically zero at 100 eV** because that energy
  lies below the analytic threshold **E_th 213 eV** predicted independently by the same collision theory, a
  parameter-free internal validation.
- **Helium leads, by mass and threshold.** The all-species tungsten peak is **8.92e-2 atoms per ion** at the helium
  1000 eV, 60 degree corner; helium is the heaviest incident ion and has the lowest threshold (114 eV).
- **The alloy's erosion is light-element-carried.** The divertor alloy Ta32Re26W18Ti14V10 peaks at
  **1.44e-1 atoms per ion**, carried by the light titanium (threshold 43 eV) and vanadium (53 eV) constituents, while
  the heavy W, Ta and Re stay below threshold up to 300 eV. In steady state this drives a self-limiting,
  heavy-enriched altered surface layer.
- **The erosion budget, gate BR-L2-A27.** Tungsten number density 6.31e28 per m3; monolayer areal density
  1.58e19 per m2. At the matrix-peak deuterium yield a per-pulse fluence up to **1.2e21 per m2** erodes less than one
  monolayer even before any redeposition credit, and a conservative reactor-typical prompt-redeposition fraction
  R > 0.9 divides the net rate by a further order of magnitude.
- **The closure.** The sheath sets the impact energy, E_imp = 2 T_i + 3 Z T_e; the divertor runs detached with a cold
  target (T_e a few eV), so the hydrogenic impact energies are tens of eV, below the tungsten thresholds. At the
  design point physical sputtering of the tungsten wall is an off-nominal-only process, and net erosion is
  sub-monolayer per pulse.

## The honest finding
The single honest gate is that these are **physical-sputtering yields in the binary-collision approximation**, without
chemical sputtering (negligible for these refractory metals under hydrogenic bombardment but not identically zero) or
redeposition-resolved surface evolution. Both act to reduce net erosion below the source-term values reported here,
and both are the one named next step, set up as the real-time erosion/redeposition tracker (feature KFE-CF-BR-033)
that this reference set validates. Nothing is fabricated in its place.

## Contents of this package
```
KFE-049_README.md             this file
KFE-049_CITATION.cff          machine-readable citation
KFE-049_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-049_RELATED.md            human-readable interlink index
KFE-049_PROVENANCE.md         codes, canon anchor, firewall, v1->v2 changelog
KFE-049_REPRODUCE.md          environment + step-by-step re-run
KFE-049_DATA_DICTIONARY.md    field definitions for every data file
KFE-049_NOTICE.md             copyright + rights + no-competing-interests
KFE-049_LICENSE               Apache-2.0 (code / scripts)
KFE-049_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-049_CONTACT.md            public contact -> /contact
KFE-049_MANIFEST.txt          file list (generated)
KFE-049_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-049_public_anchors.json
data/     KFE-049_yields.csv - KFE-049_thresholds.csv - KFE-049_speciation.csv - KFE-049_closure.csv - KFE-049_canonical_anchors.csv - KFE-049_gates.csv/.json
figures/  KFE-049_fig1_yield_map.{png,svg} - KFE-049_fig2_speciation.{png,svg} - KFE-049_fig3_closure.{png,svg} - KFE-049_figures_index.csv
scripts/  KFE-049_make_figures.py - KFE-049_verify_canon.py - KFE-049_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-049_make_figures.py        # regenerate all three figures from data/
python3 KFE-049_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property content, and no
legal or review meta. All numerical values are frozen public-canon design-point anchors, each carrying its gate
serial; the serials resolve in the Physics De-Risking Register (KFE-001). The breeder makes no net-electricity claim,
and economics is reported separately and is not part of this deposit. The binary-collision matrix ran on a GPU
high-performance-computing campaign inside a single version-controlled evidence pipeline, with the analytic threshold
arbiters cross-checked on an in-house verification node; no hardware model or vendor is named.

Contact: **https://www.kronosfusionenergy.com/contact**
