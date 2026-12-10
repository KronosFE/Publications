# KFE-112: Fleet Availability under Consumable-Centrepost Swap Cadence

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.105.
DOI **10.5281/zenodo.24546962** (supersedes 10.5281/zenodo.22645951).
Author: P. I. Ford. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
The fleet-availability and RAMI account for a fleet of **Hyperion**, the compact negative-triangularity spherical-tokamak
breeder. A fusion plant is judged on the calendar hours it delivers, so the reliability case is quantified with the same rigour
as the physics case. The record states the model as explicit equations, a series-system forced availability over eight plant
component classes grounded in the alternating-renewal limit theorem, a planned-outage overlay, and a calendar-weighted k-of-N
coverage functional that sizes the fleet under staggered maintenance, and solves it with an event-driven time-domain Monte-Carlo.
The central finding is a four-unit first-of-a-kind breeder fleet that clears 99% baseload coverage, with a planned cadence paced
by the consumable centrepost swap. The breeder is a strategic neutron source; capacity factor is the fraction of calendar hours a
unit operates and delivers that mission, and **no net-electricity claim is made**.

This is a **presentation and packaging** release of the public baseline, with minor corrections to wording and stated values. Every public number is held exactly to the frozen v1
deposit; nothing is re-derived, and no value is changed.

## The headline anchors (public canon)
- **The availability envelope, register AG-L1-A3.** Forced availability is **0.838 / 0.958 / 0.988** (first-of-a-kind, nominal,
  mature), from the eight-component-class series product pinned to the frozen anchors by a single solved scalar; including planned
  maintenance, total availability is **73.4% / 88.4% / 95.0%**, with forced outage **1419 / 368 / 105 h** per full-power year and
  scheduled outage **45 / 28 / 14 d** per year.
- **The capacity-factor distribution, register HX-01.** An event-driven alternating-renewal Monte-Carlo (**20,000** mission-years
  per scenario, seeded) reproduces the forced availability to better than **0.5** percentage points and resolves the annual
  capacity-factor tenth-to-ninetieth percentile band at **68-78% / 86-90% / 94-96%**; the running mean converges onto the frozen
  anchors with the standard M^-1/2 law.
- **Fleet sizing, register AG-L1-A3.** The calendar-weighted k-of-N coverage functional sizes the fleet to **4 / 2 / 2** units for
  99% baseload (k=1), with achieved coverage **0.9976 / 0.9921 / 0.9989** and staggered-outage weight **0.493 / 0.153 / 0.077** at
  the sized fleet, and to **6 / 4 / 3** units for the surge duty (k=2). The four-unit first-of-a-kind result is the honest sizing.
- **The reliability floor.** Plasma heating (unavailability share **0.215**) and power conversion (share **0.200**) carry the
  lowest class availabilities (**0.962-0.998**) and set the forced-availability floor; the magnet and cryoplant class (share
  **0.140**) is a floor-setter by outage duration through its **336** h repair rather than by failure frequency.
- **The planned cadence, register BR-L1-A13b.** For the breeder fleet the planned-outage cadence is set by the consumable
  centrepost. As the inboard tungsten-carbide shield grows from 0 to **45** cm the fast fluence (E > 0.1 MeV) falls from
  **2.9e25** to **1.7e23** n/m2 per full-power year and the coil life rises from **0.003** to **0.58** fpy, with the register
  recording **0.244** fpy at a ~31 cm shield. The ~0.58 fpy design cartridge life sets the swap interval.
- **Design point, register BR-L1-A1.** P_fus 85.04 MW, Q 3.076, I_p 9.66 MA, B_0 8.0 T, centrepost peak field 16.84 T, R_0 1.20 m,
  aspect ratio 2.5, delta -0.30, kappa 2.0.

## The honest findings
1. **Literature-class reliability priors (register AG-L1-A3).** Every per-class mean time between failures and mean time to repair
   is a representative fusion-plant RAMI value drawn from the reactor-study and failure-rate-database literature, not yet a
   Kronos-measured datum, because no Kronos hardware has yet accumulated operating hours. The envelope is a scenario bracket; the
   load-bearing outputs are the reproducible sizing rule and the stable sensitivity ranking, both robust across the bracket.
2. **Common-cause independence (register AG-L1-A3).** The coverage functional assumes statistically independent units; common-cause
   coupling across co-sited units (a shared cryoplant, a shared tritium plant, a shared grid connection) is unmodelled and would
   raise the sized fleet. Quantifying it from the first multi-unit operating data, and replacing the literature priors with measured
   values, is the follow-on that turns the bracket into a specification.

## Contents of this package
```
KFE-112_README.md             this file
KFE-112_CITATION.cff          machine-readable citation
KFE-112_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-112_RELATED.md            human-readable interlink index
KFE-112_PROVENANCE.md         codes, canon anchor, firewall, v1->v2 changelog
KFE-112_REPRODUCE.md          environment + step-by-step re-run
KFE-112_DATA_DICTIONARY.md    field definitions for every data file
KFE-112_NOTICE.md             copyright + rights + no-competing-interests
KFE-112_LICENSE               Apache-2.0 (code / scripts)
KFE-112_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-112_CONTACT.md            public contact -> /contact
KFE-112_MANIFEST.txt          file list (generated)
KFE-112_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-112_public_anchors.json
data/     KFE-112_canonical_anchors.csv - KFE-112_classes.csv - KFE-112_envelope.csv - KFE-112_coverage.csv - KFE-112_cadence.csv - KFE-112_gates.csv/.json
figures/  KFE-112_fig1_envelope.{png,svg} - KFE-112_fig2_coverage.{png,svg} - KFE-112_fig3_budget.{png,svg} - KFE-112_fig4_cadence.{png,svg} - KFE-112_figures_index.csv
scripts/  KFE-112_fleet_model.py - KFE-112_make_figures.py - KFE-112_verify_canon.py - KFE-112_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 KFE-112_fleet_model.py         # anchor-pinned solve + Monte-Carlo + coverage; writes data/KFE-112_coverage.csv
python3 -m pip install matplotlib      # only figure dependency
python3 KFE-112_make_figures.py        # regenerate all four figures from data/
python3 KFE-112_verify_canon.py        # confirm public canon anchors present + competing-interests line exact
```
The fleet model is pure standard library; only the figures need matplotlib.

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, intellectual-property, or compute-spend content, and no
legal or review meta. All numerical values are frozen public-canon anchors, each carrying its register serial; the serials resolve
in the Physics De-Risking Register (KFE-001). The breeder makes no net-electricity claim, and any economic analysis is reported
separately and is not part of this deposit. The physics anchors were produced on a GPU high-performance-computing campaign and the
fleet model runs on an in-house verification node, with no hardware model or vendor named.

Contact: **https://www.kronosfusionenergy.com/contact**
