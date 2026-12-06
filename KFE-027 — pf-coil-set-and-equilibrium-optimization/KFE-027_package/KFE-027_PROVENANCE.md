# Provenance & validation, KFE-027

## Source of the numbers
Every value in this record is a **frozen public-canon anchor**, carried verbatim from the Kronos public freeze with
its gate serial attached. The record does not re-derive physics; it holds each anchor exactly and records the code
that produced it and the conditions that make it hold. Full precision is not claimed beyond the public canon
rounding (for example the converged current I_p 9.660 MA, the poloidal beta 0.3712, the separatrix triangularity
-0.334, the edge safety factor q_95 2.90, the internal inductance l_i(3) 1.40, the plasma volume 13.84 m3, the
normalized beta 2.13, and the Shafranov vertical field 2.1 T).

## How the evidence was produced
Each gate names the code that produced it. The public code stack for the coil and equilibrium study:

| Domain | Code | Role |
|--------|------|------|
| Free-boundary equilibrium | FreeGS / FreeGSNKE | solves the free-boundary Grad-Shafranov equation at the frozen current, poloidal beta and shape |
| Inverse isoflux currents | Tikhonov least-squares over vacuum Green's functions | recovers the eight-coil PF currents that hold the sixteen isoflux control points |
| Ideal-MHD stability | Mercier, Connor-Hastie-Taylor ballooning, Troyon/kink reduced metrics; DCON/GPEC-class delta-W | screens interchange, ballooning and external-kink margins on every flux surface |
| Learned equilibrium operator | physics-informed neural surrogate | reproduces the free-boundary map at a large inference speedup for sweeps and real-time reconstruction |
| Reduced-order design point | KRONOS_TOOLKIT (KODEX) | design-point anchor set |

The operator is discretized on a uniform 129 x 129 grid by the standard five-point stencil that respects the 1/R
weighting, and the free-space boundary condition for the plasma-induced flux is imposed by the von Hagenow method.
The full nonlinear solve is a Picard fixed-point iteration (solve for the flux, recompute the Tikhonov currents,
re-pin I_p and beta_p) with under-relaxation, converged to a relative-flux tolerance of 1e-6 in a few tens of steps;
the reference run used seed 20260726. The equilibrium was rebuilt bit-identically across the two register serials
that anchor it, BR-L1-A12 (free-boundary equilibrium plus first-pass ideal-MHD screen) and BR-L2-A19 (free-boundary
equilibrium plus reduced-metric delta-W), reproducing I_p 9.660 MA, beta_p 0.3712, and plasma volume 13.84 m3 on
both. The physics-informed surrogate (KX-L1-A11) reproduces the solver to 0.139% RMS flux (maximum 4.39%,
Grad-Shafranov residual 0.32%) at a 2877x inference speedup. The computationally dominant free-boundary sweeps and
stability screens ran on a GPU high-performance-computing campaign; the reference equilibrium and its reduced-metric
screens were cross-checked on an in-house verification node, so that no reduced result enters the design record
without a reference-code check. No hardware model or vendor is named.

## Validation standard
Two explicit verdict tiers, never conflated:
- **Closed-on-model**: the criterion holds on the frozen, independently reproduced equilibrium and its ideal-MHD
  metrics, with any method condition stated plainly (for example the external-kink margin fixed by the reduced-metric
  Troyon/kink screen, a condition and not a caveat).
- **Closed-demonstrated**: the named retirement experiment or higher-fidelity solve has measured the criterion.

A criterion is retired only by its named solve or experiment, never by a lower-fidelity screen alone. The converged
scalars sit squarely within the established spherical-tokamak envelope: the edge safety factor q_95 2.90 is close to
the standard operating value and comfortably above the q_95 2 disruption boundary, the internal inductance 1.40 is on
the peaked end but within the ohmic and early-heating range, and the normalized beta 2.13 is conservative against
reactor-relevant negative-triangularity discharges near 2.7. The one open item is carried as an honest, binding
statement: the direct n = 1 ideal delta-W eigenvalue solve (DCON or MARS; gate BR-L2-A19) on the converged
equilibrium is staged, and it moves the precise external-kink margin, not the conclusion.

## Firewall (public-safe by construction)
This package is the **public physics evidence set**. Redaction applied:
1. **Column-level.** Internal working annotations, compute-environment hardware detail, intellectual-property
   framing, and financials are dropped; only serial, machine, layer, domain, title, and verdict are published.
   Compute descriptions are kept qualitative ("a GPU high-performance-computing campaign"), with no hardware model
   or vendor named.
2. **Scope-level.** No net-electricity claim is made for the breeder; no supply-chain, blueprint, or roadmap
   content beyond the public canon timeline appears; economics is reported separately and is not part of this
   deposit. The three magnet systems (poloidal-field, toroidal-field centrepost, burner plug coil) are kept
   rigorously distinct and never conflated.

`scripts/KFE-027_verify_canon.py` asserts the public canon is present and the competing-interests line is exact.

## Changelog v1 -> v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract, banded-pill results
  scorecard, dark/light, print-clean, table of contents, page-per-section PDF.
- **Live data:** the frozen anchors, the inverse-isoflux boundary, the normalized-beta margins, and the peak-field
  ladder are shipped as CSV/JSON and rendered as inline figures regenerated from data.
- **Interlinking:** DataCite `relatedIdentifiers` to the equilibrium and ideal-MHD paper, the vertical-stability
  paper, the negative-triangularity confinement paper, the solenoid-free startup paper, the register, and the
  breeder platform; a human-readable `KFE-027_RELATED.md`.
- **KODEX married in:** code family linked at github.com/KronosFE/kronos-ml with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal, and a
  canon verifier.
