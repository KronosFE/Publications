# KFE-046: A Flowing-Lithium Vapor-Box Divertor with Molten-Salt In-Loop Tritium Extraction

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.39.
DOI **10.5281/zenodo.24546855** (supersedes 10.5281/zenodo.22645750).
Authors: P. I. Ford, G. L. Kulcinski. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
The divertor anchor for **Hyperion**, the compact negative-triangularity spherical-tokamak breeder. A compact
spherical tokamak concentrates its exhaust power onto a divertor of only a few square metres, and in a breeder that
same surface is washed by a 14 MeV-driven tritium flux, so it must not become a tritium reservoir. A flowing
liquid-metal surface removes erosion and thermal fatigue by continuous renewal, and the choice of metal is then set
by tritium, because in a breeder the divertor is part of the fuel cycle. This record formalises a flowing-lithium
vapor-box divertor with molten-salt in-loop tritium extraction, writes the film hydrodynamics, heat balance,
detachment boundary condition and permeation physics as one coupled governing system, resolves the liquid-metal
down-select on the fuel-cycle criterion, and closes the tritium inventory with an explicit in-loop extraction balance.

This is a **presentation and packaging** release of the public baseline, with minor corrections to wording and stated values. Every public number is held exactly to the
frozen v1 deposit; nothing is re-derived, and no value is changed.

## The headline anchors (public canon)
- **The retention ranking, gate BR-L2-A25.** Coupled FESTIM/TMAP permeation-retention modelling at **673 K** ranks
  the steady tritium loss relative to pure lithium: Li **1x**, a Li62Sn38 eutectic **6,812x**, lead-lithium
  **41,889x**, pure tin **4,760,504x**, three to six orders of magnitude. The ordering follows from the permeability
  product D times K_s and lithium's high Sieverts solubility; the tritium-loss objective selects lithium uniquely.
- **The exhaust ladder, gates HX-14, HX-15, BR-SX-09.** Parallel heat flux **~27 GW/m2** into a heat-flux width of
  **~0.21 mm**; a conventional attached target would see **~1370 MW/m2**; Super-X flux expansion alone brings this to
  **~171 MW/m2**; detachment at a required radiated fraction **f_rad ~ 0.94** brings it below the **~10 MW/m2**
  steady PFC limit; and in series the flowing-lithium vapor-box surface caps the residual peak at **~0.16 MW/m2**. The
  handled film flux is **2.8 / 4.9 / 6.7 MW/m2** at u = 2 / 5 / 10 m/s (HX-16).
- **Detachment, gate HX-14b.** A one-dimensional SD1D/Hermes-3 cross-check rolls the target temperature over near
  **0.6 n_GW**; a sub-1% nitrogen seed reaches **T_e ~ 1.9 eV** and q_perp ~ 10 MW/m2, agreeing with the two-point model.
- **Vapour containment, gate BR-CX-25.** The escape fraction of lithium toward the main plasma is held below
  **3e-3** (redeposition efficiency above **99.7%**) by baffled differential pumping.
- **The tritium inventory, gate BR-SX-09.** In-loop molten-salt extraction converts a static **~1.3 kg** lithium
  tritium trap (**37x** the operating inventory) into a milligram-scale in-vessel inventory and a recovery stream;
  permeation reaches steady state within minutes (lag **190 s** at 600 K to **30 s** at 800 K). Tin holds only
  **~0.01 g** at the surface but permeates it into coolant and structure, uncontained.
- **Supporting levers, gates BR-SX-03, BR-CX-02, BR-CX-08.** Permeation-barrier coatings: Al2O3 PRF ~1e3, Er2O3 ~3e2
  (TiC, TiN below); a double-null split from **8.0 to 4.4 MW/m2** (1.8x); the ELM-free negative-triangularity edge
  removes a **~1028 MW/m2** Type-I ELM transient (128x the steady load).
- **Design point, gate BR-L1-A12.** I_p 9.66 MA, B_0 8.0 T, centrepost 16.84 T, R_0 1.20 m, aspect ratio 2.5,
  delta -0.30, kappa 2.0, Q 3.076, P_fus 85.04 MW.

## The honest findings
Two gates are carried openly. This is an internal-platform concept, not a built or tested divertor. First, the
retention ranking is a modelling result at a single representative temperature (673 K); the **ordering is robust**
because it follows from the permeability ordering, but the exact multipliers depend on candidate-specific solubility
and trap parameters and on the operating-temperature profile across the film, which a built system would need to
measure. Second, the free-surface stability of flowing lithium under the combined Lorentz, gravitational and
capillary forces, the vapour-cloud control that maintains the escape fraction below 3e-3, and the MHD pumping head
are **engineering risks carried but not retired**, requiring flowing-lithium loop experiments in a prototypic field;
the full two-dimensional SOLPS-ITER confirmation of the detached solution at the full parallel load is the
next-fidelity step. None of these changes the down-select conclusion, which rests on the permeation ordering alone.

## Contents of this package
```
KFE-046_README.md             this file
KFE-046_CITATION.cff          machine-readable citation
KFE-046_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-046_RELATED.md            human-readable interlink index
KFE-046_PROVENANCE.md         codes, canon anchor, firewall, v1->v2 changelog
KFE-046_REPRODUCE.md          environment + step-by-step re-run
KFE-046_DATA_DICTIONARY.md    field definitions for every data file
KFE-046_NOTICE.md             copyright + rights + no-competing-interests
KFE-046_LICENSE               Apache-2.0 (code / scripts)
KFE-046_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-046_CONTACT.md            public contact -> /contact
KFE-046_MANIFEST.txt          file list (generated)
KFE-046_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-046_public_anchors.json
data/     KFE-046_canonical_anchors.csv · KFE-046_retention.csv · KFE-046_ladder.csv · KFE-046_inventory.csv · KFE-046_gates.csv/.json
figures/  KFE-046_fig1_retention.{png,svg} · KFE-046_fig2_ladder.{png,svg} · KFE-046_fig3_inventory.{png,svg} · KFE-046_figures_index.csv
scripts/  KFE-046_make_figures.py · KFE-046_verify_canon.py · KFE-046_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-046_make_figures.py        # regenerate all three figures from data/
python3 KFE-046_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property content, and no
legal or review meta. All numerical values are frozen public-canon design-point anchors, each carrying its gate
serial; the serials resolve in the Physics De-Risking Register (KFE-001). The breeder makes no net-electricity
claim, and economics is reported separately and is not part of this deposit. The heavy first-principles transport
and edge solves ran on a GPU high-performance-computing campaign, with the reduced-order thermofluid and containment
sweeps cross-checked on an in-house verification node; no hardware model or vendor is named, and no compute-cost
information is part of this record.

Contact: **https://www.kronosfusionenergy.com/contact**
