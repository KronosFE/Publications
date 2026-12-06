# Provenance & validation, KFE-015

## Source of the numbers
Every value in this record is a **frozen public-canon anchor**, carried verbatim from the Kronos public freeze
with its gate serial attached. The record does not re-derive physics; it holds each anchor exactly and records the
code that produced it and the conditions that make it hold. Full precision is not claimed beyond the public canon
rounding (for example the normalized growth 8.05, the coupling 0.890, the growth time 1.48 ms, the converter
rating 49 MVA).

## How the evidence was produced
Each gate names the code that produced it. The public code stack for the vertical-stability-and-control study:

| Domain | Code | Role |
|--------|------|------|
| Free-boundary equilibrium substrate | FreeGS | free-boundary Grad-Shafranov solve on a 129x129 mesh; supplies the mutual-inductance gradients, the field decay index and hence the anti-spring stiffness and the coupling k-hat |
| Vertical dynamics and control | two-state reduced-order RZIp eigen-solve | closed-loop pole placement, gain thresholds and converter sizing by direct QR eigenvalue solve |
| Extended-MHD current quench | NIMROD | three-dimensional nonlinear solver; the inductive L/R estimate of the current-quench window for the VDE loads |
| Real-time equilibrium | PINN surrogate (KODEX) | physics-informed neural reconstruction at kilohertz rates for the real-time control loop |
| Reduced-order design point | KRONOS_TOOLKIT (KODEX) | design-point anchor set |

The reference equilibrium is converged to a normalized flux residual below 1e-6, with the boundary geometry
stationary below 1 mm between Picard iterations, and the internal inductance and centroid converged to four
significant figures under grid refinement from 65x65 to 257x257 (gate BR-L1-A12). The vertical dynamics are cast
as a reduced two-state model in the vertical position and the active-coil current, with the wall current
eliminated by the massless constraint; the closed-loop poles are the eigenvalues of the two-by-two system, and the
gain thresholds follow from the Routh-Hurwitz conditions (gate BV-03). Two independent checks are carried: the
analytic growth rate and the direct eigenvalue solve agree on the growth to within the frozen anchor, and the
analytic stiffness threshold (~30000 V/m) and the eigenvalue sweep (30302 V/m) agree to better than 1%. The
elongation scaling and the super-linear actuator trade are anchored to the elongation-limit study (gate BR-CX-06),
and the VDE-endpoint loads to the disruption-load analysis (gate QS-14). The computationally dominant equilibrium
family, eddy-current evaluations and extended-MHD reference runs ran on a GPU high-performance-computing campaign;
the reduced-order and analytic gates of this paper run on an in-house verification node, so that no surrogate
result enters the design record without a reference-code check. No hardware model or vendor is named.

## Validation standard
Two explicit verdict tiers, never conflated:
- **Closed-on-model**: the quantity holds on the frozen, independently reproduced equilibrium and its
  reduced-order control model, with any method condition stated plainly (for example the vertical model reported
  as a reduced massless single-wall RZIp model, a condition and not a caveat).
- **Closed-demonstrated**: the named retirement experiment has measured the quantity on hardware.

A criterion is retired only by its named experiment, never by analysis alone. The margins are conservative by the
standards of the spherical-torus record: NSTX and the compact-ST line document sub-millisecond-to-millisecond
vertical growth times, and the design sits deliberately below the feedback-controllable ceiling with 19% headroom.
The one open item is carried as an honest, binding statement: a distributed vessel-eddy eigenmodel (CREATE-L /
CREATE-NL+ / CarMa, gate BR-L2-A19-RW) over a family of free-boundary equilibria, and a converged 3-D
current-quench simulation to replace the inductive L/R estimate, are deferred strengthening items, and the reduced
anchors are not as-built distributed-structure results.

## Firewall (public-safe by construction)
This package is the **public physics evidence set**. Redaction applied:
1. **Column-level.** Internal working annotations, compute-environment hardware detail, intellectual-property
   framing, and financials are dropped; only serial, machine, layer, domain, title, and verdict are published.
   Compute descriptions are kept qualitative ("a GPU high-performance-computing campaign"), with no hardware model
   or vendor named.
2. **Scope-level.** No net-electricity claim is made for the breeder; no supply-chain, blueprint, or roadmap
   content beyond the public canon timeline appears; economics is reported separately and is not part of this
   deposit.

`scripts/KFE-015_verify_canon.py` asserts the public canon is present and the competing-interests line is exact.

## Changelog v1 -> v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract, banded-pill results
  scorecard, dark/light, print-clean, table of contents, page-per-section PDF.
- **Live data:** the frozen anchors, the vertical-control ledger, the closed-loop response, the
  elongation-headroom scan and the VDE loads are shipped as CSV/JSON and rendered as inline figures regenerated
  from data.
- **Interlinking:** DataCite `relatedIdentifiers` to the equilibrium substrate paper, the PF-coil set, the control
  suite, the disruption study, the register, and the KODEX code family; a human-readable `KFE-015_RELATED.md`.
- **KODEX married in:** code family linked at github.com/KronosFE/kronos-ml with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal, and
  a canon verifier.
