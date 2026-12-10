# Provenance & validation, KFE-028

## Source of the numbers
Every value in this record is a **frozen public-canon anchor**, carried verbatim from the Kronos public freeze with its
gate serial attached. The record does not re-derive physics; it holds each anchor exactly and records the code that
produced it and the conditions that make it hold. Full precision is not claimed beyond the public canon rounding (for
example the structural utilization 0.66, the conductor margin 1.34x, the MIITs limit 1.5e17).

## How the evidence was produced
Each gate names the code that produced it. The public code stack for the plug-coil qualification:

| Domain | Code | Role |
|--------|------|------|
| Magnetic loads, Lame sizing, hoop screen, MIITs | KRONOS analytic kernels (KODEX) | vectorised closed-form screens and the reconciliation targets for the FE work |
| Structural shell + conductor hoop (3-D) | CalculiX (ccx) | implicit three-dimensional finite element on the real coil CAD; reconciling 440 MPa shell peak and the conductor-hoop closure |
| Temperature margin / load lines | parameterised REBCO critical-surface model | plug and centrepost evaluated on separate critical surfaces |
| Overfield confirmation (owed) | sfepy | dedicated three-dimensional structural-shell model at +20% overfield |

The analytic kernels evaluate the Maxwell magnetic pressure B^2/2mu0, the thick-wall Lame sizing, the thin-wall
conductor hoop screen and the adiabatic hot-spot (MIITs) load integral (gates BU-L1-A2, AG-CX-26, HX-10). The
three-dimensional structural FE is a graded-mesh quarter model with contact between the winding pack and the structural
overwrap, a graded radial preload, and the Lorentz body force applied as an element load derived from the field map
(gate P3-FEA-10); the reconciling shell model returns the 440 MPa peak (gate BU-L1-A2, cross-checked by HX-11) and the
conductor closure returns the stress and REBCO strain margins. The temperature margins are read on each magnet's own
critical surface (gate KX-L1-A15), keeping the plug (26.49 T) and the centrepost (16.84 T) separate. The computationally
dominant three-dimensional finite-element and critical-surface campaigns ran on a GPU high-performance-computing
campaign; the analytic screens and the reduced-order twin were run and cross-checked on an in-house verification node.
No hardware model or vendor is named, and no cost figures are reported.

## Validation standard
Two explicit verdict tiers, never conflated:
- **Closed-on-model**: the criterion holds on the frozen, independently reconciled analytic-plus-FE solve, with any
  method condition stated plainly (for example the +20% overfield shell check reported as an owed confirming item, a
  condition and not a caveat).
- **Closed-demonstrated**: the named retirement test has measured the criterion on hardware.

A criterion is retired only by its named test, never by analysis alone. The margins are conservative by construction:
the thin-wall conductor screen assigns the entire magnetic pressure to the winding and ignores load sharing with the
structural shell and any preload, so its 0.86x is a floor that the real-CAD FE closure lifts to 1.34x. The one open item
is carried as an honest, binding statement: the full three-dimensional structural-shell check at +20% overfield (gate
BV-09) is a deferred confirming item set up in sfepy; the structural headroom already demonstrated to 30 T makes it a
confirmation, and the central qualification does not depend on closing it.

## Firewall (public-safe by construction)
This package is the **public physics evidence set**. Redaction applied:
1. **Column-level.** Internal working annotations, compute-environment hardware detail, intellectual-property framing,
   and financials are dropped; only serial, machine, layer, domain, title, and verdict are published. Compute
   descriptions are kept qualitative ("a GPU high-performance-computing campaign"), with no hardware model or vendor
   named.
2. **Scope-level.** No net-electricity claim is made; no supply-chain, blueprint, or roadmap content beyond the public
   canon timeline appears; economics is reported separately and is not part of this deposit. The burner plug (26.49 T)
   and the breeder centrepost (16.84 T) are two distinct magnets and are never conflated.

`scripts/KFE-028_verify_canon.py` asserts the public canon is present and the competing-interests line is exact.

## Changelog v1 -> v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract, banded-pill results
  scorecard, dark/light, print-clean, table of contents, page-per-section PDF.
- **Live data:** the frozen anchors, the structural loads, the conductor-margin closure, the quench envelope and the
  two-magnet load lines are shipped as CSV/JSON and rendered as inline figures regenerated from data.
- **Interlinking:** DataCite `relatedIdentifiers` to the REBCO superconductor basis, the fused quench-detection paper,
  the Aegis burner, the breeder platform, the register, and the KODEX code family; a human-readable `KFE-028_RELATED.md`.
- **KODEX married in:** code family linked at github.com/KronosFE/kronos-ml with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal, and a
  canon verifier.
