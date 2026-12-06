# KFE-029: Vacuum-Vessel and Support Structural Mechanics Under Electromagnetic, Halo-Current, and Seismic Loads

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.22.
DOI **10.5281/zenodo.24546821** (supersedes 10.5281/zenodo.22645838).
Authors: P. I. Ford, R. J. Weggel, C. Weggel. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
The vessel-and-support structural-mechanics case for **Hyperion**, the compact negative-triangularity
spherical-tokamak breeder. The vacuum vessel is the pressure and vacuum boundary and the first structural ring
outside the plasma, and together with its support it carries every load the machine generates, the steady
electromagnetic self-load of the magnets, the thermal excursions of cooldown and of a quench, the impulsive forces
of a disruption, and the seismic base excitation of the site, into the ground, while a 14 MeV neutron flux slowly
consumes the innermost members. This record formalises that load path as a coupled thermo-electro-mechanical
continuum problem, solves it load case by load case against a single 800 MPa allowable, and ranks the load cases so
the governing one is identified rather than assumed. The central finding is that the impulsive disruption load, not
the steady field or the seismic base excitation, sets the design.

This is a **presentation and packaging** release of the public baseline, with minor corrections to wording and stated values. Every public number is held exactly to the
frozen v1 deposit; nothing is re-derived, and no value is changed.

## The headline anchors (public canon)
- **Electromagnetic self-load, gate QS-09.** The 16.84 T centrepost field gives a **113 MPa** magnetic pressure,
  carried by the bucked-and-wedged support as a near-hydrostatic **-190 MPa** compression, so the von Mises stress
  is only **84 MPa** (a 9.5x margin against the 800 MPa allowable). This is the compressive baseline, not the
  binding case.
- **Detection speed is structural margin, gate QS-11.** Fast quench detection caps the hot-spot at 63 K and the
  combined thermal-electromagnetic transient at **245 MPa (3.3x)**; an unmitigated 200 K hot-spot reaches
  **476 MPa (1.7x)**. A faster detection gives a lower hot-spot, a lower thermal stress, and a higher margin.
- **Real-CAD finite element, gate P3-FEA-01.** The highest-fidelity model on the real centrepost CAD keeps the
  structural jacket to **579 MPa (1.38x)** and the conductor peak hoop strain to **0.151% (2.65x)** at the canonical
  magnet dimensions. An engineered per-turn precompression winding cuts the peak REBCO hoop strain by **52.4%**
  (SC-BR-4).
- **Disruption governs, gate QS-14.** The halo/eddy envelope is **~23 MN** vertical (halo ~2.9 MA) over a 7-19 ms
  current quench, standing about **115x** above a design-basis seismic base shear of ~0.2 MN; the full
  vessel-and-support VDE/halo load is 40.5 MN (BV-02). The disruption case, not the seismic case, governs the
  support, inverting the hierarchy of a large light-water reactor.
- **Leak-before-break, gate QS-16.** The 316LN jacket at 4 K (K_IC 170 MPa.m^0.5) has a critical flaw of
  **333 mm** at the 151 MPa operating stress and 12 mm at the 800 MPa allowable, both far above the 2 mm inspection
  threshold; the Paris-law fatigue life is of order 1e8 cycles.
- **Two distinct magnets, gates BR-SX-16 and BU-L1-A2.** The breeder centrepost at 16.84 T (181 MPa, 6x margin;
  neutron-lifetime bound, not stress-bound) and the burner plug coil at **26.49 T** (279 MPa magnetic pressure,
  **0.66x** stress ratio) are analysed separately, with separate allowables and separate margins.
- **Design point, gate BR-L1-A12.** I_p 9.66 MA, B_0 8.0 T, centrepost 16.84 T, R_0 1.20 m, aspect ratio 2.5,
  delta -0.30, kappa 2.0, Q 3.076, P_fus 85.04 MW.

## The honest finding
The disruption forces reported here are the analytic and reduced halo-eddy envelope on the centrepost and vessel
(QS-14), closed at ~23 MN. The confirming calculation is the full three-dimensional vessel-and-support finite-element
analysis under the 40.5 MN vertical-displacement-event/halo load (gate BV-02), which extends the closed centrepost
envelope to the complete vessel with its ports, supports and passive conductors, and which is in progress on the same
finite-element toolchain. The seismic result is likewise a design-basis analysis with representative siting inputs; a
site-specific spectrum and a full modal model would replace the single-mode estimate, though the
two-order-of-magnitude margin over the halo envelope leaves ample headroom for any realistic site.

## Contents of this package
```
KFE-029_README.md             this file
KFE-029_CITATION.cff          machine-readable citation
KFE-029_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-029_RELATED.md            human-readable interlink index
KFE-029_PROVENANCE.md         codes, canon anchor, firewall, v1->v2 changelog
KFE-029_REPRODUCE.md          environment + step-by-step re-run
KFE-029_DATA_DICTIONARY.md    field definitions for every data file
KFE-029_NOTICE.md             copyright + rights + no-competing-interests
KFE-029_LICENSE               Apache-2.0 (code / scripts)
KFE-029_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-029_CONTACT.md            public contact -> /contact
KFE-029_MANIFEST.txt          file list (generated)
KFE-029_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-029_public_anchors.json
data/     KFE-029_canonical_anchors.csv · KFE-029_loadcases.csv · KFE-029_hierarchy.csv · KFE-029_fracture.csv · KFE-029_gates.csv/.json
figures/  KFE-029_fig1_loadladder.{png,svg} · KFE-029_fig2_hierarchy.{png,svg} · KFE-029_fig3_fracture.{png,svg} · KFE-029_figures_index.csv
scripts/  KFE-029_make_figures.py · KFE-029_verify_canon.py · KFE-029_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-029_make_figures.py        # regenerate all three figures from data/
python3 KFE-029_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property content, and no
legal or review meta. All numerical values are frozen public-canon design-point anchors, each carrying its gate
serial; the serials resolve in the Physics De-Risking Register (KFE-001). The breeder makes no net-electricity claim,
and economics is reported separately and is not part of this deposit. The parametric load-case sweeps and the sparse
finite-element solves ran on a GPU high-performance-computing campaign; the analytic thick-wall envelope and the
closed-form cross-checks were evaluated on an in-house verification node, with no hardware model or vendor named.

Contact: **https://www.kronosfusionenergy.com/contact**
