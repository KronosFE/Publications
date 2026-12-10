# Provenance & validation, KFE-030

## Source of the numbers
Every value in this record is a **frozen public-canon anchor**, carried verbatim from the Kronos public freeze with
its gate serial attached. The record does not re-derive physics; it holds each anchor exactly and records the code
that produced it and the conditions that make it hold. Full precision is not claimed beyond the public canon
rounding (for example the resistive dissipation about 282 MW, the HTS refrigeration input about 55 MW to 1.3 GW by stage, the Carnot penalty
about 263 W per W, the quench hot-spot 63 K, the combined von Mises 245 MPa at a safety factor of 3.3).

## How the evidence was produced
Each gate names the code that produced it. The public code stack for the cold-mass thermal budget:

| Domain | Code | Role |
|--------|------|------|
| Neutron / photon transport | OpenMC | three-dimensional coupled neutron-gamma transport on CAD-faithful geometry; supplies the flux field and the kinetic-energy-release deposition for the centrepost nuclear heating |
| Thermal / EM / structural | finite-element thermal-EM-structural solver | conduction integral, self-field electromagnetic stress (QS-09), combined thermal-plus-EM von Mises (QS-11), and linear-elastic fracture-mechanics flaw tolerance (QS-16) on an unstructured tetrahedral mesh |
| Quench and dump circuit | coupled quench / dump-circuit ODE integration | adiabatic hot-spot (QS-03), normal-zone propagation (QS-02), and the sectioned-dump optimisation (QS-04) |
| Helium relief | homogeneous-equilibrium helium blowdown | channel pressurisation against a tabulated helium equation of state, sizing the relief passage (QS-07) |
| Refrigeration and parasitics | reduced-order model | staged-shield Carnot penalties and the parasitic-leak budget (conduction, radiation, leads, joints, AC) |
| Reduced-order design point | KRONOS_TOOLKIT (KODEX) | design-point anchor set |

The finite-element problems were solved on second-order tetrahedral elements with refinement in the joint interface
and the innermost winding, where the gradients are steepest; mesh convergence was declared when the peak von Mises
changed by less than 1% under a halving of the local element size. The quench ordinary differential equations were
integrated with an adaptive, error-controlled stiff integrator (absolute tolerance 1e-8 on the normalised
temperature), with the sectioned-dump count and time constant swept to the QS-04 optimum (six sections at 10 kV).
The Monte-Carlo heating map was run to a statistical relative error below the mesh-tally acceptance; the
temperature-stage split of the nuclear heating remains the queued three-dimensional item (BR-CX-23). Refrigeration
and parasitic evaluations are closed-form and were cross-checked against the register anchors. The first-principles
transport and finite-element work ran on a GPU high-performance-computing campaign; the reduced-order models were
cross-checked on an in-house verification node, so that no reduced result enters the design record without a
reference-code check. No hardware model or vendor is named.

## Validation standard
Two explicit verdict tiers, never conflated:
- **Closed-on-model**: the criterion holds on the frozen, independently reproduced cold-mass model and its
  first-principles channel estimates, with any method condition stated plainly (for example the parasitic channel
  values as first-principles engineering estimates within the register envelope, a condition and not a caveat).
- **Closed-demonstrated**: the named retirement experiment has measured the criterion on hardware.

A criterion is retired only by its named experiment, never by analysis alone. The cold-mass budget places Hyperion
within demonstrated high-field REBCO practice: the move from a resistive to a superconducting centrepost is the same
qualitative step taken by the ARC line to demountable REBCO magnets and by SPARC to a high-field REBCO core, and the
current-lead, staged-shield, and quench-protection methods rest on a mature cryogenic-engineering discipline. The
one open item is carried as an honest, binding statement: the centrepost nuclear heating at full three-dimensional
CAD-faithful fidelity and its temperature-stage split (gate BR-CX-23) is staged, dominates the envelope, and is
bounded by the about 5 MW register value within which the parasitic budget already closes.

## Firewall (public-safe by construction)
This package is the **public physics evidence set**. Redaction applied:
1. **Column-level.** Internal working annotations, compute-environment hardware detail, intellectual-property
   framing, and financials are dropped; only serial, machine, layer, domain, title, and verdict are published.
   Compute descriptions are kept qualitative ("a GPU high-performance-computing campaign"), with no hardware model
   or vendor named.
2. **Scope-level.** No net-electricity claim is made for the breeder; no supply-chain, blueprint, or roadmap
   content beyond the public canon timeline appears; economics is reported separately and is not part of this
   deposit. The cryogenic case is for the breeder centrepost at 16.84 T and is kept distinct from the burner plug
   coil at 26.49 T.

`scripts/KFE-030_verify_canon.py` asserts the public canon is present and the competing-interests line is exact.

## Changelog v1 -> v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract, banded-pill results
  scorecard, dark/light, print-clean, table of contents, page-per-section PDF.
- **Live data:** the frozen anchors, the conductor-choice budget, the staged refrigeration penalties and the
  cryogenic-structural stress are shipped as CSV/JSON and rendered as inline figures regenerated from data.
- **Interlinking:** DataCite `relatedIdentifiers` to the REBCO basis, the consumable centrepost, the
  vessel-mechanics paper, the register, and the breeder platform; a human-readable `KFE-030_RELATED.md`.
- **KODEX married in:** code family linked at github.com/KronosFE/kronos-ml with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal, and
  a canon verifier.
