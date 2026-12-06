# KFE-038: Beryllium and Be12Ti Neutron Multipliers for a Compact Spherical-Tokamak Breeder

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.31.
DOI **10.5281/zenodo.24546841** (supersedes 10.5281/zenodo.22645889).
Authors: P. I. Ford, G. L. Kulcinski. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
The neutron-multiplier qualification for **Hyperion**, the compact negative-triangularity spherical-tokamak breeder.
Tritium self-sufficiency in a compact deuterium-tritium breeder is bought by the neutron multiplier, and the choice
of multiplier material and its pebble-bed form are the levers that decide whether the blanket breaks even. This
record solves a controlled material swap at the closing blanket configuration, geometry frozen and only the
breeder-zone multiplier changed, ranking five candidate media by their closure margin, showing the ranking robust to
the evaluated nuclear-data library, falsifying the dual-role hypothesis that a lead multiplier could double as
inboard shield, and placing the qualified multiplier in its activation and breeding context.

This is a **presentation and packaging** release of the public baseline, with minor corrections to wording and stated values. Every public number is held exactly to the
frozen v1 deposit; nothing is re-derived, and no value is changed.

## The headline anchors (public canon)
- **Beryllium is the best multiplier, gate BR-L2-A7.** At the closing configuration (coupled OpenMC, FENDL-3.2,
  1.2e8 histories), beryllium closes tritium at net **TBR 1.054**, the widest margin; the beryllide **Be12Ti** holds
  self-sufficiency razor-thin at **1.002** while answering beryllium's helium-swelling problem. Every lead-bearing and
  molten-salt option falls below closure: **FLiBe 0.908, PbLi 0.828, lead 0.806**. The ordering follows the (n,2n)
  threshold physics: beryllium opens low (1.85 MeV) and broad, lead high (7.4 MeV) and narrow.
- **Library-robust, gate BR-L2-A7.** FENDL-3.2 and ENDF/B-VIII.0 agree to **+0.54%** on beryllium (1.0537 vs 1.0593)
  and **+0.63%** on lead (0.8061 vs 0.8111), far inside the 0.25-wide gap between closure and failure.
- **The breeding ladder, gate BR-L2-A7u.** In its blanket the beryllium multiplier lifts the breeding ratio from an
  as-drawn **0.742** deficit through the literal 80%-packing recipe (**1.062**) and a dedicated 5 cm solid-beryllium
  layer (**1.18 to 1.20**) to the canonical **1.189** at coverage fraction 0.90, clearing the **1.05**
  self-sufficiency gate and held below the **1.42** design ceiling (the 1.475 optimum refused). The admissible window
  runs 1.123 to 1.189 to 1.215 across f_cov 0.85 to 0.90 to 0.92; the surplus is 0.59 to 1.02 kg-T/fpy per unit,
  doubling in 2.7 to 4.8 years.
- **A breeding lever, not a centrepost-life lever, gate BR-L2-A7.** With the multiplier outboard, centrepost life is
  statistically flat across the swap (FLiBe 0.207, beryllium **0.199**, lead 0.196, Be12Ti 0.188, PbLi **0.163** fpy,
  all in the consumable 0.16 to 0.21 band). Moving any multiplier inboard shortens centrepost life (beryllium -38%,
  lead -46%, PbLi -25%): the dual-role shortcut is falsified.
- **Activation stays below Class C, gate BR-L2-A7.** Breeder-zone specific activity collapses **39%** in the first
  second from prompt beryllium-8 and helium-6 decay (1.83e14 to 1.12e14 Bq/kg), then decays to 2.76e11 Bq/kg at 100
  years. The largest Class-C index anywhere is the ceramic breeder at **9.4e-3** (two orders below the boundary,
  driven by carbon-14); structural Eurofer sits at Class-A index **0.47**, with no greater-than-Class-C waste.
- **Verification, gate BV-05.** Beryllium at the closing configuration reproduces the stored on-disk breeding anchor
  to net TBR 1.0537 +/- 0.0005 against 1.0533; the whole sweep scales from an independently re-run baseline.
- **Design point, gate BR-L1-A12.** P_fus 85.04 MW, Q 3.076, I_p 9.66 MA, B_0 8.0 T, centrepost 16.84 T, R_0 1.20 m,
  aspect ratio 2.5, delta -0.30, kappa 2.0; neutron balance leakage 0.121, nuclear heating 74.6 MW; config-22021.

## The honest finding
The single honest finding, carried openly, is that the reported ratios are beginning-of-life values. The lithium-6
burnup that slowly erodes the breeding channel over the operating life, and the helium-swelling kinetics the
multiplier accumulates, are stated here as physics and estimated to first order but are not time-integrated in the
transport. A coupled depletion study that evolves both is the one named next step; the coverage and lithium-6
enrichment headroom in the breeding ladder is sized to absorb the end-of-life erosion that study will quantify.

## Contents of this package
```
KFE-038_README.md             this file
KFE-038_CITATION.cff          machine-readable citation
KFE-038_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-038_RELATED.md            human-readable interlink index
KFE-038_PROVENANCE.md         codes, canon anchor, firewall, v1->v2 changelog
KFE-038_REPRODUCE.md          environment + step-by-step re-run
KFE-038_DATA_DICTIONARY.md    field definitions for every data file
KFE-038_NOTICE.md             copyright + rights + no-competing-interests
KFE-038_LICENSE               Apache-2.0 (code / scripts)
KFE-038_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-038_CONTACT.md            public contact -> /contact
KFE-038_MANIFEST.txt          file list (generated)
KFE-038_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-038_public_anchors.json
data/     KFE-038_canonical_anchors.csv · KFE-038_ranking.csv · KFE-038_ladder.csv · KFE-038_activation.csv · KFE-038_gates.csv/.json
figures/  KFE-038_fig1_ranking.{png,svg} · KFE-038_fig2_ladder.{png,svg} · KFE-038_fig3_activation.{png,svg} · KFE-038_figures_index.csv
scripts/  KFE-038_make_figures.py · KFE-038_verify_canon.py · KFE-038_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-038_make_figures.py        # regenerate all three figures from data/
python3 KFE-038_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property content, and no
legal or review meta. All numerical values are frozen public-canon design-point anchors, each carrying its gate
serial; the serials resolve in the Physics De-Risking Register (KFE-001). The breeder makes no net-electricity claim,
and economics is reported separately and is not part of this deposit. The heavy first-principles transport and
depletion ran on a GPU high-performance-computing campaign, with the reduced-order reductions cross-checked on an
in-house verification node; no hardware model or vendor is named.

Contact: **https://www.kronosfusionenergy.com/contact**
