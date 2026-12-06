# KFE-033: The Centrepost Life-Limiter

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.26.
DOI **10.5281/zenodo.24546831** (supersedes 10.5281/zenodo.22645708).
Author: P. I. Ford. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
The fast-fluence, displacement-damage, and shielding analysis that sets the cartridge-replacement cadence for the
inboard centrepost of **Hyperion**, the compact negative-triangularity spherical-tokamak breeder. The slim inboard
centrepost that gives a spherical tokamak its compactness sits closest to the 14 MeV source and cannot be thickly
shielded without displacing the breeding blanket, and its high-temperature REBCO conductor reaches its irradiation
limit in a small fraction of a full-power year (fpy). Kronos does not argue this away; it quantifies it. This record
solves the fixed-source neutron transport for the frozen design point, folds the tallied spectrum against an
NRT / arc-dpa damage model, and converts the result into a **consumable, scheduled-replacement cartridge** cadence.

This is a **presentation and packaging** release of the public baseline, with minor corrections to wording and stated values. Every public number is held exactly to the
frozen v1 deposit; nothing is re-derived, and no value is changed.

## The headline anchors (public canon)
- **Fast-fluence attenuation, gate BR-L1-A13b.** Over the fixed 45 cm inboard standoff a tungsten-carbide shield and
  a lithium breeding mantle compete one for one. The centrepost fast fluence falls from **2.928e25** (bare) to
  **1.729e23** n/m2/fpy (full WC), a factor of **169**, with an effective removal coefficient that hardens from
  **0.070** to **0.141** per cm with depth (e-folding 14.3 to 7.1 cm).
- **REBCO fast-fluence ceiling, gate BR-SX-04.** The retirement fluence is **3.9e22 n/m2** for artificial-pinning-centre
  tape (un-doped break-even 5.64e22), set by first-principles DFT+U and YBCO displacement-cascade molecular dynamics.
- **Design cartridge life, gate SC-BR-2.** At the full-WC corner and the REBCO ceiling the life is **0.226 fpy**, the
  register anchor **0.22 fpy** (thin 5 cm 0.0048 fpy, thick 40 cm 0.194 fpy); every split sits below the **0.13 fpy**
  admissibility floor (BOM-01).
- **Reference damage rate, gate BR-L1-A13.** The structural displacement rate is **18.85 dpa/fpy** on the conservative
  NRT convention (wall-loading-anchored 19.66; BR-SX-02); the arc-dpa reduction toward 0.3 efficiency (BR-L2-A24) is
  carried as unclaimed margin.
- **Coverage versus protection, gate BR-L1-A13b.** Net 1-D TBR falls **1.035 to 0.923** across the standoff, below the
  1.05 self-sufficiency line at every split; the KKT optimum is the corner (full standoff to shield), with
  self-sufficiency recovered in the 3-D outboard closure.
- **Admissible current window, gate KX-L1-A21.** The centrepost-life ceiling caps the plasma current to
  **[8.78, 9.66] MA** over q95 in [2.7, 3.3]; the mid-current edge extends life to **0.496 fpy** (x2.25; BR-SX-16).
- **Cadence and availability, gates SC-BR-2 / BR-SX-12 / BR-SX-18.** The replacement cadence is ~**4.5** swaps/fpy
  (3-D CAD regression **4.9**), ~2.0 at mid-current; swap-limited fleet availability is **0.590** (design) and
  **0.648** (mid-current), honestly below the **0.69** capacity-factor target.
- **Design point, gate BR-L1-A12.** I_p 9.66 MA, B_0 8.0 T, centrepost peak 16.84 T, R_0 1.20 m, a 0.48 m, aspect
  ratio 2.5, delta -0.30, kappa 2.0, Q 3.076, P_fus 85.04 MW; monoenergetic 14.06 MeV source at 3.016e19 1/s. The
  breeder centrepost governs at 16.84 T and must never be conflated with the distinct 26.49 T burner plug coil.

## The open gate
One honest engineering gate remains open and is named, not buried: inboard radial-budget closure. The centrepost
winding plus a 30 cm WC shield occupies **0.74 m** against the available **0.72 m** inboard envelope, a ~2 cm overrun
(BR-SX-13, BR-SXD-06). The structural budget (181 MPa bore stress, 6x margin) and the quench budget already pass; the
overrun requires a shield and winding re-optimisation or a modest geometry relief and is carried as an explicit open
item.

## Contents of this package
```
KFE-033_README.md             this file
KFE-033_CITATION.cff          machine-readable citation
KFE-033_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-033_RELATED.md            human-readable interlink index
KFE-033_PROVENANCE.md         codes, canon anchor, firewall, v1->v2 changelog
KFE-033_REPRODUCE.md          environment + step-by-step re-run
KFE-033_DATA_DICTIONARY.md    field definitions for every data file
KFE-033_NOTICE.md             copyright + rights + no-competing-interests
KFE-033_LICENSE               Apache-2.0 (code / scripts)
KFE-033_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-033_CONTACT.md            public contact -> /contact
KFE-033_MANIFEST.txt          file list (generated)
KFE-033_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-033_public_anchors.json
data/     KFE-033_canonical_anchors.csv - KFE-033_trade.csv - KFE-033_removal.csv - KFE-033_cadence.csv - KFE-033_gates.csv/.json
figures/  KFE-033_fig1_fluence.{png,svg} - KFE-033_fig2_life.{png,svg} - KFE-033_fig3_cadence.{png,svg} - KFE-033_figures_index.csv
scripts/  KFE-033_make_figures.py - KFE-033_verify_canon.py - KFE-033_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-033_make_figures.py        # regenerate all three figures from data/
python3 KFE-033_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property content, and no
legal or review meta. All numerical values are frozen public-canon design-point anchors, each carrying its gate
serial; the serials resolve in the Physics De-Risking Register (KFE-001). The breeder makes no net-electricity claim,
and economics is reported separately and is not part of this deposit. The computationally dominant neutron-transport
and tally reduction ran on a GPU high-performance-computing campaign; the NJOY processing, the cascade analysis, and
the trade-curve reduction were cross-checked on an in-house verification node, with no hardware model or vendor named.

Contact: **https://www.kronosfusionenergy.com/contact**
