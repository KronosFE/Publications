# Provenance & validation, KFE-014

## Source of the numbers
Every value in this record is a **frozen public-canon anchor**, carried verbatim from the Kronos public freeze
with its gate serial attached. The record does not re-derive physics; it holds each anchor exactly and records the
code that produced it and the conditions that make it hold. Full precision is not claimed beyond the public canon
rounding (for example the normalized beta 2.13, the Troyon margin 1.64, the fine-grid convergence index 0.10%).

## How the evidence was produced
Each gate names the code that produced it. The public code stack for the equilibrium-and-stability study:

| Domain | Code | Role |
|--------|------|------|
| Free-boundary equilibrium | FreeGS | free-boundary Grad-Shafranov solve on a 129x129 mesh; design-point ground truth |
| Grid-convergence audit | Richardson GCI script | observed order and fine-grid convergence index across 129/257/513 meshes |
| Local ideal stability | Mercier (DCON-form), Connor-Hastie-Taylor ballooning | interchange and s-alpha ballooning, surface by surface |
| Extended-MHD arbiter | NIMROD | three-dimensional extended-MHD confirmation and the nonlinear disruption pathway |
| Real-time equilibrium | PINN surrogate (KODEX) | physics-informed neural reconstruction at kilohertz rates for the control loop |
| Reduced-order design point | KRONOS_TOOLKIT (KODEX) | design-point anchor set |

The reference equilibrium is converged to a relative flux residual below 1e-8, at which point the coil currents
that realize the target last closed flux surface are found by a constrained least-squares fit (gate BR-L1-A12).
The equilibrium metrics are certified mesh-independent by a Richardson-extrapolation grid-convergence index at
constant refinement ratio 2 across 129/257/513 meshes (observed order p = 0.89, fine-grid index 0.10%, total
sensitivity below 0.4%; gate HX-06). The local ideal metrics (Mercier D_I > 0 and s-alpha ballooning) are
evaluated surface by surface on the converged equilibrium (gate BR-L2-A19). The computationally dominant training,
convergence sweeps and stability scans ran on a GPU high-performance-computing campaign; the reference equilibrium
and extended-MHD solves were cross-checked on an in-house verification node, so that no surrogate result enters the
design record without a reference-code check. No hardware model or vendor is named.

## Validation standard
Two explicit verdict tiers, never conflated:
- **Closed-on-model**: the criterion holds on the frozen, independently reproduced equilibrium and its ideal-MHD
  metrics, with any method condition stated plainly (for example the external-kink margin reported as a reduced
  no-wall metric, a condition and not a caveat).
- **Closed-demonstrated**: the named retirement experiment has measured the criterion on hardware.

A criterion is retired only by its named experiment, never by analysis alone. The margins are conservative by the
standards of the spherical-torus record: NSTX routinely operated above its no-wall beta_N limit (reaching ~7.2 with
resistive-wall-mode stabilization by rotation and feedback), and the design deliberately sits below the no-wall
limits. The one open item is carried as an honest, binding statement: the full low-mode-number resistive-wall n=1
energy-principle eigenvalue solve (DCON/MARS, gate BR-L2-A19-RW) is a deferred strengthening item, and a reduced
kink metric is not a resistive-wall-mode growth-rate result.

## Firewall (public-safe by construction)
This package is the **public physics evidence set**. Redaction applied:
1. **Column-level.** Internal working annotations, compute-environment hardware detail, intellectual-property
   framing, and financials are dropped; only serial, machine, layer, domain, title, and verdict are published.
   Compute descriptions are kept qualitative ("a GPU high-performance-computing campaign"), with no hardware model
   or vendor named.
2. **Scope-level.** No net-electricity claim is made for the breeder; no supply-chain, blueprint, or roadmap
   content beyond the public canon timeline appears; economics is reported separately and is not part of this
   deposit.

`scripts/KFE-014_verify_canon.py` asserts the public canon is present and the competing-interests line is exact.

## Changelog v1 -> v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract, banded-pill results
  scorecard, dark/light, print-clean, table of contents, page-per-section PDF.
- **Live data:** the frozen anchors, the ideal-MHD margins, the vertical-growth map and the grid-convergence
  sequence are shipped as CSV/JSON and rendered as inline figures regenerated from data.
- **Interlinking:** DataCite `relatedIdentifiers` to the breeder platform paper, the confinement paper, the
  vertical-stability paper, the register, and the KODEX code family; a human-readable `KFE-014_RELATED.md`.
- **KODEX married in:** code family linked at github.com/KronosFE/kronos-ml with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal, and
  a canon verifier.
