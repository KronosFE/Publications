# Provenance & validation, KFE-016

## Source of the numbers
Every value in this record is a **frozen public-canon anchor**, carried verbatim from the Kronos public freeze
with its gate serial (BR-L2-A10) attached. The record does not re-derive physics; it holds each anchor exactly and
records the code that produced it and the conditions that make it hold. Full precision is not claimed beyond the
public canon rounding (for example the field ratio E_par/E_c ~ 1128, the beam fraction 0.70 I_p, the halo fraction
0.35 I_p).

## How the evidence was produced
The disruption assessment is a hierarchy of reduced-order models evaluated on a verified equilibrium. The public
code stack:

| Domain | Code | Role |
|--------|------|------|
| Free-boundary equilibrium | FreeGS | 129x129 Grad-Shafranov solve (l_i3 1.40); the config-22021 design-point ground truth |
| Equilibrium verification / extended MHD | NIMROD | rebuilds and verifies the free-boundary state (nimeq); reads I_p 9.62 MA on the same g-file |
| Runaway corroboration | DREAM | 1-D fluid-kinetic runaway-electron corroboration of the avalanche severity |
| Activated-structure seed context | OpenMC | activated-structure inventory that sets the gamma-Compton runaway-seed context for a breeding machine |
| Reduced-order chain | Connor-Hastie / Aleynikov-Breizman thresholds; Rosenbluth-Putvinski avalanche; L/R circuit; halo force balance | the current-quench, runaway and halo estimates |
| Named higher-fidelity arbiters (owed) | M3D-C1, JOREK | the codes a converged dynamic VDE / halo and nonlinear-MHD study would use |

The free-boundary equilibrium is solved by Picard iteration to a normalized Grad-Shafranov residual below 1e-3 on
the 129x129 mesh and rebuilt inside NIMROD. The reduced-order disruption chain, the L/R circuit with its
temperature-dependent resistance, the close-collision avalanche, and the halo force balance, is integrated with an
error-controlled implicit stepper and swept across the physically relevant parameter space (post-TQ temperature
3-30 eV, effective charge 1-3, and the quench-rate band spanning tau_CQ 7-19 ms). Reproducibility is enforced by a
fixed random seed (20260726). The parameter-space sweep and the reference equilibrium and runaway solves ran on a
GPU high-performance-computing campaign; the reference equilibrium was cross-checked on an in-house verification
node. No hardware model or vendor is named, and no compute-cost figure is reported.

Two honest operational notes are carried with the record: single-rank reference runs are reliable, while
production multi-rank scaling of the extended-MHD reference was not established; and the seeded validation
perturbation is a functional-validation disturbance, not a resonant eigenmode tuned to a published growth rate, so
no growth-rate reproduction is claimed.

## Validation standard
The gate verdict is stated plainly and never inflated:
- **Estimated**: the result is a reduced-order estimate evaluated on the frozen, NIMROD-verified equilibrium, with
  the method condition stated (for example the current-quench time reported as an inductance-over-resistance
  estimate, a condition and not a caveat). This is the verdict carried by gate BR-L2-A10.
- A criterion is retired to a higher verdict only by the named converged simulation or experiment, never by
  analysis alone.

The frozen results sit consistently within the published disruption literature: the current-quench band is the
expected range for a machine of this size and post-quench temperature; the avalanche severity is the generic
reactor-scale result, with the ITER deuterium-tritium phase the canonical demanding case; and the halo fraction is
consistent with the tokamak halo-current database and with the spherical-torus measurements on NSTX. The
mitigation requirement is the baseline ITER approach, and the safe termination of multi-megaampere runaway beams
has been demonstrated on JET.

## The owed step (honest finding)
The converged dynamic disruption run is owed and is named rather than buried: a converged NIMROD / M3D-C1 dynamic
disruption with a DREAM-class kinetic runaway module and a self-consistent VDE / halo solve, which would sharpen
the tau_CQ band, the e-folding count, and the halo distribution. The converged dynamic current-quench run remained
blocked on an equilibrium-initialisation / discrete-force-balance issue; mode growth, the self-consistent
halo / eddy-current distribution and the kinetic runaway seeding were not reached in the 3-D dynamic run. The
direction of the result is robust to this refinement; the precise digits are not final.

## Firewall (public-safe by construction)
This package is the **public physics evidence set**. Redaction applied:
1. **Column-level.** Internal working annotations, compute-environment hardware detail, intellectual-property
   framing, and financials are dropped; only serial, machine, layer, domain, title, and verdict are published.
   Compute descriptions are kept qualitative ("a GPU high-performance-computing campaign"), with no hardware model
   or vendor named and no compute-cost figure.
2. **Scope-level.** No net-electricity claim is made for the breeder; no supply-chain, blueprint, or roadmap
   content beyond the public canon timeline appears; economics is reported separately and is not part of this
   deposit.

`scripts/KFE-016_verify_canon.py` asserts the public canon is present and the competing-interests line is exact.

## Changelog v1 -> v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract, banded-pill results
  scorecard, dark/light, print-clean, table of contents, page-per-section PDF.
- **Live data:** the frozen anchors, the current-quench clock, the field hierarchy and avalanche gain, and the
  energy and halo loads are shipped as CSV/JSON and rendered as inline figures regenerated from data.
- **Interlinking:** DataCite `relatedIdentifiers` to the equilibrium paper, the vertical-stability and vessel
  companions, the disruption-prediction paper, the register, and the KODEX code family; a human-readable
  `KFE-016_RELATED.md`.
- **KODEX married in:** code family linked at github.com/KronosFE/kronos-ml with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal, and
  a canon verifier.
