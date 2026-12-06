# Provenance & validation, KFE-020

## Source of the numbers
Every value in this record is a **frozen public-canon anchor**, carried verbatim from the Kronos public freeze
with its gate serial attached. The record does not re-derive physics; it holds each anchor exactly and records the
code that produced it and the conditions that make it hold. Full precision is not claimed beyond the public canon
rounding (for example the normalized beta 2.13, the no-wall kink margin 1.31, the NEO/Sauter ratio 0.811-0.873,
the 2/1 penetration threshold 9.8e-4).

## How the evidence was produced
Each gate names the code that produced it. The public code stack for the rotation, flow-shear and
error-field-correction study:

| Domain | Code | Role |
|--------|------|------|
| Free-boundary equilibrium | FreeGS / FreeGSNKE | free-boundary Grad-Shafranov solve on a 129x129 mesh; design-point ground truth and stability base |
| Local + global ideal stability | Mercier (Suydam form), Connor-Hastie-Taylor ballooning | interchange and infinite-n ballooning, surface by surface; Troyon / external-kink margin |
| Drift-kinetic bootstrap | NEO (GACODE) | full linearized-Fokker-Planck bootstrap current with kinetic electrons; the first-principles rotation anchor |
| Marginal growth-rate reference | CGYRO | Eulerian gyrokinetic-Maxwell marginal linear growth rate for the flow-shear suppression criterion |
| Extended-MHD arbiter | NIMROD | three-dimensional extended-MHD confirmation and the disruption current-quench pathway |
| Error-field torque balance | Fitzpatrick / Buttery scaling | 2/1 penetration threshold and the intrinsic-field tolerance stack |
| Reduced-order design point | KRONOS_TOOLKIT (KODEX) | design-point anchor set and the control-layer acceptance tests |

The free-boundary equilibrium is reconstructed with a 16-point isoflux constraint on the Miller
negative-triangularity boundary and converges to relative tolerance 1e-6, reproducing I_p 9.66 MA and
beta_p 0.3712 (gate BR-L2-A19). The drift-kinetic bootstrap solves the first-order drift-kinetic equation in a
spectral basis with the full linearized Fokker-Planck collision operator and kinetic electrons at three local
radii r/a 0.5/0.6/0.7, normalized identically to the Sauter comparison so the ratio is definitional (gate
BR-L2-A16). The 2/1 error-field threshold uses the multi-machine empirical density-field scaling with an
intrinsic-field tolerance stack, labelled as such (gate BR-CX-33). The computationally dominant drift-kinetic,
gyrokinetic and extended-MHD solves ran on a GPU high-performance-computing campaign; the reference equilibrium
and extended-MHD solves were cross-checked on an in-house verification node, so that no surrogate result enters
the design record without a reference-code check. No hardware model or vendor is named.

## Validation standard
Two explicit verdict tiers, never conflated:
- **Closed-on-model**: the criterion holds on the frozen, independently reproduced equilibrium and its
  drift-kinetic, gyrokinetic and torque-balance metrics, with any method condition stated plainly (for example the
  external-kink margin reported as a reduced no-wall metric, and the E x B window as a reduced-model estimate:
  conditions, not caveats).
- **Closed-demonstrated**: the named retirement experiment has measured the criterion on hardware.

A criterion is retired only by its named experiment, never by analysis alone. Each result is cross-checked against
an independent route: the equilibrium against the archived reconstruction; the ballooning eigensolver against the
analytic s-alpha boundary; the NEO bootstrap against three analytic models (Hirshman-Hinton, Koh, Sauter-modified)
at r/a 0.6. The open items are carried as honest, binding statements: the full global n=1 resistive-wall-mode
delta-W eigenvalue solve (DCON/MARS, gate BR-L2-A19-RW) is a deferred strengthening item, and a reduced kink
metric is not a resistive-wall-mode growth-rate result; the disruption current-quench window (gate BR-L2-A10) is
an L/R estimate, as the resistive semi-implicit advance did not converge to a dynamic quench on this build.

## Firewall (public-safe by construction)
This package is the **public physics evidence set**. Redaction applied:
1. **Column-level.** Internal working annotations, compute-environment hardware detail, intellectual-property
   framing, and financials are dropped; only serial, machine, layer, domain, title, and verdict are published.
   Compute descriptions are kept qualitative ("a GPU high-performance-computing campaign"), with no hardware model
   or vendor named.
2. **Scope-level.** No net-electricity claim is made for the breeder; no supply-chain, blueprint, or roadmap
   content beyond the public canon timeline appears; economics is reported separately and is not part of this
   deposit.

`scripts/KFE-020_verify_canon.py` asserts the public canon is present and the competing-interests line is exact.

## Changelog v1 -> v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract, banded-pill results
  scorecard, dark/light, print-clean, table of contents, page-per-section PDF.
- **Live data:** the frozen anchors, the ideal-MHD margins, the NEO/Sauter bootstrap series and the error-field
  tolerance stack are shipped as CSV/JSON and rendered as inline figures regenerated from data.
- **Interlinking:** DataCite `relatedIdentifiers` to the equilibrium paper, the confinement paper, the
  neoclassical-transport paper, the vertical-stability paper, the disruption paper, the register, the breeder
  platform, and the KODEX code family; a human-readable `KFE-020_RELATED.md`.
- **KODEX married in:** code family linked at github.com/KronosFE/kronos-ml with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal, and
  a canon verifier.
