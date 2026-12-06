# KFE-111: Operating the Consumable Centrepost of a Compact Spherical-Tokamak Breeder

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.104.
DOI **10.5281/zenodo.24546959** (supersedes 10.5281/zenodo.22645931).
Authors: P. I. Ford and G. L. Kulcinski. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
The operations account for the **consumable centrepost** of **Hyperion**, the compact negative-triangularity spherical-tokamak
breeder. The centrepost is a demountable high-temperature-superconducting (REBCO) toroidal-field column that is swapped on a
schedule rather than designed to survive the plant lifetime. That architectural choice converts a hard material-lifetime problem
into an operations problem, and the operations problem decides whether the machine is viable. This record gives it a quantitative,
first-principles treatment along three coupled axes: how long a cartridge swap takes, how often it is required, and whether the
column fits the radial envelope the machine gives it. Each axis is posed as an explicit model, not a target: the swap outage as a
critical-path network, plant availability as a closed-form alternating-renewal law, and the radial build as a geometric
reconciliation coupled to the shield through the fast-fluence attenuation.

This is a **presentation and packaging** release of the public baseline, with minor corrections to wording and stated values. Every public number is held exactly to the frozen v1
deposit; nothing is re-derived, and no value is changed.

## The headline anchors (public canon)
- **The swap critical path, gate BR-SX-18.** The cartridge-swap outage is an activity-on-node critical path with a makespan of
  **T_o = 21.5 d**, of which the cold-mass thermal cycle (warm-to-demount plus re-cool) is **8.5 d**, **40%** of the outage and the
  single dominant, and most reducible, term. The re-cool leg is the longer of the two because refrigerator lift collapses toward
  the cold end.
- **The availability law, gate BR-SX-18.** Plant availability follows in closed form from alternating-renewal (renewal-reward)
  theory as **A_0 = c_0 L / (L + c_0 T_o)** in the baseline capacity factor c_0 = **0.69**, the cartridge neutron life L, and the
  outage T_o. With the frozen inputs this is **0.578** at the design point (L = 0.21 fpy) and **0.634** at the mid-current point
  (L = 0.46 fpy), a **+5.6-point** gain; with the merged-cadence credit, **0.586** and **0.643**, inside the independently computed
  frozen bands **0.582 to 0.590** and **0.638 to 0.648**. In-service availability A_up = A_0/c_0 is **0.838** and **0.919**.
- **The mid-current lever, gate BR-SX-18 / BR-SX-16.** The +5.6 points are attributed entirely to the doubling of cartridge life
  from **0.21** to **0.46** fpy, and the same move more than halves the number of lifetime swaps, from about **83** to about **40**
  over a 30-year life.
- **Why the swap governs, gate BR-SX-16.** The centrepost is **neutron-lifetime bound**, not stress-bound and not quench-bound. The
  self-field magnetic pressure is **113 MPa** at 16.84 T; the governing finite-element von Mises is **181 MPa**, carried against a
  **6x** margin to the roughly 1.1 GPa allowable; the adiabatic quench MIITs budget is multi-second and a fused precursor triggers
  about **34x** earlier than terminal voltage.
- **Fleet RAMI, gate BR-SX-18.** For the four-unit reference fleet, independent phasing gives K ~ Binomial(4, 1-A_up): all four up
  with probability **0.49** (design) and **0.71** (mid-current), expected offline count **0.65** and **0.32**. Deterministic
  staggering bounds the offline count at **K_max = 1**, guaranteeing a **three-of-four** online floor at both operating points.
- **The radial budget, gate BR-SXD-06.** The inboard build b = vessel/gap + **30 cm** tungsten-carbide shield + winding
  pack/structure sums to **0.74 m** against the R_0 - a = **0.72 m** envelope, an overrun of about **2 cm**. It cannot be closed by
  thinning the shield: with an effective fast-fluence attenuation length of **7.5 cm** (OpenMC points 9.84e24 at 0 cm, 1.768e23 at
  30 cm, 1.054e23 at 40 cm n/m2/fpy against the 3.9e22 limit), a 2 cm reduction cuts cartridge life from **0.221** to **0.169** fpy,
  a **24%** loss. Closure must come from winding/structure re-optimisation.
- **Design point, gate BR-SX-16.** P_fus 85.04 MW, Q 3.076, I_p 9.66 MA, B_0 8.0 T, centrepost 16.84 T, R_0 1.20 m, a 0.48 m,
  aspect ratio 2.5, delta -0.30, kappa 2.0. The breeder centrepost (16.84 T) is a distinct magnet from the burner-line tandem-mirror
  plug (26.49 T) and the two are never conflated.

## The honest findings
1. **The single open geometry item (gate BR-SXD-06).** The approximately 2 cm inboard-build overrun against the 0.72 m envelope is
   the one remaining item, closed by winding/structure re-optimisation or a modest geometry relief, with the structural (181 MPa,
   6x margin) and quench budgets already met at the 16.84 T operating field. It is a bounded build-thickness adjustment, not an open
   physics question.
2. **In-winding quench-precursor neutron-tolerance qualification (gate BR-SX-16).** Quench protection is not the binding timescale,
   but the neutron-tolerance qualification of the in-winding precursor sensor is a separate open item tracked in the centrepost
   magnet-integrity companion and is not on the operations critical path.

## Contents of this package
```
KFE-111_README.md             this file
KFE-111_CITATION.cff          machine-readable citation
KFE-111_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-111_RELATED.md            human-readable interlink index
KFE-111_PROVENANCE.md         codes, canon anchor, firewall, v1->v2 changelog
KFE-111_REPRODUCE.md          environment + step-by-step re-run
KFE-111_DATA_DICTIONARY.md    field definitions for every data file
KFE-111_NOTICE.md             copyright + rights + no-competing-interests
KFE-111_LICENSE               Apache-2.0 (code / scripts)
KFE-111_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-111_CONTACT.md            public contact -> /contact
KFE-111_MANIFEST.txt          file list (generated)
KFE-111_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-111_public_anchors.json
data/     KFE-111_canonical_anchors.csv - KFE-111_swap_path.csv - KFE-111_availability.csv - KFE-111_fleet.csv - KFE-111_shield.csv - KFE-111_radial.csv - KFE-111_gates.csv/.json
figures/  KFE-111_fig1_availability.{png,svg} - KFE-111_fig2_swap_path.{png,svg} - KFE-111_fig3_fleet.{png,svg} - KFE-111_figures_index.csv
scripts/  KFE-111_make_figures.py - KFE-111_verify_canon.py - KFE-111_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-111_make_figures.py        # regenerate all three figures from data/
python3 KFE-111_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property content, and no legal or review
meta. All numerical values are frozen public-canon anchors, each carrying its gate serial; the serials resolve in the Physics
De-Risking Register (KFE-001). The breeder is a neutron source with a tritium-breeding mission and makes no net-electricity claim;
Q and P_fus are fusion performance, never net power. Economics is reported separately and is not part of this deposit. The
neutron-transport and reliability Monte-Carlo stages ran on a GPU high-performance-computing campaign; the finite-element structural
and cooldown stages were evaluated on in-house verification nodes, with no hardware model or vendor named.

Contact: **https://www.kronosfusionenergy.com/contact**
