# Provenance & validation, KFE-041

## Source of the numbers
Every value in this record is a **frozen public-canon anchor**, carried verbatim from the Kronos public freeze with
its gate serial attached. The record does not re-derive physics; it holds each anchor exactly and records the code
that produced it and the conditions that make it hold. Full precision is not claimed beyond the public canon
rounding (for example the operating-gradient permeation flux 5.16 x 10^14 T m^-2 s^-1, the isothermal flux
6.00 x 10^14, the two-layer series-resistance ratio R_p = 0.999997, the retained inventory 8.8 ug/m^2 to
0.42 mg/m^2, and the breakthrough range 30 to 190 s).

## How the evidence was produced
Each gate names the code that produced it. The public code stack for the in-vessel tritium budget and the
accountancy twin:

| Domain | Code | Role |
|--------|------|------|
| Hydrogen transport | FESTIM on the FEniCS platform | finite-element solution of the McNabb-Foster diffusion-trapping system on the two-layer first-wall stack, with a conservative Sieverts chemical-potential interface; continuous Lagrange (P1) elements on 573 graded nodes; backward-Euler time integration with Newton iteration for the trapping coupling; steady-state solve for the reported budget |
| Material properties | h-transport-materials database | Frauenfelder tungsten diffusivity and solubility with Ogorodnikova-class intrinsic traps; Montupet-Leblond permeation and trapping data for Eurofer97 |
| Verification | analytic two-layer series-resistance solution | the exact steady limit the TMAP verification-and-validation suite uses as its own reference; the code-to-analytic flux ratio is 1.000000 to seven significant figures |
| Cross-code (open) | TMAP8 | a dedicated code-to-code cross-check of the permeation loss; scoped but the local build was incomplete, so recorded as an open cross-code item |
| Neutron source and net TBR | OpenMC with a DAGMC direct-CAD pipeline on ENDF/B-VIII.0 | the 14 MeV source and net blanket TBR that enter the upstream terms of the plant balance |
| Activation inventory | ALARA, PyNE, pypact | breeder-zone activation inventory (BR-L2-A23) behind the product-versus-holdup separation and the corrosion and waste-classification monitors |
| Accountancy filter | Kalman / observer recursion | state estimation over the plant tritium balance; the two unmeasured transport terms are supplied by the FESTIM budget |
| Reduced-order design point | KRONOS_TOOLKIT (KODEX) | design-point anchor set |

The FESTIM solve is of the real first-wall stack, 0.5 mm tungsten armour facing the plasma on 2 mm Eurofer97-class
steel. The transport properties used are literature values: tungsten uses Frauenfelder diffusivity and solubility
(solubility extrapolated below its fit range, standard practice) with Ogorodnikova-class intrinsic traps
(0.87 eV and 1.00 eV); Eurofer97 uses the Montupet-Leblond permeation and trapping data, whose fit range spans the
wall temperature. No neutron-damage traps are included, which makes the retained inventory a lower bound (see the
honest gate below). The campaign ran the nominal operating gradient (800 to 600 K across the stack), the isothermal
600 / 700 / 800 K cases, and a wall-load sweep, as a parameter batch, with the analytic verification evaluated
alongside each solve. The first-principles transport and activation ran on a GPU high-performance-computing
campaign; the reduced-order fuel-cycle integrations and the analytic self-sufficiency and fleet reductions ran on an
in-house verification node, so that no reduced result enters the design record without a reference-code check. No
hardware model or vendor is named.

## Validation standard
Two explicit verdict tiers, never conflated:
- **Closed-on-model**: the criterion holds on the frozen, independently reproduced transport solve, with any method
  condition stated plainly (for example the diffusion-limited steady regime, the one-dimensional two-layer stack,
  the omission of neutron-damage traps).
- **Closed-demonstrated**: the named retirement test has measured the criterion on hardware.

The permeation loss is established as exact within the model by the analytic two-layer series-resistance
reproduction (R_p = 0.999997); the retained inventory is a resolved function of a measured quantity (wall
temperature). The accountancy twin modules (BR-034 real-time accountancy, BR-081 in-vessel inventory estimator,
BR-084 and BR-085 corrosion and waste-classification monitors) are carried as pre-registered targets, each gated to
close to safeguards tolerance before it is granted authority. The two open items are stated as honest, binding
statements rather than solved numbers.

## The honest gates
1. **Retained inventory is a lower bound.** The FESTIM solve omits neutron-damage traps. Irradiation-induced traps
   in tungsten can raise the retained inventory by one to two orders of magnitude as displacement damage
   accumulates; the twin accommodates this by carrying a damage-dependent trap population that grows with fluence,
   so the inventory estimate is conservative until the damage-trap term is folded in. The steady permeation loss is
   unaffected, because traps delay the flux but do not change its steady value, so the loss term and the
   self-sufficiency bookkeeping stand as computed while only the inventory estimate carries the damage-trap
   conservatism.
2. **Independent verification is analytic, not a second code.** The loss term is verified against the exact analytic
   two-layer series-resistance solution. A dedicated TMAP8 code-to-code cross-check is scoped but the local build was
   incomplete, so it is recorded as an open cross-code item rather than claimed as a completed second-code run.

## Firewall (public-safe by construction)
This package is the **public physics evidence set**. Redaction applied:
1. **Column-level.** Internal working annotations, compute-environment hardware detail, intellectual-property
   framing, and financials are dropped; only serial, machine, layer, domain, title, and verdict are published.
   Compute descriptions are kept qualitative ("a GPU high-performance-computing campaign"), with no hardware model
   or vendor named and no compute-cost information.
2. **Scope-level.** No net-electricity claim is made for the breeder; no supply-chain, blueprint, or roadmap content
   beyond the public canon timeline appears; economics is reported separately and is not part of this deposit. The
   breeder tritium case is kept distinct from the D-3He tandem-mirror burner, which is a separate machine in a
   separate fuel cycle.

`scripts/KFE-041_verify_canon.py` asserts the public canon is present and the competing-interests line is exact.

## Changelog v1 -> v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract, banded-pill results
  scorecard, dark/light, print-clean, table of contents, page-per-section PDF.
- **Live data:** the frozen anchors, the permeation budget, the retained-inventory and breakthrough data, and the
  product-versus-holdup ledger are shipped as CSV/JSON and rendered as inline figures regenerated from data.
- **Interlinking:** DataCite `relatedIdentifiers` to the register, the breeder platform, the breeding lever, the
  breeding ladder, the permeation-barrier coatings, the four-coupled-twins control architecture, the activation and
  decommissioning paper, and the environmental and safety case; a human-readable `KFE-041_RELATED.md`.
- **KODEX married in:** code family linked at github.com/KronosFE/kronos-ml with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal, and
  a canon verifier.
