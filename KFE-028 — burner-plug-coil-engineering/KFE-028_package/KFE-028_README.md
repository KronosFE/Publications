# KFE-028: Engineering the 26.49 T Plug Coil of a D-3He Tandem-Mirror Burner

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.21.
DOI **10.5281/zenodo.24546820** (supersedes 10.5281/zenodo.22645915).
Authors: P. I. Ford, R. J. Weggel, C. Weggel. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
An end-to-end structural, conductor-stress and quench-protection qualification of the **26.49 T plug coil**, the pacing
magnet of the Kronos D-3He tandem-mirror burner. A tandem mirror confines its central-cell plasma electrostatically,
and the depth of the confining potential is set by the field in the end plugs; the plug must reach 26.49 T, which makes
the magnet that produces it the pacing subsystem of the whole burner. This record qualifies it as a buildable
no-insulation (NI) REBCO magnet by answering three coupled engineering questions with margin: can the structure carry
the magnetic load, can the conductor survive its own hoop stress and strain, and can a quench be detected and dumped
before the winding overheats.

This is a **presentation and packaging** release of the public baseline, with minor corrections to wording and stated values. Every public number is held exactly to the
frozen v1 deposit; nothing is re-derived, and no value is changed.

## The headline anchors (public canon)
- **Structural shell, gate BU-L1-A2.** The Maxwell magnetic pressure B^2/2mu0 is 115, **279** and 358 MPa at the 17 T
  throat, the 26.49 T plug and a 30 T program point. A thick-wall Lame sizing at a 0.85 m bore returns a required
  overwrap of **0.48 m** to bring the bore hoop stress to the 667 MPa allowable; a reconciling three-dimensional FE
  model returns a peak stress of **440 MPa**, a utilization of **0.66** (a 1.5x margin), with headroom demonstrated to
  30 T.
- **Conductor hoop, gates AG-CX-26 -> P3-FEA-10.** The conservative thin-wall screen places the plug conductor hoop at
  ~814 MPa, a **0.86x** margin against a ~700 MPa reinforced allowable. A full three-dimensional FE analysis on the real
  coil CAD closes it to **1.34x**, with the REBCO strain reaching a **2.85-3.54x** margin under a graded radial preload
  and the plug dimensions unchanged.
- **Quench protection, gate HX-10.** The copper-stabilized composite has a 150 K adiabatic hot-spot (MIITs) load
  integral Gamma(150 K) ~ **1.5e17 A^2 s m^-4**. Inside it a **4 s** detect-and-dump at **100 A/mm^2** (tightening to
  **1.9 s** at 200 A/mm^2) keeps the hot spot below **150 K**; both operating load integrals (4.0 and 7.6e16) sit below
  the material limit, so the detection architecture, not the thermal limit, is binding.
- **Two distinct magnets, gate KX-L1-A15.** On its own critical surface the plug holds a temperature margin dT ~ **37.1
  K** at a load fraction ~0.43 and 26.49 T; the separate centrepost holds dT ~ **49.5 K** at ~0.27 and **16.84 T**. The
  burner plug (26.49 T) and the breeder centrepost (16.84 T) are two different magnets in two different machines and are
  never conflated.
- **NI-REBCO conductor basis, gate SC-BU-1.** Ampere-turn density 13.5 MA/m, per-turn operating current 200 A, 6.8e4
  turns per metre, of order 4e2 km of REBCO tape per metre of plug length.

## The honest finding
The reconciling and real-CAD FE analyses qualify the coil at the 26.49 T design point. The one open item (gate BV-09)
is a dedicated three-dimensional structural-shell check at +20% overfield, the standard proof-margin bound, set up as an
sfepy three-dimensional model. The structural headroom already demonstrated to 30 T makes it a confirmation rather than
an open risk, but it is not yet a frozen result and is reported as such.

## Contents of this package
```
KFE-028_README.md             this file
KFE-028_CITATION.cff          machine-readable citation
KFE-028_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-028_RELATED.md            human-readable interlink index
KFE-028_PROVENANCE.md         codes, canon anchor, firewall, v1->v2 changelog
KFE-028_REPRODUCE.md          environment + step-by-step re-run
KFE-028_DATA_DICTIONARY.md    field definitions for every data file
KFE-028_NOTICE.md             copyright + rights + no-competing-interests
KFE-028_LICENSE               Apache-2.0 (code / scripts)
KFE-028_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-028_CONTACT.md            public contact -> /contact
KFE-028_MANIFEST.txt          file list (generated)
KFE-028_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-028_public_anchors.json
data/     KFE-028_canonical_anchors.csv · KFE-028_structural_loads.csv · KFE-028_conductor_margin.csv · KFE-028_quench_miits.csv · KFE-028_loadlines.csv · KFE-028_gates.csv/.json
figures/  KFE-028_fig1_structural.{png,svg} · KFE-028_fig2_conductor_margin.{png,svg} · KFE-028_fig3_quench_miits.{png,svg} · KFE-028_figures_index.csv
scripts/  KFE-028_make_figures.py · KFE-028_verify_canon.py · KFE-028_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-028_make_figures.py        # regenerate all three figures from data/
python3 KFE-028_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property content, and no legal
or review meta. All numerical values are frozen public-canon design-point anchors, each carrying its gate serial; the
serials resolve in the Physics De-Risking Register (KFE-001). No net-electricity claim is made in this record, and no
cost figures are reported anywhere. The computationally dominant three-dimensional finite-element and critical-surface
campaigns ran on a GPU high-performance-computing campaign; the analytic screens and the reduced-order twin were run and
cross-checked on an in-house verification node, with no hardware model or vendor named. The burner plug (26.49 T) and
the breeder centrepost (16.84 T) are two distinct devices and are never conflated.

Contact: **https://www.kronosfusionenergy.com/contact**
