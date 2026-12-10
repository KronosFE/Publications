# Provenance & validation, KFE-018

## Source of the numbers
Every value in this record is a **frozen public-canon anchor**, carried verbatim from the Kronos public freeze
with its gate serial attached. The record does not re-derive physics; it holds each anchor exactly and records the
code that produced it and the conditions that make it hold. Full precision is not claimed beyond the public canon
rounding (for example the bootstrap fraction 0.155, the aggregate drive efficiency 0.33e20, the NEO/Sauter ratios
0.811 / 0.843 / 0.873).

## How the evidence was produced
Each gate names the code that produced it. The public code stack for the current-sustainment study:

| Domain | Code | Role |
|--------|------|------|
| Neoclassical bootstrap (first-principles) | NEO (GACODE), full linearised Fokker-Planck | drift-kinetic bootstrap current and conductivity, surface by surface |
| Neoclassical bootstrap (closure) | KRONOS_TOOLKIT Sauter module (KODEX) | Sauter-Angioni-Lin-Liu analytic bootstrap as a fast surrogate |
| Equilibrium geometry | FreeGS | free-boundary Grad-Shafranov metric for the delta -0.30 boundary; real-time reconstruction in the EFIT lineage |
| Pressure profile | TGYRO / TGLF, cross-checked with nonlinear CGYRO | flux-driven integrated transport that sets the bootstrap drive (tau_E 0.410 s, H_98 0.94) |
| Current balance and ramp | KRONOS_TOOLKIT (KODEX) | per-surface balance, inductance and resistive-time reduction |

The NEO drift-kinetic solve carries the full linearised multi-species Fokker-Planck collision operator and a
Miller local-equilibrium parameterisation at R_0/a 2.5, kappa 2.0, delta -0.30 with kinetic electrons; the
bootstrap current is the first parallel-velocity moment of the converged first-order distribution. Convergence was
confirmed by refinement in the pitch-angle and energy discretizations: the reported parallel current is stable to
better than the about 16 percent NEO/Sauter difference it is used to resolve. Three radial surfaces (r/a 0.5, 0.6,
0.7), each at its physical collisionality, were run at the frozen configuration. The computationally dominant
drift-kinetic and transport calculations ran on a GPU high-performance-computing campaign; the analytic Sauter
surrogate, the toolkit current balance, and the inductance and resistive-time reduction were carried on an
in-house verification node, so that the expensive first-principles operator and the fast design-space surrogate
share one frozen configuration. No hardware model or vendor is named.

## Validation standard
Two explicit verdict tiers, never conflated:
- **Closed-on-model**: the quantity holds on the frozen, independently reproduced configuration, with any method
  condition stated plainly (for example the bootstrap amplitude reported as the Sauter/toolkit value, a condition
  and not a caveat).
- **Closed-demonstrated**: the named retirement experiment has measured the quantity on hardware.

A criterion is retired only by its named experiment, never by analysis alone. The one open item is carried as an
honest, binding statement: a full-profile drift-kinetic confirmation of the bootstrap amplitude (gate
BR-L2-A16-FP) is a deferred strengthening item, and the first-principles NEO runs here confirm the NEO/Sauter
ratio rather than the full-profile amplitude. Because the device is current-drive-dominated, the entire plausible
amplitude range maps to a change of only about -15 to +10 percent in the drive power, so the open item is a lever on the
recirculating-power bill and not a condition for sustainment.

## Firewall (public-safe by construction)
This package is the **public physics evidence set**. Redaction applied:
1. **Column-level.** Internal working annotations, compute-environment hardware detail, intellectual-property
   framing, and financials are dropped; only serial, machine, layer, domain, title, and verdict are published.
   Compute descriptions are kept qualitative ("a GPU high-performance-computing campaign"), with no hardware model
   or vendor named.
2. **Scope-level.** No net-electricity claim is made for the breeder; the non-inductive drive power is reported as
   a physics quantity (recirculating power), and economics is reported separately and is not part of this deposit.
   No supply-chain, blueprint, or roadmap content beyond the public canon timeline appears.

`scripts/KFE-018_verify_canon.py` asserts the public canon is present and the competing-interests line is exact.

## Changelog v1 -> v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract, banded-pill results
  scorecard, dark/light, print-clean, table of contents, page-per-section PDF.
- **Live data:** the current balance, the NEO-versus-Sauter bootstrap profile and the drive-power sensitivity are
  shipped as CSV and rendered as inline figures regenerated from data.
- **Interlinking:** DataCite `relatedIdentifiers` to the register, the neoclassical-transport paper, the
  negative-triangularity confinement paper, the free-boundary equilibrium paper, the breeder platform, and the
  KODEX code family; a human-readable `KFE-018_RELATED.md`.
- **KODEX married in:** code family linked at github.com/KronosFE/kronos-ml with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal, and
  a canon verifier.
