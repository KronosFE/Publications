# KFE-031: From Tritium Consumer to Breeding Fleet (Net Blanket TBR for a Compact Spherical-Tokamak Breeder)

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.24.
DOI **10.5281/zenodo.24546825** (supersedes 10.5281/zenodo.22645706).
Authors: P. I. Ford, G. L. Kulcinski. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
The neutronics-and-fleet anchor for **Hyperion**, the compact negative-triangularity spherical-tokamak breeder. A
deuterium-tritium plant that does not breed its own tritium is a consumer of a scarce, decaying, essentially
unbuyable fuel; a plant that breeds a surplus is the seed of a supply chain. The distinction is set by a single
neutron-economy quantity, the net tritium breeding ratio (TBR), and in a compact spherical tokamak that quantity is
capped by the small inboard coverage the centrepost permits. This record treats the blanket TBR as a governed design
lever rather than a fixed number: it derives the net-breeding functional from the linear Boltzmann transport
equation, closes it against a tritium-inventory rate equation whose surplus term propagates directly to fleet scale,
and places the lever quantitatively with three-dimensional Monte-Carlo neutronics.

This is a **presentation and packaging** release of the public baseline, with minor corrections to wording and stated values. Every public number is held exactly to the
frozen v1 deposit; nothing is re-derived, and no value is changed.

## The headline anchors (public canon)
- **The breeding lever, gate BR-L2-A7.** One-dimensional net TBR rises monotonically with the beryllium (n,2n)
  multiplier setting: a bare lithium blanket sits below unity at **0.86** (a consumer); the literal
  beryllium-multiplied recipe reaches **1.026 to 1.062**; a dedicated 5 cm solid-beryllium layer raises it to
  **1.158**; and the void-reduced advanced blanket reaches a confirmed per-unit ceiling of **1.420**, verified
  across twelve configurations.
- **Robustness, gates BR-L2-A7 and BR-L2-A7c.** The breeding number reproduces across an independent nuclear-data
  evaluation (ENDF/B-VIII.0 versus FENDL-3.2) to under **0.3%**, and a lithium-lead (Pb-15.7Li) alternative changes
  it by only **+0.004**: the ceiling is a property of geometry and cross-sections, not of one code path or one
  breeder material.
- **The honest self-sufficiency crossing, gate H-C1.** Scaled to a realistic three-dimensional coverage fraction
  **f_cov = 0.87**, the literal recipe falls to **0.924** (below breakeven) while the solid-beryllium lever reaches
  **1.007** and the advanced blanket **1.235**, clearing the **1.05 to 1.10** self-sufficiency window with margin.
  The literal recipe would need near-total coverage (0.99); the solid-beryllium lever needs at least **91%**.
- **From unit to fleet, gates BR-L1-A6 and BR-OUT-1.** The per-unit surplus law S = (TBR - 1) x the burn rate
  **4.769 kg-T/fpy** is exact on the register scenario anchors (1.6215 at TBR 1.34; 3.8152 at TBR 1.80). A single
  coverage-honest unit self-sustains but does not export; a four-unit fleet on the advanced blanket exports a
  foundry-scale **3.6 to 4.5 kg-T/fpy**.
- **The strategic co-product, gate BR-OUT-2.** Banked surplus tritium beta-decays (half-life **12.32 yr**) to
  about **0.89 kg** of helium-3 per unit per year at equilibrium at the defensible ceiling, kilogram-class against
  a US strategic supply of only **1 to 2 kg/yr**. Burner-scale helium-3 (45 to 192 breeders per D-3He
  tandem-mirror burner) stays gated on lunar supply, not on the breeding ratio.
- **Design point, gate BR-L1-A12.** I_p 9.66 MA, B_0 8.0 T, centrepost 16.84 T, R_0 1.20 m, aspect ratio 2.5,
  delta -0.30, kappa 2.0, Q 3.076, P_fus 85.04 MW; 14 MeV neutron power 67.79 MW; design configuration config-22021.

## The honest finding
The single honest gate is coverage and qualification (H-C1). The advanced-blanket ceiling of 1.420 is a
one-dimensional, homogenised, radial-infinite-cylinder result that requires the advanced blanket, the
solid-beryllium (or Be12Ti) multiplier layer, the void-reduced breeder and the steel reflector, to be mechanically
and thermally designed, fabricated and qualified, which it is not yet. A single unit at the coverage-honest literal
recipe is a self-sufficiency machine, not a single-unit exporter, and no single unit is claimed to meet a national
tritium supply on its own. The migration from the coverage factor used here to a CAD-faithful three-dimensional net
TBR is the subject of the DAGMC companion and is the work that turns the coverage assumption into a computed number.

## Contents of this package
```
KFE-031_README.md             this file
KFE-031_CITATION.cff          machine-readable citation
KFE-031_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-031_RELATED.md            human-readable interlink index
KFE-031_PROVENANCE.md         codes, canon anchor, firewall, v1->v2 changelog
KFE-031_REPRODUCE.md          environment + step-by-step re-run
KFE-031_DATA_DICTIONARY.md    field definitions for every data file
KFE-031_NOTICE.md             copyright + rights + no-competing-interests
KFE-031_LICENSE               Apache-2.0 (code / scripts)
KFE-031_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-031_CONTACT.md            public contact -> /contact
KFE-031_MANIFEST.txt          file list (generated)
KFE-031_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-031_public_anchors.json
data/     KFE-031_canonical_anchors.csv · KFE-031_lever.csv · KFE-031_coverage.csv · KFE-031_surplus.csv · KFE-031_gates.csv/.json
figures/  KFE-031_fig1_lever.{png,svg} · KFE-031_fig2_coverage.{png,svg} · KFE-031_fig3_surplus.{png,svg} · KFE-031_figures_index.csv
scripts/  KFE-031_make_figures.py · KFE-031_verify_canon.py · KFE-031_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-031_make_figures.py        # regenerate all three figures from data/
python3 KFE-031_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property content, and no
legal or review meta. All numerical values are frozen public-canon design-point anchors, each carrying its gate
serial; the serials resolve in the Physics De-Risking Register (KFE-001). The breeder makes no net-electricity
claim, and economics is reported separately and is not part of this deposit. The heavy first-principles neutronics
ran on a GPU high-performance-computing campaign, with the reduced-order fuel-cycle integrations cross-checked on an
in-house verification node; no hardware model or vendor is named.

Contact: **https://www.kronosfusionenergy.com/contact**
