# Provenance & validation, KFE-022

## Source of the numbers
Every value in this record is a **frozen public-canon anchor**, carried verbatim from the Kronos public freeze with
its gate serial attached. The record does not re-derive physics; it holds each anchor exactly and records the code
that produced it and the conditions that make it hold. Full precision is not claimed beyond the public canon
rounding (for example the ballooning boundary alpha_crit 0.61 at the edge shear, the margin 1.45, the removed
transient 1028 MW/m2, the transient ratio 128, the error-field margin 2.3).

## How the evidence was produced
Each gate names the code that produced it. The public code stack for the edge-stability study:

| Domain | Code | Role |
|--------|------|------|
| Free-boundary equilibrium | FreeGS / FreeGSNKE | reconstructs the delta = -0.30 equilibrium at the frozen current, poloidal beta and shape |
| Ideal-MHD edge stability | DCON/GPEC-class delta-W, Connor-Hastie-Taylor ballooning | energy principle and the s-alpha first-stability boundary (shooting solver) |
| Edge transport | TGYRO (GACODE) | flux-driven edge gradient that fixes the operating (alpha_e, j_e) |
| Core confinement | CGYRO with a TGLF cross-check | negative-triangularity core confinement H_98 ~ 1 |
| Edge / scrape-off layer | SOLPS-ITER class (SD1D reduced-model corroboration) | steady divertor load and the detachment window |
| Reduced-order design point | KRONOS_TOOLKIT (KODEX) | design-point anchor set |

The ballooning first-stability boundary alpha_crit(s) is computed by a shooting method: the Connor-Hastie-Taylor
equation is integrated inward from a large truncation angle to the midplane with an explicit adaptive
Runge-Kutta scheme (Dormand-Prince, relative tolerance 1e-8, absolute tolerance 1e-11, maximum step 0.02), and the
marginal alpha_crit is isolated by bracketing and Brent root-finding to 1e-4 in alpha. Convergence was verified by
doubling the truncation angle and tightening the tolerances by a decade, both of which move alpha_crit by less than
0.3%; the resulting boundary rises essentially linearly, alpha_crit ~ 0.6 s, reproducing the textbook s-alpha
curve (the solver benchmark, gate BR-L2-A19). The design point reproduces against the ratified anchors (Q 3.076,
P_fus 85.04 MW, I_p 9.66 MA). The computationally dominant gyrokinetic and transport layers ran on a GPU
high-performance-computing campaign; the ballooning and equilibrium solves of this paper were cross-checked on an
in-house verification node, so that no reduced result enters the design record without a reference-code check. No
hardware model or vendor is named.

## Validation standard
Two explicit verdict tiers, never conflated:
- **Closed-on-model**: the criterion holds on the frozen, independently reproduced equilibrium and its edge-
  stability metrics, with any method condition stated plainly (for example the operating (alpha_e, j_e) fixed by
  the reduced edge-transport model, a condition and not a caveat).
- **Closed-demonstrated**: the named retirement experiment has measured the criterion on hardware.

A criterion is retired only by its named experiment, never by analysis alone. The structural claim rests on a now-
substantial experimental base: diverted negative-triangularity discharges on DIII-D reach high-confinement-class
performance without a pedestal and without ELMs at heating power well above the L-H threshold, TCV reproduces the
enhanced edge confinement, and first access to the ELM-free negative-triangularity regime has been demonstrated at
low aspect ratio. The one open item is carried as an honest, binding statement: the first-principles flux-driven
edge-gradient solve (TGYRO, GACODE; gate BR-CX-08) that pins (alpha_e, j_e) to high fidelity is staged, and it
moves the margin of the picture, not the conclusion.

## Firewall (public-safe by construction)
This package is the **public physics evidence set**. Redaction applied:
1. **Column-level.** Internal working annotations, compute-environment hardware detail, intellectual-property
   framing, and financials are dropped; only serial, machine, layer, domain, title, and verdict are published.
   Compute descriptions are kept qualitative ("a GPU high-performance-computing campaign"), with no hardware model
   or vendor named.
2. **Scope-level.** No net-electricity claim is made for the breeder; no supply-chain, blueprint, or roadmap
   content beyond the public canon timeline appears; economics is reported separately and is not part of this
   deposit.

`scripts/KFE-022_verify_canon.py` asserts the public canon is present and the competing-interests line is exact.

## Changelog v1 -> v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract, banded-pill results
  scorecard, dark/light, print-clean, table of contents, page-per-section PDF.
- **Live data:** the frozen anchors, the ballooning boundary, the heat-load comparison and the error-field margin
  are shipped as CSV/JSON and rendered as inline figures regenerated from data.
- **Interlinking:** DataCite `relatedIdentifiers` to the equilibrium paper, the confinement paper, the edge heat-
  flux paper, the register, and the breeder platform; a human-readable `KFE-022_RELATED.md`.
- **KODEX married in:** code family linked at github.com/KronosFE/kronos-ml with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal, and
  a canon verifier.
