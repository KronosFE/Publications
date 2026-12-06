# KFE-051: Blanket and Divertor Thermal-Hydraulics for a Compact Spherical-Tokamak Breeder

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.44.
DOI **10.5281/zenodo.24546860** (supersedes 10.5281/zenodo.22645836).
Author: P. I. Ford. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
The coupled blanket-and-divertor thermal-hydraulic case for **Hyperion**, the compact negative-triangularity
spherical-tokamak breeder. A compact machine concentrates its fusion power into a small volume, and the heat it
makes must leave through the same small surfaces, so whether the machine is buildable is decided at the heat
path, not at the plasma. This record closes that path end to end as a methods problem: it writes the governing
equations of each stage, reports the closed coolant balance, the first-wall peak-temperature margins, the
divertor mitigation cascade, the flowing-lithium alternative and the walk-away transient as figures and tables
traced serial by serial to the register, and names the one two-dimensional confirmation that remains.

This is a **presentation and packaging** release of the public baseline, with minor corrections to wording and stated values. Every public number is held exactly
to the frozen v1 deposit; nothing is re-derived, and no value is changed.

## The headline anchors (public canon)
- **Closed coolant balance, gate BR-L1-A9.** The helium-cooled blanket recovers a recoverable thermal power
  P_th = **95.2 MW** (nuclear heating 74.6 MW + alpha 17.0 MW + recovered radiation 3.6 MW), an energy
  multiplication M_E = P_th/P_fus = **1.119** over the 85.04 MW fusion power. A helium flow of **91.7 kg/s**
  across a **200 K** rise (c_p = 5193 J/kg/K) removes it exactly: mdot cp dT = **95.2 MW**, closing to the first
  digit. The three coolant loops draw **5.8 MW** of pumping, 5.2% of P_th (serial BV-06).
- **First-wall peak-temperature margins, gate BR-SX-15.** The helium/HCPB first wall reaches **712 C** at the
  as-configured depth, at the edge of the material envelope; because the convective film drop grows linearly
  with coolant-channel depth, holding the channel to **<= 6 mm** keeps the peak below the **710 C** limit. A
  self-cooled-lithium variant runs cooler at **516 C** (+34 C margin) in the RAFM structure.
- **Parallel exhaust and the two-point model, gate HX-14.** The conservative Eich heat-flux width lambda_q =
  **0.21 mm** at 9.66 MA drives a parallel heat flux q_par = **27.4 GW/m2**, giving an unmitigated attached
  target load of **1370 MW/m2** (single null) and **171 MW/m2** (Super-X, f_x = 8), far above the ~10 MW/m2
  engineering limit. The conventional leg needs a **99.3%** radiated fraction to reach the limit, the Super-X
  leg reaches it at **94.2%**, inside the detachment window opening near 91% (serial HX-14b).
- **The divertor mitigation cascade, gate BR-L2-A11-SUM.** Stacking independent levers walks the required argon seed from **6.4%** (conventional single null) through about **2.5%** (Super-X), about **1.0%** (double null) and about **0.5%** (snowflake), holding the target load at or below 10 MW/m2 with a full-power cassette at f_div = 1.0. A
  one-dimensional UEDGE scan (serial BR-L2-A21) resolves the target temperature through **14.4 to 5.3 to 1.05
  eV**, crossing the ~5 eV detachment threshold (compression n_t/n_u about 31 against a 1-D arbiter about 27).
- **Second closing path, gate HX-16.** A flowing-lithium vapor-box divertor accepts a handled surface flux of
  **2.8 / 4.9 / 6.7 MW/m2** at film velocities of 2 / 5 / 10 m/s, the same few-MW/m2 class as the detached target load,
  with in-loop tritium extraction as a co-benefit.
- **The walk-away decay heat, gate BR-L1-A9.** On loss of all active cooling the decay heat falls from
  **0.95 MW** at 1 s, about 1% of P_th, to **95 kW** at one day along P_d(t) = 0.95 (t/1s)^-0.203 MW; passive
  rejection holds structural temperatures at or below **710 C** with no operator action.

## The honest finding
The decisive test is a two-dimensional edge-transport-and-neutral calculation of the detachment operating
point (SOLPS-ITER, B2.5-EIRENE). That calculation was blocked by a grid-topology issue in the Carre2 chain
(serial BR-L2-A11b-s3), so the detachment point is anchored meanwhile by the one-dimensional UEDGE scan
(BR-L2-A21), the SD1D/BOUT++ cross-check (HX-14b), and the stacked-lever portfolio (BR-L2-A11-SUM). Completing
the two-dimensional arbiter on the same built toolchain is the confirming calculation and is in progress; it
does not change the closed coolant balance or the walk-away result, both of which are independently anchored,
and **no two-dimensional detachment number is credited** until it lands.

## Contents of this package
```
KFE-051_README.md             this file
KFE-051_CITATION.cff          machine-readable citation
KFE-051_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-051_RELATED.md            human-readable interlink index
KFE-051_PROVENANCE.md         codes, canon anchor, firewall, v1->v2 changelog
KFE-051_REPRODUCE.md          environment + step-by-step re-run
KFE-051_DATA_DICTIONARY.md    field definitions for every data file
KFE-051_NOTICE.md             copyright + rights + no-competing-interests
KFE-051_LICENSE               Apache-2.0 (code / scripts)
KFE-051_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-051_CONTACT.md            public contact -> /contact
KFE-051_MANIFEST.txt          file list (generated)
KFE-051_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-051_public_anchors.json
data/     KFE-051_canonical_anchors.csv - KFE-051_power_balance.csv - KFE-051_cascade.csv - KFE-051_decay_heat.csv - KFE-051_firstwall.csv - KFE-051_solver_chain.csv - KFE-051_gates.csv/.json
figures/  KFE-051_fig1_power_balance.{png,svg} - KFE-051_fig2_cascade.{png,svg} - KFE-051_fig3_decay_heat.{png,svg} - KFE-051_figures_index.csv
scripts/  KFE-051_make_figures.py - KFE-051_verify_canon.py - KFE-051_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-051_make_figures.py        # regenerate the three figures from data/
python3 KFE-051_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property content, and
no legal or review meta. All numerical values are frozen public-canon design-point anchors, each carrying its
gate serial; the serials resolve in the Physics De-Risking Register (KFE-001). The breeder makes no
net-electricity claim, and economics is reported separately and is not part of this deposit. The
computationally dominant Monte-Carlo transport and the edge-code sweeps ran on a GPU high-performance-computing
campaign; the one-dimensional network, two-point and Lengyel engines ran on commodity CPU.

Contact: **https://www.kronosfusionenergy.com/contact**
