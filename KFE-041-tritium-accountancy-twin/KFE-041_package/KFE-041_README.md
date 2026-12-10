# KFE-041: A Real-Time Tritium-Accountancy Twin for a Compact Spherical-Tokamak Breeder

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.34.
DOI **10.5281/zenodo.24546847** (supersedes 10.5281/zenodo.22645876).
Authors: P. I. Ford, G. L. Kulcinski. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
The in-vessel tritium accountancy anchor for **Hyperion**, the compact negative-triangularity spherical-tokamak
breeder. A deuterium-tritium breeder must know, at all times, where its tritium is: tritium is the fuel, the bred
product, and the dominant radiological hazard, and it is mobile. Two terms of the plant balance cannot be measured
directly and must be computed: the tritium held inside the vessel wall, and the tritium permeating through it into
the structure and coolant. This record fixes both from a finite-element hydrogen-transport solve of the actual
first-wall stack and specifies the real-time accountancy twin that tracks them, separating the tritium bred as
product from the tritium held as holdup.

This is a **presentation and packaging** release of the public baseline, with minor corrections to wording and stated values. Every public number is held exactly to the
frozen v1 deposit; nothing is re-derived, and no value is changed.

## The headline anchors (public canon)
- **The permeation loss, gate BR-L2-A25.** A FESTIM solve of the 0.5 mm tungsten on 2 mm Eurofer97 stack gives a
  steady permeation flux of **5.16 x 10^14 T m^-2 s^-1** on the operating gradient (**0.082 g T m^-2 fpy^-1**): only
  **0.00052 to 0.00060%** of the implanted flux permeates, with about **99.9995%** re-emitted. The flux is
  temperature-independent (**6.00 x 10^14** isothermal), exactly linear in wall load (J = 6.0 x 10^-6 phi), and
  exact to the analytic two-layer series-resistance limit (**R_p = 0.999997**); the stack is
  tungsten-diffusion-limited.
- **The retained inventory, gate BR-L2-A25.** The held in-wall inventory is a resolved function of wall
  temperature, from **8.8 ug/m^2** on the operating gradient (800 to 600 K) to **0.42 mg/m^2** in the cold 600 K
  bound, dominated by the 1.00 eV tungsten trap. Breakthrough is fast, **30 to 190 s** (192 s at 600 K, 29 s at
  800 K): a fast-settling, well-posed state. Hot-wall operation minimises the held inventory.
- **The top-level ledger, gates BR-L1-A6 and BR-OUT-1.** At a burn rate of **4.769 kg-T/fpy** the plant exports a
  surplus of **1.62 to 3.82 kg-T/fpy** (net TBR 1.34 to 1.80); the first-wall permeation term of **8 to 10 g T/fpy**
  moves the self-sufficiency break-even ratio only to **TBR_c approx 1.002**. Start-up inventory scales with the
  reserve horizon: **2.38 / 4.77 / 9.54 kg** for 0.5 / 1 / 2 yr, with the tritium-plant start-up at ~**1.07 kg** and
  an in-process inventory of ~**675 g**.
- **Product versus holdup, gates BR-CX-17 and BR-L2-A25.** The bred product is kilogram-scale (the surplus, a
  start-up inventory of order 1 kg, an in-process ceramic inventory of ~4.8 g recovered at ~98% over a ~10.9 h
  pebble residence), while the in-vessel holdup is grams and below (permeation 8 to 10 g/fpy, a retained wall
  inventory over the whole 100 m^2 first wall of ~0.9 mg). The orders-of-magnitude separation lets one balance close
  against both the fuel cycle and the safeguards frame.
- **Design point, gate BR-L1-A12.** I_p 9.66 MA, B_0 8.0 T, centrepost 16.84 T, R_0 1.20 m, aspect ratio 2.5,
  delta -0.30, kappa 2.0, Q 3.076, P_fus 85.04 MW.

## The honest findings
Two gates are carried openly. First, the FESTIM solve omits neutron-damage traps, so the retained inventory is a
**lower bound**: irradiation-induced traps in tungsten can raise it by one to two orders of magnitude as
displacement damage accumulates, and the twin carries a damage-dependent trap population that grows with fluence.
The steady permeation loss is unaffected, because traps delay the flux but do not change its steady value, so the
self-sufficiency bookkeeping stands as computed. Second, the independent verification of the loss term is
**analytic rather than a second code**: a TMAP8 code-to-code cross-check is scoped but the local build was
incomplete, and is recorded as an open cross-code item. The twin modules (BR-034, BR-081, BR-084, BR-085) are
pre-registered targets, each gated to close to safeguards tolerance before it is granted authority.

## Contents of this package
```
KFE-041_README.md             this file
KFE-041_CITATION.cff          machine-readable citation
KFE-041_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-041_RELATED.md            human-readable interlink index
KFE-041_PROVENANCE.md         codes, canon anchor, firewall, v1->v2 changelog
KFE-041_REPRODUCE.md          environment + step-by-step re-run
KFE-041_DATA_DICTIONARY.md    field definitions for every data file
KFE-041_NOTICE.md             copyright + rights + no-competing-interests
KFE-041_LICENSE               Apache-2.0 (code / scripts)
KFE-041_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-041_CONTACT.md            public contact -> /contact
KFE-041_MANIFEST.txt          file list (generated)
KFE-041_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-041_public_anchors.json
data/     KFE-041_canonical_anchors.csv · KFE-041_permeation.csv · KFE-041_inventory.csv · KFE-041_ledger.csv · KFE-041_gates.csv/.json
figures/  KFE-041_fig1_permeation.{png,svg} · KFE-041_fig2_inventory.{png,svg} · KFE-041_fig3_ledger.{png,svg} · KFE-041_figures_index.csv
scripts/  KFE-041_make_figures.py · KFE-041_verify_canon.py · KFE-041_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-041_make_figures.py        # regenerate all three figures from data/
python3 KFE-041_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property content, and no
legal or review meta. All numerical values are frozen public-canon design-point anchors, each carrying its gate
serial; the serials resolve in the Physics De-Risking Register (KFE-001). The breeder makes no net-electricity
claim, and economics is reported separately and is not part of this deposit. The heavy first-principles transport
and activation ran on a GPU high-performance-computing campaign, with the reduced-order fuel-cycle integrations
cross-checked on an in-house verification node; no hardware model or vendor is named, and no compute-cost
information is part of this record.

Contact: **https://www.kronosfusionenergy.com/contact**
