# KFE-057: Tritium Permeation-Barrier Coatings for a Compact Spherical-Tokamak Breeder

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.50.
DOI **10.5281/zenodo.24546868** (supersedes 10.5281/zenodo.22645870).
Author: P. I. Ford. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
A first-wall tritium architecture for **Hyperion**, the compact negative-triangularity spherical-tokamak breeder. Two
decisions set the tritium balance, and both live at the first wall: which liquid metal faces the plasma, and what
barrier protects the structure behind it. This record settles both jointly and quantitatively. It writes the coupled
fuel-cycle and first-wall transport problem as a McNabb-Foster diffusion-trapping system with Sieverts
chemical-potential continuity across the tungsten/steel interface, and solves the first-wall permeation by finite
element (FESTIM on the FEniCS platform) on the real **0.5 mm tungsten plus 2 mm Eurofer97** stack. It ranks the
candidate plasma-facing liquids on the one figure of merit the fuel cycle cares about, the equilibrium tritium driving
pressure, and it ranks the oxide permeation barriers and closes the recovery loop with a getter train.

This is a **presentation and packaging** release of the public baseline, with minor corrections to wording and stated values. Every public number is held exactly to the
frozen v1 deposit; nothing is re-derived, and no value is changed.

## The headline anchors (public canon)
- **The plasma-facing liquid, gate BR-SX-03.** Lithium presents an equilibrium tritium driving pressure about
  **6.7** orders of magnitude below tin's and **4.6** orders below lead-lithium's, because lithium chemically binds
  hydrogen isotopes while tin does not; the lithium-loop breakthrough buffer is of order **7000** h. Lead-lithium sits
  about **2.1** orders above tin and keeps its role as a coolant/breeder medium. Lithium is the plasma-facing liquid.
- **First-wall permeation, gate BR-L2-A25.** On the 0.5 mm W + 2 mm Eurofer97 stack the steady permeation flux is
  **5.16e14** T per square metre per second (about **0.082** g T per square metre per full-power year), only **0.00052 to
  0.00060** percent of the implanted flux, with about **99.9995** percent re-emitted. The stack is tungsten-diffusion-limited
  (solubility partition about 2.4e-5 at 700 K), so the loss is temperature-independent and load-linear: the isothermal
  cases at 600, 700 and 800 K all return **6.00e14**, and the finite-element flux matches the analytic two-layer limit
  to **seven significant figures**. For an about 100 square-metre wall the holdup is about **8 to 10** g T per
  full-power year, a bounded term against a kilogram-scale surplus.
- **Retained inventory and breakthrough, gate BR-L2-A25.** The retained inventory is about **8.8** ug per square metre
  on the operating gradient (hot-wall-favoured), rising to about 0.42 mg per square metre at the cold 600 K bound; the
  tungsten time-lag breakthrough is **192** s at 600 K and **29** s at 800 K.
- **Barrier and getter, gates BR-SX-03, BR-SX-17.** A permeation-reduction-factor screen ranks Al2O3 (about 10^3)
  above Er2O3 (about 3x10^2), above TiC and TiN; the standalone fuel-cycle requirement is PRF of order **2000**. An
  yttrium hot-trap (hydride free energy -83 to -97 kJ/mol) with a **92** percent cold-trap closes the recovery loop.
- **The exhaust co-benefit, gates HX-16, BR-CX-25.** The same flowing lithium handles **2.8, 4.9 and 6.7** MW per
  square metre at film velocities of 2, 5 and 10 m/s; a lithium vapour shield self-limits its surface near **869** C at
  8 MW per square metre.
- **Design point, gate BR-L1-A12.** I_p 9.66 MA, B_0 8.0 T, centrepost 16.84 T, R_0 1.20 m, aspect ratio 2.5, delta
  -0.30, kappa 2.0, Q 3.076, P_fus 85.04 MW; tritium half-life 12.32 yr.

## The honest findings
Two gates are carried openly. First, the oxide barrier ranking is drawn from established permeation-reduction data and
oxide chemistry rather than computed from theory here: the first-principles DFT hydrogen-solution energies for the
Al2O3 and Er2O3 barriers that would set their PRF from theory were not completed (the local MPI build was blocked) and
are queued on the GPU campaign. The permeation loss term is robust to this because, being diffusion-limited, it is
unaffected by trap detail. Second, neutron-damage traps are omitted, so the retained inventory is a **clean-material
lower bound** that damage traps can raise by an estimated factor of 10 to 100, while the steady loss flux is unchanged
and merely delayed.

## Contents of this package
```
KFE-057_README.md             this file
KFE-057_CITATION.cff          machine-readable citation
KFE-057_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-057_RELATED.md            human-readable interlink index
KFE-057_PROVENANCE.md         codes, canon anchor, firewall, v1->v2 changelog
KFE-057_REPRODUCE.md          environment + step-by-step re-run
KFE-057_DATA_DICTIONARY.md    field definitions for every data file
KFE-057_NOTICE.md             copyright + rights + no-competing-interests
KFE-057_LICENSE               Apache-2.0 (code / scripts)
KFE-057_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-057_CONTACT.md            public contact -> /contact
KFE-057_MANIFEST.txt          file list (generated)
KFE-057_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-057_public_anchors.json
data/     KFE-057_liquids.csv - KFE-057_permeation.csv - KFE-057_barriers.csv - KFE-057_divertor.csv - KFE-057_canonical_anchors.csv - KFE-057_gates.csv/.json
figures/  KFE-057_fig1_liquids.{png,svg} - KFE-057_fig2_permeation.{png,svg} - KFE-057_fig3_barriers.{png,svg} - KFE-057_fig4_divertor.{png,svg} - KFE-057_figures_index.csv
scripts/  KFE-057_make_figures.py - KFE-057_verify_canon.py - KFE-057_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-057_make_figures.py        # regenerate all four figures from data/
python3 KFE-057_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property content, and no legal
or review meta. All numerical values are frozen public-canon anchors, each carrying its gate serial; the serials
resolve in the Physics De-Risking Register (KFE-001). The breeder makes no net-electricity claim, and economics is
reported separately and is not part of this deposit. The first-wall transport and chemistry workload ran on a GPU
high-performance-computing campaign, with the reduced-order and analytic layers cross-checked on an in-house
verification node; no hardware model or vendor is named, and no compute-cost information is part of this record.

Contact: **https://www.kronosfusionenergy.com/contact**
