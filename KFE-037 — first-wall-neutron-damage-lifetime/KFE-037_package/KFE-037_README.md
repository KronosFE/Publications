# KFE-037: First-Wall and Plasma-Facing-Component Lifetime Under 14 MeV Loading

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.30.
DOI **10.5281/zenodo.24546840** (supersedes 10.5281/zenodo.22645774).
Authors: P. I. Ford, G. L. Kulcinski. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
The materials-lifetime account for the first wall and plasma-facing components (PFCs) of **Hyperion**, the compact
negative-triangularity spherical-tokamak breeder. Activation and waste tell you what a fusion structure becomes; they do
not tell you how long it survives. This record answers the survival question directly, stating the four damage channels
as one coupled problem, computing all four on independent codes driven by the single frozen 85.04 MW, 14 MeV source
term, and identifying the binding one. The central finding is that the wall is a scheduled-replacement component on a
defined damage budget: the reduced-activation structure behind 3 mm of tungsten armor accumulates displacement damage at
9.78 dpa per full-power-year, reaching a replacement-class budget of order 20 dpa in a service interval of about two
full-power-years, while helium swelling, armor erosion and tritium permeation are quantified and subdominant.

This is a **presentation and packaging** release of the public baseline, with minor corrections to wording and stated values. Every public number is held exactly to the
frozen v1 deposit; nothing is re-derived, and no value is changed.

## The headline anchors (public canon)
- **Displacement damage is the life-limiter, gate BR-L2-A24.** The bare-wall NRT rate is **18.85 dpa/fpy**; behind 3 mm
  of tungsten armor the reduced-activation ferritic-martensitic (RAFM) structural rate is **9.78 dpa/fpy**, the design
  life-driving value, reached by folding primary-knock-on-atom recoil spectra to NRT displacements and correcting to
  surviving defects with athermal-recombination (arc-dpa) molecular dynamics (mean recoil 25.7 keV; NRT references 108.8
  Fe-9Cr and 52.7 W; arc-dpa saturation near 0.3). The structure reaches the replacement-class budget of order **20 dpa**
  in a service interval of about **two full-power-years**.
- **The fusion helium signature, gate BR-L2-A26.** Transmutation helium co-produces at **about 12 appm/dpa** on the
  14 MeV first-wall spectrum (226 appm in the tungsten armor at 18.85 dpa; 117 appm in the RAFM structure at 9.78 dpa),
  roughly **40x the fast-fission ratio**, which is why fission-irradiation data cannot be transferred. In the
  dense-equilibrium-bubble limit the swelling is **0.024%** (tungsten) and **0.017%** (RAFM), more than an order of
  magnitude below the 1-5% PFC design band and robust to an order-of-magnitude uncertainty in the nucleation density.
- **Armor sputtering, gate BR-L2-A27.** The peak deuterium-on-tungsten physical sputter yield is
  **1.35 x 10^-2 atoms/ion** at a threshold of about **209 eV** over 18 energy/angle cases; the net recession is
  sub-monolayer per pulse.
- **Tritium permeation, gate BR-L2-A25.** The steady permeation flux is **5.16 x 10^14 m^-2 s^-1** (nominal) to
  **6.00 x 10^14 m^-2 s^-1** (isothermal), about **0.00056%** of the implanted flux; the breakthrough lag falls from about
  **190 s** at 600 K to about **30 s** at 800 K, so permeation reaches steady state within minutes of a burn start. It is
  a fuel-cycle and safety boundary condition, not a wall life-limiter.
- **The binding ordering.** Four independent solvers evaluate the four channels on one frozen source term, and no channel
  borrows another's result; the minimum of the lifetime is realised by the displacement channel by computation, not by
  assumption. The wall is displacement-limited.
- **Design point, gate BR-L1-A10.** P_fus 85.04 MW, Q 3.076, I_p 9.66 MA, B_0 8.0 T, centrepost 16.84 T, R_0 1.20 m,
  aspect ratio 2.5, delta -0.30, kappa 2.0; neutron power 67.79 MW at a first-wall wall load of 1.885 MW/m^2.

## The honest findings
1. **Tungsten recoil-matrix completion (gate BR-L2-A24).** The tungsten armor damage and helium numbers use an
   elastic-only recoil gap-filler because the primary-knock-on reduced library ships no tungsten recoil matrix. The
   load-bearing structural rate 9.78 dpa/fpy is computed on the complete Fe-56 channel set and is unaffected; generating
   the tungsten recoil matrices (a nuclear-data download plus a processing run) is the named confirming calculation and
   does not change which channel binds.
2. **High-fidelity swelling arbiter (gate BR-L2-A26).** The swelling uses a reduced zero-dimensional van der Waals
   rate-theory model because the high-fidelity spatial bubble solver was disabled by a build-time library
   incompatibility; the dense-bubble closure makes swelling robust and a lattice kinetic-Monte-Carlo model corroborates
   the regime, and the high-fidelity run is the designated arbiter for the nucleation density.

## Contents of this package
```
KFE-037_README.md             this file
KFE-037_CITATION.cff          machine-readable citation
KFE-037_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-037_RELATED.md            human-readable interlink index
KFE-037_PROVENANCE.md         codes, canon anchor, firewall, v1->v2 changelog
KFE-037_REPRODUCE.md          environment + step-by-step re-run
KFE-037_DATA_DICTIONARY.md    field definitions for every data file
KFE-037_NOTICE.md             copyright + rights + no-competing-interests
KFE-037_LICENSE               Apache-2.0 (code / scripts)
KFE-037_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-037_CONTACT.md            public contact -> /contact
KFE-037_MANIFEST.txt          file list (generated)
KFE-037_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-037_public_anchors.json
data/     KFE-037_canonical_anchors.csv · KFE-037_dpa.csv · KFE-037_hedpa.csv · KFE-037_channels.csv · KFE-037_gates.csv/.json
figures/  KFE-037_fig1_dpa.{png,svg} · KFE-037_fig2_hedpa.{png,svg} · KFE-037_fig3_ranking.{png,svg} · KFE-037_figures_index.csv
scripts/  KFE-037_make_figures.py · KFE-037_verify_canon.py · KFE-037_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-037_make_figures.py        # regenerate all three figures from data/
python3 KFE-037_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property content, and no legal
or review meta. All numerical values are frozen public-canon design-point anchors, each carrying its gate serial; the
serials resolve in the Physics De-Risking Register (KFE-001). The breeder makes no net-electricity claim, and economics
is reported separately and is not part of this deposit. The Monte-Carlo and molecular-dynamics stages ran on a GPU
high-performance-computing campaign; the finite-element and rate-theory stages and the analytic cross-checks were
evaluated on an in-house verification node, with no hardware model or vendor named.

Contact: **https://www.kronosfusionenergy.com/contact**
