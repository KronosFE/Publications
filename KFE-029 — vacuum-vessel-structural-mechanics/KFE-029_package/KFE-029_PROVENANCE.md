# Provenance & validation, KFE-029

## Source of the numbers
Every value in this record is a **frozen public-canon anchor**, carried verbatim from the Kronos public freeze with
its gate serial attached. The record does not re-derive physics; it holds each anchor exactly and records the code
that produced it and the conditions that make it hold. Full precision is not claimed beyond the public canon
rounding (for example the magnetic pressure 113 MPa, the von Mises 84 MPa, the combined transient 245 MPa, the
real-CAD jacket 579 MPa, the conductor hoop strain 0.151%, the halo envelope 23 MN, the critical flaw 333 mm, the
plug-coil stress ratio 0.66).

## How the evidence was produced
Each gate names the code that produced it. The public code stack for the structural-mechanics study:

| Domain | Code | Role |
|--------|------|------|
| Real-CAD structural FEA | CalculiX (ccx) | steady and transient structural solve on the real centrepost CAD with a graded per-turn preload (P3-FEA-01) |
| Conductor-scale mechanics | SfePy | thick-wall REBCO-pack strain redistribution under the engineered precompression winding (SC-BR-4) |
| Analytic magnet-mechanics | NumPy thick-wall envelope | closed-form Lame envelope that cross-checks the finite-element anchors (HX-11) |
| Thermomechanical transient | quench-and-stress FE | combined cooldown-plus-quench-plus-electromagnetic transient and the MIITs hot-spot coupling (QS-11) |
| Disruption electromagnetics | quench-and-stress FE | halo/eddy force envelope over the current-quench window (QS-14) |
| Seismic | modal response spectrum | design-basis base shear from the response-spectrum method (this work) |
| Fracture mechanics | LEFM | critical-flaw and leak-before-break argument, Paris-law life (QS-16) |
| Reduced-order design point | KRONOS_TOOLKIT (KODEX) | design-point anchor set |

The real-CAD structural solve assembles and factorises the finite-element system with a graded per-turn preload;
mesh convergence was established by uniform refinement until the peak von Mises changed by less than 1% between the
two finest meshes, and the reported 579 MPa jacket stress and 0.151% conductor strain are the converged values. The
analytic thick-wall envelope reproduces the finite-element magnet-mechanics anchors exactly (115 / 279 / 358 MPa at
17 / 26.49 / 30 T, HX-11). The combined thermal-electromagnetic transient follows the monotone MIITs relation, so a
faster quench detection gives a lower hot-spot temperature (63 K vs 200 K), a lower thermal stress, and a lower
combined von Mises (245 MPa vs 476 MPa, QS-11). The parametric load-case sweeps and the sparse linear solves ran on
a GPU high-performance-computing campaign; the analytic envelope and the closed-form cross-checks were evaluated on
an in-house verification node, so that no reduced result enters the design record without a reference-code check. No
hardware model or vendor is named.

## Validation standard
Two explicit verdict tiers, never conflated:
- **Closed-on-model**: the load case is closed on the frozen, independently reproduced finite-element model and its
  analytic cross-check, with any method condition stated plainly (for example the halo/eddy forces given as the
  analytic and reduced envelope on the centrepost and vessel, a condition and not a caveat).
- **Closed-demonstrated**: the named confirming calculation or experiment has measured the quantity on the full
  structure or on hardware.

A load case is retired only by its named confirming analysis, never by a reduced model alone. The one open item is
carried as an honest, binding statement: the full three-dimensional vessel-and-support finite-element analysis under
the 40.5 MN vertical-displacement-event/halo load (gate BV-02) is in progress, extending the closed centrepost
halo/eddy envelope (QS-14) to the complete vessel with its ports, supports and passive conductors. The seismic
result is a design-basis analysis with representative siting inputs, not a register-frozen anchor; it moves to a
site-specific spectrum and a full modal model when the site is fixed.

## Firewall (public-safe by construction)
This package is the **public engineering evidence set**. Redaction applied:
1. **Column-level.** Internal working annotations, compute-environment hardware detail, intellectual-property
   framing, and financials are dropped; only serial, machine, layer, domain, title, and verdict are published.
   Compute descriptions are kept qualitative ("a GPU high-performance-computing campaign"), with no hardware model or
   vendor named.
2. **Scope-level.** No net-electricity claim is made for the breeder; no supply-chain, blueprint, or roadmap content
   beyond the public canon timeline appears; economics is reported separately and is not part of this deposit. The
   breeder centrepost (16.84 T) and the burner plug coil (26.49 T) are kept as the two distinct magnets they are and
   are never conflated.

`scripts/KFE-029_verify_canon.py` asserts the public canon is present and the competing-interests line is exact.

## Changelog v1 -> v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract, banded-pill results
  scorecard, dark/light, print-clean, table of contents, page-per-section PDF.
- **Live data:** the frozen anchors, the load-case ladder, the governing-load hierarchy and the leak-before-break
  fracture curve are shipped as CSV/JSON and rendered as inline figures regenerated from data.
- **Interlinking:** DataCite `relatedIdentifiers` to the magnets paper, the disruptions paper, the equilibrium paper,
  the register, and the breeder platform; a human-readable `KFE-029_RELATED.md`.
- **KODEX married in:** code family linked at github.com/KronosFE/kronos-ml with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal, and a
  canon verifier.
