# Provenance & validation, KFE-067

## Source of the numbers
Every value in this record is a **frozen public-canon anchor**, carried verbatim from the Kronos public freeze with its
gate serial attached. The record does not re-derive physics; it holds each anchor exactly and records the code that
produced it and the conditions that make it hold. Full precision is not claimed beyond the public canon rounding (for
example the frozen burner engineering gain Q_E 1.318; the kinetic-stabilizer growth rates gamma/omega_ci 0.0365, 0.0239
and 0.0114; the saturated amplification 145x to 3x; the analytic threshold f_s^crit 0.31; the mirror-ratio-gain range
Q_E 1.150 to 1.555 with the knee at R_mc 4.61 and B_m 17 T; and the expander floor Lambda 1447.04x that brings the
2.72 GW axial stream through a 0.752 m2 throat to the 2.5 MW/m2 limit).

## How the evidence was produced
Each gate names the code that produced it. The public code stack for the end-cell down-select:

| Domain | Code | Role |
|--------|------|------|
| Kinetic-stabilizer suppression | WarpX 1D3V electromagnetic hybrid particle-in-cell | kinetic ions on a massless, quasineutral, resistive electron fluid; four stabilizer fractions, one per GPU, shared build and diagnostic; gamma/omega_ci 0.0365 -> 0.0114 -> suppressed, amplification 145x -> 3x |
| Analytic stability threshold | KRONOS_TOOLKIT reduced marginal-stability condition | f_s^crit = A - 1 - 1/beta_parallel = 1 - 1/1.45 = 0.31, within one grid step of the PIC onset near 0.30 |
| Mirror-ratio optimum | KRONOS_TOOLKIT reduced-order mirror evaluator (solve_mirror) | 31-point 0-D power-balance scan closed by the Pastukhov-Fokker-Planck end-loss model; Q_E 1.150 to 1.555, knee at R_mc 4.61 (B_m 17 T), Q_E 1.318; f_dir 0.49 held within +/-3% |
| Expander flux-expansion floor | field-line flux-conservation integrator | 60-point evaluation of the exact inverse law q_end = (P_ax/A_thr)/Lambda; Lambda_req 1447.04x to 2.5 MW/m2, 2.72 GW through 0.752 m2 |

The heavy particle-in-cell solves ran on a GPU high-performance-computing campaign; the reduced-order analytic layers
ran on an in-house HPC digital-twin node, so the fastest loops never contend with the particle-in-cell fleet. No
hardware model or vendor is named.

## Validation standard
Two explicit verdict tiers, never conflated:
- **Closed-on-model**: the criterion holds on the frozen, independently reproduced solves, with any method condition
  stated plainly (for example the 1D3V nature of the stabilizer study, the reduced-order treatment of the power balance,
  and the geometric exactness of the flux-conservation law).
- **Closed-demonstrated**: the named retirement test has measured the criterion on hardware.

The kinetic-stabilizer suppression is closed-on-model by the hybrid particle-in-cell study, with the analytic threshold
returning the same onset independently; the mirror-ratio optimum by the verified reduced-order evaluator; and the
expander floor by the exact inverse-law integration (the 60 field-line samples collapse onto a single line, recovering
the floor to four significant figures, 1447.04x). The two-dimensional kinetic confirmation of the stabilizer is carried
as the open refinement (see the honest gate).

## The honest gate
1. **Dimensionality.** The stabilizer growth rates are from a 1D3V electromagnetic hybrid particle-in-cell model, which
   resolves the parallel-propagating anisotropy microstability channel but not the full two-dimensional plug geometry,
   and in particular not the good-curvature MHD interchange and ballooning role a kinetic stabilizer also plays. A
   two-dimensional kinetic confirmation of the suppression and of the MHD role is the single open refinement; it
   strengthens an already monotonic and complete one-dimensional result rather than reopening it.
2. **Absolute magnitudes.** The absolute growth-rate magnitudes are model-dependent lower bounds (finite resistivity,
   coarse cell spacing, single seed), while the relative f_s trend, computed with identical numerics across the four
   runs, is the robust deliverable.

## Firewall (public-safe by construction)
This package is the **public physics evidence set**. Redaction applied:
1. **Column-level.** Internal working annotations, compute-environment hardware detail, intellectual-property framing,
   and financials are dropped; only serial, layer, domain, title, and verdict are published. Compute descriptions are
   kept qualitative ("a GPU high-performance-computing campaign"), with no hardware model or vendor named and no
   compute-cost information.
2. **Scope-level.** The burner (Aegis and MetroVolt) is the power machine and carries the engineering-gain story; the
   breeder (Hyperion) is a separate machine with a fuel mission and makes no net-electricity claim. The two magnets that
   appear here, the burner plug coil (26.49 T) and the breeder centrepost (16.84 T), are kept explicitly distinct, never
   conflated. No supply-chain, blueprint, or roadmap content beyond the public canon timeline appears; economics is
   reported separately and is not part of this deposit. The product lines are named by function throughout.

`scripts/KFE-067_verify_canon.py` asserts the public canon is present and the competing-interests line is exact.

## Changelog v1 -> v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract, banded-pill results
  scorecard, dark/light, print-clean, table of contents, page-per-section PDF.
- **Live data:** the kinetic-stabilizer scan, the mirror-ratio scan, the expander floor, the two-magnet comparison and
  the gate roster are shipped as CSV/JSON and rendered as inline figures regenerated from data.
- **Interlinking:** DataCite `relatedIdentifiers` to the register, the Aegis housing, the plug coil, the direct
  converter, the design-space mapping, the DCLC microstability study, the sloshing-ion potential, and the end-cell,
  expander and halo study; a human-readable `KFE-067_RELATED.md`.
- **KODEX married in:** code family linked at github.com/KronosFE/kronos-ml with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal, and a
  canon verifier.
- **Byline:** resolved to the authoritative authors of the deposit record (P. I. Ford and G. L. Kulcinski).
