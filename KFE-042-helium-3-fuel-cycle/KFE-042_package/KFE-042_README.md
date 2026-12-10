# KFE-042: The D-3He Fuel Cycle Does Not Close Indigenously

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.35.
DOI **10.5281/zenodo.24546848** (supersedes 10.5281/zenodo.22645734).
Author: P. I. Ford. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
A first-principles mass balance of the helium-3 supply question for a deuterium-helium-3 (D-3He) burner. The appeal
of a D-3He burner is its low neutron yield: the primary channel releases no neutron, so the machine can recover its
output by direct energy conversion and be shielded lightly. The obstacle is the fuel, because helium-3 is
essentially absent from the terrestrial inventory. A recurring proposal is to close the loop indigenously, breed
surplus tritium in a companion breeder, bank it, let it decay to helium-3, and feed that to the burner. This record
tests that closure and reports the honest negative: the loop does not close at any realistic tritium-breeding ratio
(TBR). It then states the correct reading of the breeder's helium-3, a strategic co-product kept distinct from bulk
fuel.

This is a **presentation and packaging** release of the public baseline, with minor corrections to wording and stated values. Every public number is held exactly to the
frozen v1 deposit; nothing is re-derived, and no value is changed.

## The headline anchors (public canon)
- **The burner demand, gates ENV-A4-BU and BR-OUT-2/4.** The reference 4.30 GW-fusion burner carries
  **3868 MW** in the D-3He branch, with D-D and bred-tritium D-T branches summing to a total **4298.5 MW**. The gross
  helium-3 consumption rate is **1.315 x 10^21 s^-1** (**207.9 kg/fpy** at m = 3.016 u). Crediting an in-machine D-D
  reseed of **18.1%**, the net makeup demand is **170.2 kg/fpy**.
- **The breeder supply, gates BR-OUT-1 and BR-OUT-4.** Banking a unit's surplus tritium and harvesting its
  beta-minus decay yields, at equilibrium, a helium-3 rate equal to the surplus-tritium rate:
  **0.89 / 1.62 / 3.82 kg/yr** per unit across net **TBR 1.186 / 1.34 / 1.80**.
- **The closure ladder, gate BR-OUT-4.** The number of breeder units required to feed one burner by tritium decay is
  **192 / 105 / 45** breeders per burner across the TBR lever. The loop does not close indigenously at any admissible
  point; even at TBR 1.80 it is 45 to 1.
- **Why decay is slow, gate BR-OUT-4.** The **12.32 yr** half-life (decay constant 0.0563 yr^-1, mean life
  **17.77 yr**) makes the reservoir reach half of equilibrium only after **12.3 yr**, ninety percent after
  **40.9 yr**, ninety-nine percent after **81.9 yr**, and demands a standing tritium bank of **15.8 to 67.9 kg**
  per unit held purely as a decay stock.
- **The strategic co-product, gate BR-CX-16.** The breeder harvests **~0.154 kg/yr** of helium-3 in-vessel per unit
  (~41 g from the D-D branch, ~113 g from in-vessel tritium decay), a co-product at a few percent of the world's
  annual supply, of genuine value in national-security, cryogenic and quantum-sensing applications. It is not a bulk
  fuel stream, and it is not revenue.
- **Design points, gates BR-L1-A12 and KX-L1-A5-BU/ENV-A4-BU.** Breeder: I_p 9.66 MA, B_0 8.0 T, centrepost
  16.84 T, R_0 1.20 m, aspect ratio 2.5, delta -0.30, kappa 2.0, Q 3.076, P_fus 85.04 MW. Burner: Q_E 1.318
  (UQ mean 1.317 +/- 0.14), neutron fraction 5.44%, plug field 26.49 T. The centrepost and the plug are two distinct
  magnets and are never conflated.

## The honest findings
Two caveats are carried openly. First, the load-bearing caveat is the lunar-supply timeline: the approximately
**2038 to 2040** gate on burner-scale helium-3 is a program assumption drawn from the lunar-resource literature and
mission planning, not a result of the balance presented here. The balance establishes only that no indigenous,
terrestrial route closes the loop, leaving the lunar route as the residual supply and its schedule as an external
input. Second, the lunar-scale sizing (processing ~11.3 million tonnes of regolith and mining ~2.5 km^2 per
burner-year at a 15 wt-ppb grade) is a schematic estimate from cited regolith concentrations, not a Kronos result.
Neither caveat affects the sign or the order of magnitude of the closure ratio, which is set by the
two-order-of-magnitude gap between supply and demand.

## Contents of this package
```
KFE-042_README.md             this file
KFE-042_CITATION.cff          machine-readable citation
KFE-042_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-042_RELATED.md            human-readable interlink index
KFE-042_PROVENANCE.md         codes, canon anchor, firewall, v1->v2 changelog
KFE-042_REPRODUCE.md          environment + step-by-step re-run
KFE-042_DATA_DICTIONARY.md    field definitions for every data file
KFE-042_NOTICE.md             copyright + rights + no-competing-interests
KFE-042_LICENSE               Apache-2.0 (code / scripts)
KFE-042_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-042_CONTACT.md            public contact -> /contact
KFE-042_MANIFEST.txt          file list (generated)
KFE-042_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-042_public_anchors.json
data/     KFE-042_canonical_anchors.csv · KFE-042_closure.csv · KFE-042_supply_demand.csv · KFE-042_decay.csv · KFE-042_branch.csv · KFE-042_gates.csv/.json
figures/  KFE-042_fig1_closure_ladder.{png,svg} · KFE-042_fig2_supply_demand_gap.{png,svg} · KFE-042_fig3_decay_transient.{png,svg} · KFE-042_figures_index.csv
scripts/  KFE-042_make_figures.py · KFE-042_verify_canon.py · KFE-042_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-042_make_figures.py        # regenerate all three figures from data/
python3 KFE-042_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property content, and no
legal or review meta. All numerical values are frozen public-canon design-point anchors, each carrying its gate
serial; the serials resolve in the Physics De-Risking Register (KFE-001). Neither the breeder nor the burner is
presented as net-power; the breeder's helium-3 is a strategic co-product, not revenue, and decay-sourced supply is
not fleet fuel. Economics is reported separately and is not part of this deposit. The first-principles reaction-rate
and reservoir numerics ran on a GPU high-performance-computing campaign, with the reduced-order balance and ODE
layers cross-checked on an in-house verification node; no hardware model or vendor is named, and no compute-cost
information is part of this record.

Contact: **https://www.kronosfusionenergy.com/contact**
