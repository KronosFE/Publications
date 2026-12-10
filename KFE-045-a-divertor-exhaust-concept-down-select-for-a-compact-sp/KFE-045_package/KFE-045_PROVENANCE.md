# Provenance & validation, KFE-045

## Source of the numbers
Every value in this record is a **frozen public-canon anchor**, carried verbatim from the Kronos public freeze with
its gate serial attached. The record does not re-derive physics; it holds each anchor exactly and records the code
that produced it and the conditions that make it hold. Full precision is not claimed beyond the public canon
rounding (for example the unmitigated attached target 1370 MW/m2, the Super-X target 171 MW/m2, the stacked
Monte-Carlo closure 95% at 0.5% argon, and the real-CAD interface temperature 278 degC against the 350 degC limit).

## How the evidence was produced
Each gate names the code that produced it. The public code stack for the divertor-exhaust down-select is a
verification ladder of complementary solvers, each carrying a fidelity tier and cross-checked against its neighbours:

| Domain | Code | Role |
|--------|------|------|
| Upstream boundary | reduced two-point + Eich | the common upstream condition (lambda_q 0.21 mm, q_parallel 27.4 GW/m2) and the attached-target ladder (1370 MW/m2); the full-throat check gives 1401 MW/m2, about 1% agreement with the HX-14 anchor |
| Equilibria | FreeGS (free-boundary Grad-Shafranov) | the single- and double-null equilibria and the 1.8-fold power split (BR-CX-02) |
| 1-D SOL transport | SD1D/Hermes-3 (BOUT++) | field-aligned density, momentum and electron/ion pressures with ionization, recombination, charge-exchange friction and impurity radiation; detachment onset by the rollover of the target ion current |
| 2-D slab SOL | UEDGE | the two-dimensional slab detachment scan (target temperatures 14.4 / 5.3 / 1.05 eV; compression about 31, BR-L2-A21) |
| Neutrals | EIRENE-class | recycling, impurity source and opacity (HX-15) |
| Impurity radiation | Lengyel / ADAS | the seed fraction for a target radiated fraction (about 0.8% nitrogen at 94% radiated; argon near 0.5%) |
| Stacked closure | Monte-Carlo sampler (N = 4000) | the stacked-lever closure probability 0 / 52 / 95% at the 0.5% argon budget (BR-SX-09) |
| Liquid metal | flowing-film thermofluids | the vapor-box handled-flux limit (2.8 / 4.9 / 6.7 MW/m2 at 2 / 5 / 10 m/s; cap 0.16 MW/m2, HX-16) |
| Real CAD | divertor thermofluid CFD | detachment necessity and sufficiency on the as-drawn cassette (278 degC interface, P3-CFD-02) |
| 2-D arbiter | SOLPS-ITER 3.2.1a | the full-fidelity two-dimensional arbiter, compiled and configured on the frozen breeder equilibrium (config-22021), in build |
| Reduced-order design point | KRONOS_TOOLKIT (KODEX) | design-point anchor set |

The solves are scored against one common upstream condition taken from the frozen breeder design point (Q 3.076,
P_fus 85.04 MW, delta -0.30, I_p 9.66 MA, centrepost 16.84 T). The detachment picture is checked across three
independent methods: a reduced two-point and 1-D SD1D solve, a 2-D UEDGE scan, and a Lengyel arbiter, all of which
place the detachment onset below a 1% seed. At the full 27.4 GW/m2 throat the implicit 1-D solve was stiff and did
not converge, so it was run at a 5 GW/m2 ITER-class throat (full detachment at 1.9 eV); the full throat was carried
by a purpose-written reduced two-point solver (1401 MW/m2 attached) and the Lengyel arbiter, and the cross-method
agreement, not any single point, is the load-bearing result. All runs use the frozen design point and a fixed random
seed (20260726). The heavy first-principles and Monte-Carlo work (the 1-D and 2-D edge solves, the neutral transport
and the N = 4000 detachment sampler) ran on a GPU high-performance-computing campaign; the reduced two-point, Eich,
Lengyel and free-boundary arbiters ran alongside on an in-house high-performance node so the fast analytic arbiters
never contend with the fleet. No cost figures are reported anywhere, and no hardware model or vendor is named.

## Validation standard
Two explicit verdict tiers, never conflated:
- **Closed-on-model**: the criterion holds on the frozen, independently reproduced edge and thermofluid model, with
  any method condition stated plainly (for example the 5 GW/m2 throat at which the stiff 1-D solve converges, a
  condition and not a caveat; the two-dimensional slab geometry of the UEDGE scan).
- **Closed-demonstrated**: the named retirement experiment has measured the criterion on hardware.

A criterion is retired only by its named experiment, never by analysis alone. The one open item is carried as an
honest, binding statement: the confirming two-dimensional SOLPS-ITER solve on the breeder equilibrium is compiled and
meshed but grid-topology-blocked (BR-L2-A11b-s3), and the X-point-target arbiter is a second queued two-dimensional
item (BR-CX-24); neither gates the selection, which is backed by three-method detachment agreement, a real-CAD
thermofluid model and an independent radiation-free liquid-metal closure.

## Firewall (public-safe by construction)
This package is the **public physics evidence set**. Redaction applied:
1. **Column-level.** Internal working annotations, compute-environment hardware detail, intellectual-property
   framing, and financials are dropped; only serial, machine, layer, domain, title, and verdict are published.
   Compute descriptions are kept qualitative ("a GPU high-performance-computing campaign"), with no hardware model
   or vendor named.
2. **Scope-level.** No net-electricity claim is made for the breeder; no supply-chain, blueprint, or roadmap content
   beyond the public canon timeline appears; economics is reported separately and is not part of this deposit. The
   breeder is kept distinct from the D-3He tandem-mirror burner, which is a separate machine in a separate fuel cycle
   and is named by function throughout.

`scripts/KFE-045_verify_canon.py` asserts the public canon is present and the competing-interests line is exact.

## Changelog v1 -> v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract, banded-pill results
  scorecard, dark/light, print-clean, table of contents, page-per-section PDF.
- **Live data:** the frozen anchors, the peak-heat-flux ladder, the lever cascade and Monte-Carlo closure, and the
  flowing-lithium film and real-CAD margin are shipped as CSV/JSON and rendered as inline figures regenerated from
  data.
- **Interlinking:** DataCite `relatedIdentifiers` to the register, the breeder platform, the negative-triangularity
  edge boundary, the stacked detachment portfolio, the flowing-lithium vapor-box divertor, and the blanket and
  divertor thermal-hydraulics; a human-readable `KFE-045_RELATED.md`.
- **KODEX married in:** code family linked at github.com/KronosFE/kronos-ml with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal, and
  a canon verifier.
