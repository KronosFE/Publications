# Provenance & validation, KFE-105

## Source of the numbers
Every value in this record is a **frozen public-canon anchor**, carried verbatim from the Kronos public freeze with its gate
serial attached. The record does not re-derive physics; it holds each anchor exactly and records the code that produced it and the
conditions that make it hold. Full precision is not claimed beyond the public canon rounding (for example the ion-scale fluxes 37.2
and 64.2 gyro-Bohm, the ETG fluxes 23.4 and 110.7, the flux-matched confinement tau_E = 0.410 s with H98 approx 0.94, the
byte-exact linear growth rate gamma = +0.3179, and the Dimits knee at a/L_T = 2.0 to 2.3 with the operating point at 1.30).

## How the evidence was produced
The accepted standard of proof in gyrokinetic transport is not a single well-converged run but agreement between two codes of
different fidelity and different numerical construction. This record pairs a reduced quasilinear model, cheap enough to run inside
a control loop, with a first-principles nonlinear simulation that is not. The public code stack:

| Role | Code | What it produced |
|------|------|------------------|
| First-principles reference | CGYRO (nonlinear) | the saturated ion- and electron-scale gyro-Bohm heat fluxes (BR-L2-A1c, REG-P13), at the real deuterium mass ratio mu = 3672 for the ion scale and the standard reduced mu = 400 for the electron scale |
| Spectrum reference | CGYRO (linear) | the cross-scale growth-rate spectrum gamma(k_y) and the byte-exact bundled benchmark reg01 (BR-L2-A18, BR-L2-A18b, BR-L2-A18c) |
| Fast quasilinear transport | TGLF + TGYRO | the flux-matched profiles, the energy confinement tau_E and H98 on the identical config-22021 case (BR-L2-A17, BR-L1-A11) |
| Neoclassical closure | NEO | the neoclassical contribution Q_neo in the TGYRO flux-matching residual |
| Design point and harness | KRONOS_TOOLKIT (KODEX) | the frozen design-point anchor set and the cross-validation harness (BR-L1-A11) |

Both codes are evaluated on the identical frozen negative-triangularity design case, a local Miller equilibrium extracted at
mid-radius (rho = 0.6) from the breeder toolkit anchor config-22021 (BR-L2-A17). The positive-triangularity comparator reverses
only the triangularity sign, delta = -0.30 to +0.30, with every other input held fixed, so the comparison isolates the shaping as
the sole difference between the two branches. Nonlinear fluxes are reported only after they saturate (a time average over a
statistically stationary window); convergence was established against radial box size, binormal and radial resolution,
velocity-grid resolution and time step, and BR-L2-A1c notes that an earlier larger apparent suppression reflected a not-yet-
saturated positive-triangularity comparator, exactly the artifact a convergence protocol must remove. The whole set is carried
inside a formal verification-and-validation suite (method-of-manufactured-solutions, grid-convergence index, Sobol sensitivity and
the predictive-capability maturity model) that passes all 19 of its frozen anchors across the breeder and burner (KX-L1-A6). All
gyrokinetic computation was performed on a GPU high-performance-computing campaign; the reduced-order quasilinear and
flux-matching layers (TGLF, TGYRO, NEO) and the verification harness ran on an in-house verification node. No hardware model or
vendor is named, and no compute-cost figure is reported.

## Validation standard
Two explicit verdict tiers, never conflated:
- **Reproduced**: the quantity is re-run on the frozen, independently constructed solver and matched, with any method condition
  stated plainly (for example the ion-scale suppression quoted only at the converged, saturated value).
- **Deferred**: a named confirming or strengthening calculation that is openly flagged and not yet a completed production number.

The cross-validation is cast as a formal agreement test on the suppression fraction S = 1 - X_NT/X_PT: the two codes agree on the
sign of S (both find negative triangularity quieter) and on its magnitude within the pre-registered design band, with the
acceptance test sgn(S_QL) = sgn(S_NL) > 0 and S_NL in [0.40, 0.45] for the ion-scale channel (BR-L2-A1c) and the profile-level
corroboration H98 approx 0.94 (BR-L1-A11). Three open items are carried as honest, bounded statements. First: the flux-driven
TGYRO solution shows negative-triangularity-marginal limit-cycle behaviour with a converged residual of 0.61 (BR-L1-A11), a
registered wrinkle in the flux-matching and the single honest gate on the transport-level statement. Second: the two-code
agreement is established on a local mid-radius (rho = 0.6) equilibrium, and extending the byte-exact cross-check across the full
radial profile is the designated confirming step. Third: the ETG fluxes use the standard reduced mass ratio mu = 400 while the ion
scale is at real mass mu = 3672; a fully coupled multi-scale run at real mass would strengthen the result. None of these changes
the conclusion: the two codes agree on the sign, magnitude and robustness of the suppression.

## Firewall (public-safe by construction)
This package is the **public computational evidence set**. Redaction applied:
1. **Column-level.** Internal working annotations, compute-environment hardware detail, intellectual-property framing, and
   financials are dropped; only serial, machine, layer, domain, title and verdict are published. Compute descriptions are kept
   qualitative ("a GPU high-performance-computing campaign"), with no hardware model or vendor named.
2. **Scope-level.** The breeder is a neutron source and tritium breeder; its gain Q = 3.076 and fusion power 85.04 MW are fusion
   performance, never net electricity, and no net-electricity claim is made. No supply-chain, blueprint, or roadmap content beyond
   the public canon timeline appears; economics is reported separately and is not part of this deposit. The on-axis field (8.0 T)
   and the peak centrepost field (16.84 T) are kept as the two distinct magnet systems they are, and the breeder centrepost and the
   burner plug coil are never conflated.

`scripts/KFE-105_verify_canon.py` asserts the public canon is present and the competing-interests line is exact.

## Changelog v1 -> v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract, banded-pill results scorecard,
  dark/light, print-clean, table of contents, page-per-section PDF.
- **Live data:** the frozen anchors, the ion and electron-scale fluxes, the ETG ladder, the Dimits stiffness curve, the linear
  spectrum, the collisionality and finite-beta scans, and the cross-validation summary are shipped as CSV/JSON and rendered as
  inline figures regenerated from data.
- **Interlinking:** DataCite `relatedIdentifiers` to the nonlinear-physics companion, the control-latency surrogate it enables,
  the neoclassical baseline, the ELM-free pedestal edge complement, the certified-control stack it underwrites, and the register; a
  human-readable `KFE-105_RELATED.md`.
- **KODEX married in:** code family linked at github.com/KronosFE/kronos-ml with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal, and a canon verifier.
