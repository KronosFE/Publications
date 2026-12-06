# Provenance & validation, KFE-069

## Source of the numbers
Every value in this record is a **frozen public-canon anchor**, carried verbatim from the Kronos public freeze with its
gate serial attached. The record does not re-derive physics; it holds each anchor exactly and records the code that
produced it and the conditions that make it hold. Full precision is not claimed beyond the public canon rounding (for
example the neutron power P_n 233.95 MW and neutron fraction 5.44 percent; the wall loading 0.098 MW/m2; the triton
burnup fraction f_burn 0.263; the self-consistent electron temperature T_e 89.72 keV; the shield thickness 2.80 m and
the mobile tritium inventory 3.6 g). The derived quantities of the paper close on these anchors to the digit: the wall
loading returns 0.0984 MW/m2, the master law returns 234.1 MW at f_burn 0.263, the burn-lean penalty returns 4.10
percent, the lever returns 14.6 to 1, and the mobile-tritium model returns 3.65 g.

## How the evidence was produced
Each gate names the code that produced it. The public code stack for the neutron-lean siting case:

| Domain | Code | Role |
|--------|------|------|
| Mirror power-balance and radiation transport | KRONOS_TOOLKIT mirror solver (solve_mirror) | integrates the 0-D power balance with the Pastukhov ambipolar closure and three synchrotron models; locates the maximum-Q_E mode, returning T_e 89.72 keV, phi_i 248.75 keV and the frozen anchors (KX-L1-A3-BU) |
| Fusion reactivities | Bosch-Hale parametrisation | Maxwellian-averaged reactivities on which the neutron split (master law) and the triton kinetics (burnup fraction) are evaluated |
| Monte-Carlo neutron and photon transport | OpenMC with ENDF/B-VIII.0 | history-based transport for the deep-penetration dose problem, with weight-window variance reduction for the rare-event deep-shield tally; the basis for the 3-D activation and dose maps (BV-08, AG-CX-15) |
| Point-kernel dose and inventory | point-kernel dose model and residence-time inventory | buildup-corrected point kernel for the sited dose (MV-CX-28) and a well-mixed-buffer mobile-tritium model (MV-CX-29); lightweight analytic reductions the Monte-Carlo runs confirm |

The heavy neutron-transport, radiation-transport and shielding solves ran on a GPU high-performance-computing campaign;
the point-kernel and residence-time reductions are cheap enough to run inside a design sweep and are the basis-level
tools that the Monte-Carlo runs confirm. No hardware model or vendor is named.

## Validation standard
Two explicit verdict tiers, never conflated:
- **Closed-on-model**: the criterion holds on the frozen, independently reproduced solves, with any method condition
  stated plainly (for example the 0-D nature of the power balance, the point-kernel reduction of the dose problem, the
  Boltzmann-ambipolar closure standing in for the fully kinetic plug).
- **Closed-demonstrated**: the named confirming test has measured the criterion on the actual housing geometry.

The neutron budget, the operating point, the burn-lean lever, the point-kernel shield and the mobile-tritium source
term are closed-on-model by the verified evaluator and reproduce the registered anchors byte-for-byte across
independent re-runs. The housing-specific, geometry-resolved dose and activation maps are carried as the open confirming
item (see the honest gate).

## The honest gate
1. **The housing-specific dose maps are point-kernel basis, not yet converged 3-D transport.** The dose and shield
   numbers fold the buildup factor into an effective attenuation coefficient; this is a sound basis for the source term
   and the shield scaling, but it does not resolve the capture-gamma field, duct and penetration streaming, or skyshine
   for a specific housing geometry. The converged three-dimensional Monte-Carlo runs (BV-08 activation and dose outside
   the 1 to 3 m shield; AG-CX-15 defense-housing dose) are set up on the identical source term but are not yet run to
   statistical convergence; until they close, the housing-specific dose maps are provisional. The neutron budget itself,
   tied to the frozen operating point, is not subject to this gate.
2. **The shield saving is only logarithmic in source strength.** Because attenuation is exponential, the 14.7x leaner
   source buys only about 26 cm of concrete; the analysis deliberately does not claim shield thickness as the advantage.
   The advantage is the low absolute wall loading (0.098 MW/m2) and the small mobile inventory (3.6 g), both genuine and
   large.

## Firewall (public-safe by construction)
This package is the **public physics evidence set**. Redaction applied:
1. **Column-level.** Internal working annotations, compute-environment hardware detail, intellectual-property framing,
   and financials are dropped; only serial, domain, title, and verdict are published. Compute descriptions are kept
   qualitative ("a GPU high-performance-computing campaign"), with no hardware model or vendor named and no compute-cost
   information.
2. **Scope-level.** The burner (Aegis and MetroVolt) is the power machine; the breeder (Hyperion) is a separate machine
   with a fuel mission and makes no net-electricity claim. The fuel cycle is described as neutron-lean, not neutron-free:
   the residual budget is the whole subject of the record. No supply-chain, blueprint, or roadmap content beyond the
   public canon appears; economics is reported separately and is not part of this deposit.

`scripts/KFE-069_verify_canon.py` asserts the public canon is present and the competing-interests line is exact.

## Changelog v1 -> v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract, banded-pill results
  scorecard, dark/light, print-clean, table of contents, page-per-section PDF.
- **Live data:** the neutron budget, the master law, the shield curve and the mobile-tritium source term are shipped as
  CSV/JSON and rendered as inline figures regenerated from data.
- **Interlinking:** DataCite `relatedIdentifiers` to the register, the two housings (Aegis and MetroVolt), the
  advanced-fuel scorecard, the helium-3 fuel cycle, the plug-physics and synchrotron companions, the recirculation
  closure, and the breeder-side safety and licensing papers; a human-readable `KFE-069_RELATED.md`.
- **KODEX married in:** code family linked at github.com/KronosFE/kronos-ml with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal, and a
  canon verifier.
- **Byline:** resolved to the authoritative authors of the deposit record (P. I. Ford and G. L. Kulcinski).
