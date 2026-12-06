# KFE-002: Hyperion as a Strategic-Materials Platform

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 1.1.
DOI **10.5281/zenodo.24546741** (supersedes 10.5281/zenodo.22645691).
Authors: P. I. Ford, G. L. Kulcinski. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
The public record of **Hyperion**, a compact negative-triangularity spherical-tokamak breeder sized to a
strategic-materials mission: tritium, helium-3, and a 14 MeV neutron flux for isotope production and
materials qualification. Sized to that mission, the machine brings both obstacles that stopped earlier breeders, machine scale and tritium inventory, below threshold, and the design closes its
power balance at demonstrated confinement.

This is a **presentation and packaging** release of the public baseline, with minor corrections to wording and stated values. Every public number is held exactly
to the frozen v1 deposit; nothing is re-derived, and no value is changed.

## The headline anchors (public canon)
- Plasma gain **Q = 3.076** at fusion power **85.04 MW** (gate BR-L1-A1), carried honestly as a driven,
  sub-ignition design-point target.
- Plasma current **9.66 MA** with no central solenoid; on-axis field 8.0 T, centrepost peak 16.84 T.
- Negative triangularity **δ = −0.30**; turbulence suppressed ~42 % (ion) and ~79–80 % (electron) vs the
  positive-triangularity twin, robust across a factor-sixteen collisionality scan.
- **80 %** of fusion energy leaves as 14.06 MeV neutrons (67.79 MW); source strength **3.01×10¹⁹ n s⁻¹**.
- Alpha confinement **99.98 %**; normalized beta β_N 2.13 with a 1.64× Troyon margin.
- Tritium breeding ladder from net **TBR 1.026** (literal recipe) to **1.42** (advanced blanket); per-unit
  surplus up to ~2.0 kg-T/yr makes one advanced unit a net exporter. National-scale supply is a fleet property.
- Helium-3 co-product ~0.9 kg/yr/unit (decay of banked surplus tritium); burner-scale He-3 is lunar-gated.
- Disruptions are the demanding result: current-quench 7–19 ms with a severe runaway avalanche
  (E/E_c ≈ 1128); shattered-pellet mitigation is a hard design requirement.

## Contents of this package
```
KFE-002_README.md             this file
KFE-002_CITATION.cff          machine-readable citation
KFE-002_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-002_RELATED.md            human-readable interlink index
KFE-002_PROVENANCE.md         codes, canon anchor, firewall, v1→v2 changelog
KFE-002_REPRODUCE.md          environment + step-by-step re-run
KFE-002_DATA_DICTIONARY.md    field definitions for every data file
KFE-002_NOTICE.md             copyright + rights + no-competing-interests
KFE-002_LICENSE               Apache-2.0 (code / scripts)
KFE-002_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-002_CONTACT.md            public contact → /contact
KFE-002_MANIFEST.txt          file list (generated)
KFE-002_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-002_public_anchors.json
data/     KFE-002_canonical_anchors.csv · KFE-002_gates.csv/.json · KFE-002_breeding_ladder.csv · KFE-002_nt_confinement.csv
figures/  KFE-002_fig1_nt_confinement.{png,svg} · KFE-002_fig2_breeding_ladder.{png,svg} · KFE-002_figures_index.csv
scripts/  KFE-002_make_figures.py · KFE-002_verify_canon.py · KFE-002_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-002_make_figures.py        # regenerate both figures from data/
python3 KFE-002_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property
content, and no legal or review meta. All numerical values are frozen public-canon design-point anchors, each carrying its
gate serial; the serials resolve in the Physics De-Risking Register (KFE-001). The breeder makes no
net-electricity claim, and economics is reported separately and is not part of this deposit.

Contact: **https://www.kronosfusionenergy.com/contact**
