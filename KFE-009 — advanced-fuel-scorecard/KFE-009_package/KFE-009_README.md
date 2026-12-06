# KFE-009: An Advanced-Fuel Scorecard for D–T, D–D, D–³He and p–¹¹B

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.2.
DOI **10.5281/zenodo.24546753** (supersedes 10.5281/zenodo.22645766).
Authors: P. I. Ford, G. L. Kulcinski. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
A computed scorecard that grades the four candidate fusion fuels, D–T, D–D, D–³He and p–¹¹B, on one ruler:
reactivity, branch-resolved neutron fraction, ideal-ignition triple product, fusion-to-bremsstrahlung ratio,
and the recoverable energy fraction set by direct conversion. Each axis is derived from the reaction kinetics
rather than asserted. The architecture then follows the grades rather than the pull toward a neutron-free
ideal: Kronos runs D–T in a spherical-tokamak breeder where the neutron is the product, and D–³He in a
tandem-mirror burner where power is the product.

This is a **presentation and packaging** release of the public baseline, with minor corrections to wording and stated values. Every public number is held exactly
to the frozen v1 deposit; nothing is re-derived, and no value is changed.

## The headline results (public canon)
- **Neutron fraction**, the decisive axis: D–T ≈ 80 %, semi-catalyzed D–D ≈ 66 %, D–³He **5.44 %** at the
  Kronos mix (x = 0.30), p–¹¹B < 0.2 %.
- The burner's **5.44 %** is a fully accounted **deuterium residue**, not a property of the D–³He reaction
  (which makes no neutron). A four-branch power balance of the 4298.5 MW burner point gives P_n = 234.3 MW
  and f_n = 5.45 %, reproducing the register anchor of **233.95 MW / 5.44 %** to within 0.01 %.
- **Fuel-mix optimum coincides with the neutron minimum**: Q_E peaks at 1.319 near x ≈ 0.28–0.30; the frozen
  design point sits at x = 0.30 with Q_E = 1.318, f_n = 5.44 %, P_fus = 4298.5 MW.
- **Reactivity ladder**: D–T dominates by one to four orders of magnitude, peaking at ⟨σv⟩ = 8.95×10⁻²² m³ s⁻¹
  near 66.7 keV; at 50 keV, D–³He runs at ~10 % of D–T and p–¹¹B below 1 %.
- **Ignition and radiation walls**: D–³He clears the bremsstrahlung floor by a wide margin near 60–100 keV;
  p–¹¹B has no finite Maxwellian ignition minimum and is radiation-marginal even at its optimum.
- **The Kronos reading**: D–T breeder (f_n 79.7 %, Q 3.076, 85.04 MW, I_p 9.66 MA, centrepost 16.84 T) and
  D–³He burner (f_n 5.44 %, Q_E 1.318, plug 26.49 T, η_DEC 0.70 (design basis; 0.49 floor)). Two distinct machines, two distinct magnets.
- **The one honest cost**: D–³He fuel availability is lunar-gated at burner-fleet scale; the breeder's
  helium-3 co-production is the strategic answer, developed in the companion fuel-cycle analysis.

## Contents of this package
```
KFE-009_README.md             this file
KFE-009_CITATION.cff          machine-readable citation
KFE-009_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-009_RELATED.md            human-readable interlink index
KFE-009_PROVENANCE.md         codes, canon anchor, firewall, v1→v2 changelog
KFE-009_REPRODUCE.md          environment + step-by-step re-run
KFE-009_DATA_DICTIONARY.md    field definitions for every data file
KFE-009_NOTICE.md             copyright + rights + no-competing-interests
KFE-009_LICENSE               Apache-2.0 (code / scripts)
KFE-009_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-009_CONTACT.md            public contact → /contact
KFE-009_MANIFEST.txt          file list (generated)
KFE-009_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-009_public_anchors.json
data/     KFE-009_canonical_anchors.csv · KFE-009_reactivity_ladder.csv · KFE-009_neutron_fraction.csv · KFE-009_branch_power.csv · KFE-009_mix_optimization.csv · KFE-009_scorecard.csv
figures/  KFE-009_fig1_reactivity_ladder.{png,svg} · KFE-009_fig2_neutron_fraction.{png,svg} · KFE-009_fig3_branch_power.{png,svg} · KFE-009_fig4_mix_optimization.{png,svg} · KFE-009_figures_index.csv
scripts/  KFE-009_make_figures.py · KFE-009_verify_canon.py · KFE-009_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-009_make_figures.py        # regenerate all four figures from data/
python3 KFE-009_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property content, and
no legal or review meta. The competitive fuel grades are public reaction physics (Bosch–Hale, Nevins–Swain,
ENDF/B-VIII.0, NACRE-II); the Kronos operating numbers are frozen public-canon design-point anchors that
resolve in the Physics De-Risking Register (KFE-001). No economics appears in this deposit.

Contact: **https://www.kronosfusionenergy.com/contact**
