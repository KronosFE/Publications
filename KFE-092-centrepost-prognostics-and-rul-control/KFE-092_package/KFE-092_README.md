# KFE-092: Prognostics and Remaining-Useful-Life Estimation for the Consumable Centrepost

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.85.
DOI **10.5281/zenodo.24546927** (supersedes 10.5281/zenodo.22645788).
Authors: P. I. Ford, R. J. Weggel, C. F. Weggel. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
A prognostics-and-health-management account for the consumable inboard centrepost of **Hyperion**, the compact
negative-triangularity spherical-tokamak breeder. The centrepost carries the toroidal-field winding at the machine's highest
field and sits closest to the 14 MeV source with the least room for shielding, so behind a practical inboard shield the
fast-neutron fluence degrades its no-insulation REBCO conductor to a service life of a fraction of a full-power year. The
centrepost is therefore engineered as a scheduled consumable cartridge, and the operational question is **when** to swap it. This
record formalises that replacement decision as a prognostics problem: a transport-anchored physics fluence channel, a Bayesian
particle-filter fusion with a damage-correlated in-situ observable, and an out-of-distribution backstop that abstains to the
conservative physics bound whenever the live signals leave calibrated support. The framework collapses a life estimate spanning
more than three orders of magnitude into a live, confidence-bounded schedule.

This is a **presentation and packaging** release of the public baseline, with minor corrections to wording and stated values. Every public number is held exactly to the frozen v1
deposit; nothing is re-derived, and no value is changed. It is a methods contribution, distinct from the centrepost's
structural-integrity, quench-detection and swap-logistics cases in the Kronos series.

## The headline anchors (public canon)
- **The resolved design life, gate BR-L1-A13b.** Behind a **45 cm** tungsten-carbide inboard shield the fast-neutron fluence
  rate at the conductor is about **1.7e23 m^-2 fpy^-1** and the resolved service life is **0.58 fpy** (register MEASURED). A bare
  centrepost sees **2.9e25 m^-2 fpy^-1** (life 0.003 fpy, inadmissible); a 30 cm shield gives **1.768e23** (life 0.221 fpy,
  transport CI 0.195 to 0.253).
- **The end-of-life criterion, gate BR-SX-04.** The conductor break-even fast fluence is **5.64e22 m^-2** for the un-doped REBCO
  tape and **3.82e22 m^-2** for the artificial-pinning-centre tape; the un-doped-tape rule the campaign recommends buys about a
  **1.48x** larger fluence budget. It is a measured conductor property, not a free parameter.
- **The displacement channel is not what binds, gate BR-SX-12.** At the shielded centrepost the displacement rate is only
  **0.0093 to 0.0104 dpa/fpy**, far from any structural limit, so the fluence-to-critical-current degradation binds, not dpa.
- **The recovery lever, gate KX-L1-A21 / BR-SX-16.** Across the admissible current window **8.779 to 9.656 MA** (lower MHD-set at
  q95 = 3.3; upper at the **18.85 dpa/fpy** ceiling), running mid-current roughly doubles the life (**0.46 fpy** against
  **0.21 fpy**) at the cost of fusion power (**70.28 MW** against **85.04 MW**).
- **The cadence and availability, gate BR-SX-18.** The remaining-useful-life posterior drives a cartridge-swap cadence of order
  **five** swaps per full-power year, with a 21.5-day critical-path swap outage; the N+1 availability tiers sit at coil life
  **>= 0.41 fpy** (Tier III) and **>= 0.78 fpy** (Tier IV).
- **The non-binding channels, gates BR-SX-13 / QS-10.** The peak von Mises stress is **181 MPa** on the plug-relevant 26.49 T
  finite-element basis (a 6x margin) and the winding-pack operating strain is **-0.15 pct** on the reversible critical-current
  plateau (3.3x margin). The breeder centrepost (16.84 T) and the separate D-helium-3 burner plug coil (26.49 T) are distinct
  devices and are never conflated.
- **Design point, gate BR-L1-A13b.** P_fus 85.04 MW, Q 3.076, I_p 9.66 MA, B_0 8.0 T, breeder centrepost peak field 16.84 T,
  R_0 1.20 m, aspect ratio 2.5, delta -0.30, kappa 2.0.

