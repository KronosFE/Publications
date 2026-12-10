# KFE-052: Pellet Fueling, Particle Balance, and Helium-Ash Exhaust for a Compact Spherical-Tokamak Breeder

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.45.
DOI **10.5281/zenodo.24546861** (supersedes 10.5281/zenodo.22645848).
Author: P. I. Ford. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
The closed particle balance for **Hyperion**, the compact negative-triangularity spherical-tokamak
breeder. A machine that holds its burn must do three physically coupled things at once and inside a single
wall-load budget: fuel the core faster than it burns, hold the operating density the power balance assumes,
and clear the helium ash the reactions leave behind. This record reports that balance end to end, from the
fueling source through the density ceiling to the ash exhaust, casting it as a coupled species-continuity
problem and grounding each step in the frozen design-point calculations of the Physics De-Risking Register.

This is a **presentation and packaging** release of the public baseline, with minor corrections to wording and stated values. Every public number is held exactly
to the frozen v1 deposit; nothing is re-derived, and no value is changed.

## The headline anchors (public canon)
- **Design point, gates BR-L1-A1 / BR-L1-A12.** Fusion power **85.04 MW** at gain Q = **3.076**, plasma
  current **9.66 MA**, on-axis field 8.0 T (centrepost **16.84 T**), negative triangularity delta = **-0.30**,
  elongation 2.0, major radius 1.20 m, aspect ratio 2.5. The plasma occupies a volume of only **10.9 m3**.
- **The source budget, gate BR-L1-A1.** Each D-T reaction makes one 3.5 MeV alpha and one 14.1 MeV neutron.
  At 85.04 MW the core makes helium ash at S_alpha = **3.02e19 /s** and burns D-T ions at **6.03e19 /s**.
- **Alpha confinement, gates BR-L1-A14 / BR-L2-A20.** Orbit-following (an in-house guiding-centre follower
  arbitrated with ASCOT5 at 1e5 markers) places **99.99%** of the alphas on confined orbits: prompt loss
  0.013 to 0.023%, first-wall alpha load 0.08 to 0.22 kW/m2. Essentially every alpha thermalizes into ash the
  divertor must exhaust.
- **The density ceiling, gate BR-CX-09.** The operating density is set not by the classical Greenwald gas
  limit (n_GW = **1.33e21 /m3**) but by the first-wall neutron budget. Gas fueling reaches a density fraction
  f_G about **0.45**, while holding the neutron wall load fixed caps the useful band at f_G about **0.36**
  (an operating density of 4.80e20 /m3), a **+38%** neutron penalty at the higher density.
- **What pellets buy, gate BR-CX-09.** Within that ceiling, pellet injection buys core **peaking**, not
  average density. Because the fusion rate scales as the mean square density, a peaking factor p delivers a
  fusion-rate gain g(p) = p^2/(2p-1): **1.33x** at p = 2 and **1.80x** at p = 3, at fixed volume-average
  density; the wall load rises in proportion, so under the wall budget the gain is the design fusion power at an
  average density lower by 1/sqrt(g), about 25% at p = 3. A 2 mm solid D-T pellet holds about 2.0e21 atoms and sustaining the
  throughput needs an injection cadence near 5 Hz.
- **The helium-ash exhaust requirement, gate BR-CX-09.** The global ash balance n_He V / tau_He = S_alpha
  gives f_He[%] = 0.575 tau_He[s], so a 5% ash tolerance caps the effective helium confinement time at
  tau_He about **8.7 s**. The dilution cost scales as (1 - 2 f_He)^2: at 5% ash a 19% fusion-power penalty
  and Delta Z_eff = 0.10. The 8.7 s ceiling is looser than dedicated exhaust experiments have already met.
- **Fueling actuation, gates KX-L1-A21 / KFE-CF-SH-046.** The single-pass burn-up fraction is only **0.57%**
  (tau_p = 0.5 s, throughput 1.05e22 /s), so the fueling system processes about 175 times the burn rate and
  retention efficiency drives the actuator economy. A pellet-fueling scheduler meets the density setpoint at
  improved efficiency relative to gas and ties into the operating-current-window controller, which holds the
  current in the band **[8.78, 9.66] MA**.

## The honest finding
The pellet-peaking benefit is quantified here as a scaling argument: the relation g(p) = p^2/(2p-1) gives the
fusion-rate gain for a given peaking factor, and the neutral-gas-shielding scaling estimates the penetration
depth of a given pellet, but the step that closes the loop, converting a deposited profile into the achieved
steady-state peaking factor and the associated confinement time, requires a self-consistent core
particle-transport calculation with the anomalous pinch resolved on the negative-triangularity turbulence
(gate BR-CX-09b, flagged by BR-CX-09). Until that runs, the peaking gain is an upper-bound scaling, not a
predicted operating value. The source-to-exhaust budget and the exhaust and dilution relations do not depend
on the peaking closure and stand on the frozen anchors.

## Contents of this package
```
KFE-052_README.md             this file
KFE-052_CITATION.cff          machine-readable citation
KFE-052_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-052_RELATED.md            human-readable interlink index
KFE-052_PROVENANCE.md         codes, canon anchor, firewall, v1->v2 changelog
KFE-052_REPRODUCE.md          environment + step-by-step re-run
KFE-052_DATA_DICTIONARY.md    field definitions for every data file
KFE-052_NOTICE.md             copyright + rights + no-competing-interests
KFE-052_LICENSE               Apache-2.0 (code / scripts)
KFE-052_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-052_CONTACT.md            public contact -> /contact
KFE-052_MANIFEST.txt          file list (generated)
KFE-052_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-052_public_anchors.json
data/     KFE-052_canonical_anchors.csv · KFE-052_particle_balance.csv · KFE-052_density_ceiling.csv · KFE-052_ash_exhaust.csv · KFE-052_peaking_gain.csv · KFE-052_gates.csv/.json
figures/  KFE-052_fig1_particle_balance.{png,svg} · KFE-052_fig2_density_ceiling.{png,svg} · KFE-052_fig3_ash_exhaust.{png,svg} · KFE-052_fig4_peaking_gain.{png,svg} · KFE-052_figures_index.csv
scripts/  KFE-052_make_figures.py · KFE-052_verify_canon.py · KFE-052_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-052_make_figures.py        # regenerate the four figures from data/
python3 KFE-052_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property content, and
no legal or review meta. All numerical values are frozen public-canon design-point anchors, each carrying its
gate serial; the serials resolve in the Physics De-Risking Register (KFE-001). The breeder makes no
net-electricity claim, and economics is reported separately and is not part of this deposit. The species
transport sweeps and the alpha orbit-following ran on a GPU high-performance-computing campaign; the
reduced-order power-and-particle-balance engine ran alongside on an in-house verification node.

Contact: **https://www.kronosfusionenergy.com/contact**
