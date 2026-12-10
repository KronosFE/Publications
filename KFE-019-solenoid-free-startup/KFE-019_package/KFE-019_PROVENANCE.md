# Provenance & validation, KFE-019

## Source of the numbers
Every value in this record is a **frozen public-canon anchor**, carried verbatim from the Kronos public freeze
with its gate serial attached. The record does not re-derive physics; it holds each anchor exactly and records the
code that produced it and the conditions that make it hold. Full precision is not claimed beyond the public canon
rounding (for example the driven current 8.16 MA, the bootstrap fraction 0.155, the inductive flux 20.3 Wb, the
ramp time 42 s).

## How the evidence was produced
Each gate names the code that produced it. The public code stack for the solenoid-free startup-and-ramp study:

| Domain | Code | Role |
|--------|------|------|
| Free-boundary equilibrium along the ramp | FreeGS / FreeGSNKE | equilibrium sequence; supplies the metric G(rho), the delta -0.30 / kappa 2.0 boundary, and the outboard-coil flux linkage |
| Poloidal-flux (current-diffusion) transport | in-house RAPTOR/TSC-class solver | conservative finite-volume integration of the 1-D flux-diffusion equation; Crank-Nicolson time advance |
| Neoclassical conductivity and bootstrap | NEO, Sauter model | parallel resistivity and the bootstrap current (gate BR-L2-A6) |
| Turbulent-transport profiles | TGLF / TGYRO | electron-temperature profile feeding the resistivity along the ramp |
| Neutral-beam deposition and driven current | ASCOT5 | Monte-Carlo orbit-following for the current-drive profile |
| Runaway-electron avalanche | DREAM | coupled fluid-kinetic avalanche during breakdown and the early ramp (gate BR-SX-10) |
| Operating-point quiescence | CGYRO | nonlinear-gyrokinetic quiescence the ramp delivers the plasma into |
| Ramp-to-limit precursor | physics-informed / graph-neural networks | disruption and ramp-to-limit warning (gate BR-CX-31) |
| Reduced-order design point | KRONOS_TOOLKIT (KODEX) | design-point anchor set |

The flux-diffusion solve is discretized by a conservative finite-volume scheme on a uniform flux-label grid, with
an implicit (theta = 1/2 Crank-Nicolson) time step and Picard iteration of the resistivity-source coupling to a
relative tolerance 1e-6 each step. For the ramp-trajectory study a lumped reduction relaxes the current toward its
non-inductively supported value on the skin time (tau_skin 12 s); its non-inductive fixed point is
I_CD/(1 - f_bs) = 8.16/0.845 = 9.66 MA, so the reduced model reaches the frozen flat-top by construction and its
content is the trajectory and the ramp time, not the endpoint. The computationally dominant workloads (the
free-boundary equilibrium sequences, the ASCOT5 orbit-following, the DREAM avalanche scans, and the
precursor-network training) ran on a GPU high-performance-computing campaign; the reduced integrator and the
tridiagonal flux solve run at interactive speed on an in-house verification node, so that no reduced-order result
enters the design record without a reference-code check. No hardware model or vendor is named.

## Validation standard
Two explicit verdict tiers, never conflated:
- **Closed-on-model**: the criterion holds on the frozen, independently reproduced budget and trajectory, with any
  method condition stated plainly (for example the ramp reported as an open-loop quantified strategy, a condition
  and not a caveat).
- **Closed-demonstrated**: the named retirement experiment has measured the criterion on hardware.

A criterion is retired only by its named experiment, never by analysis alone. The two open items are carried as
honest, binding statements: the closed-loop ramp controller (acceptance test: reaches 9.66 MA flat-top in
simulation without a solenoid) is the deliverable of the control-suite companion, and the bootstrap fraction
carries a reported model-to-model spread (Sauter 0.155 vs drift-kinetic / 0-D 0.056-0.075, gate BR-L2-A16) that
is not collapsed to a single point.

## Firewall (public-safe by construction)
This package is the **public physics evidence set**. Redaction applied:
1. **Column-level.** Internal working annotations, compute-environment hardware detail, intellectual-property
   framing, and financials are dropped; only serial, machine, layer, domain, title, and verdict are published.
   Compute descriptions are kept qualitative ("a GPU high-performance-computing campaign"), with no hardware model
   or vendor named.
2. **Scope-level.** No net-electricity claim is made for the breeder; no supply-chain, blueprint, or roadmap
   content beyond the public canon timeline appears; the heating-system wall-plug demand and any economics are
   reported separately and are not part of this deposit.

`scripts/KFE-019_verify_canon.py` asserts the public canon is present and the competing-interests line is exact.

## Changelog v1 -> v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract, banded-pill results
  scorecard, dark/light, print-clean, table of contents, page-per-section PDF.
- **Live data:** the frozen anchors, the flux budget, the current balance, the ramp trajectory, the q-profile, the
  convergence sequence and the runaway-precursor ledger are shipped as CSV/JSON and rendered as inline figures
  regenerated from data.
- **Interlinking:** DataCite `relatedIdentifiers` to the register, the equilibrium-and-stability paper, the
  confinement paper, the disruptions paper, and the steady-state current-drive paper; a human-readable
  `KFE-019_RELATED.md`.
- **KODEX married in:** code family linked at github.com/KronosFE/kronos-ml with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal, and
  a canon verifier.