## The architecture
A **physics channel** integrates the transport-anchored fast fluence into a Miner cumulative-damage variable against the measured
break-even fluence; a **multi-fidelity neural-operator surrogate** runs it at control latency. A **particle filter** fuses it with
a damage-correlated in-situ observable into a remaining-useful-life posterior with a credible interval. An **out-of-distribution
backstop** gates the data channel by a Mahalanobis regime score (SH-040) and a distribution-free conformal wrapper (SH-073), and
**abstains to the conservative physics bound** out of distribution, a runtime-assurance switch to a certified baseline in the
Simplex sense. A **scheduling-and-authority layer** maps the posterior to the swap cadence and duty schedule, writes every served
estimate and abstention to an append-only, hash-chained provenance ledger under a goal-structured assurance case, and federates
the degradation prior across the four-unit breeder fleet without centralising raw telemetry.

## The honest open items
1. **In-winding observable neutron tolerance (gates BR-SX-14, BR-SXD-05).** The leading in-situ observable, an in-winding diamond
   sensor, carries an open neutron-tolerance item: its required in-service fluence tolerance is about **39x** above the
   demonstrated diamond-sensor state of the art. The framework is designed so the protective function survives it: on a degraded
   observable the Mahalanobis gate flags the loss of support and the estimator falls back to the conservative physics bound.
2. **Winding-plus-shield radial budget (gate BR-SXD-06).** A roughly 2 cm radial-budget overrun against the inboard envelope
   bounds how much shield, and therefore how much life, is available to the physics channel; a geometry item carried in the
   swap-logistics companion.
3. **Model-form demonstration.** The estimator stays inside the alpha = 0.20 accuracy cone and converges to the true RUL toward
   end of life on a synthetic run; the data-channel fidelity, the out-of-distribution threshold, and the conformal calibration set
   are design targets to be validated on a coil-prototype hardware-in-the-loop bench before the estimator earns runtime authority.

## Contents of this package
```
KFE-092_README.md             this file
KFE-092_CITATION.cff          machine-readable citation (3 authors)
KFE-092_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-092_RELATED.md            human-readable interlink index
KFE-092_PROVENANCE.md         codes, canon anchor, firewall, v1->v2 changelog
KFE-092_REPRODUCE.md          environment + step-by-step re-run
KFE-092_DATA_DICTIONARY.md    field definitions for every data file
KFE-092_NOTICE.md             copyright + rights + no-competing-interests
KFE-092_LICENSE               Apache-2.0 (code / scripts)
KFE-092_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-092_CONTACT.md            public contact -> /contact
KFE-092_MANIFEST.txt          file list (generated)
KFE-092_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-092_public_anchors.json
data/     KFE-092_canonical_anchors.csv - KFE-092_fluence_shield_life.csv - KFE-092_life_bases.csv - KFE-092_current_window.csv - KFE-092_conductor_breakeven.csv - KFE-092_gates.csv/.json
figures/  KFE-092_fig1_fluence_shield_life.{png,svg} - KFE-092_fig2_life_spread.{png,svg} - KFE-092_fig3_ood_backstop.{png,svg} - KFE-092_fig4_current_life.{png,svg} - KFE-092_figures_index.csv
scripts/  KFE-092_make_figures.py - KFE-092_verify_canon.py - KFE-092_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-092_make_figures.py        # regenerate all four figures from data/
python3 KFE-092_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property content, and no legal or review
meta. All numerical values are frozen public-canon design-point anchors, each carrying its gate serial; the serials resolve in the
Physics De-Risking Register (KFE-001). The breeder is a strategic neutron source for tritium breeding, helium-3 co-production and
medical-isotope manufacture: it makes no net-electricity claim, and economics is reported separately and is not part of this
deposit. The transport, materials and training stages ran on a GPU high-performance-computing campaign; the real-time estimator
runs on an in-house edge and verification node, with no hardware model or vendor named.

Contact: **https://www.kronosfusionenergy.com/contact**
