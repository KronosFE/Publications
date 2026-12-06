# Provenance & validation, KFE-088

## Source of the numbers
Every value in this record is a **frozen public-canon anchor**, carried verbatim from the Kronos public freeze with its
serial attached. The record does not re-derive physics or control results; it holds each anchor exactly and records the
code that produced it and the conditions that make it hold. The design point is the frozen negative-triangularity
Hyperion operating point (I_p 9.66 MA, Q 3.076, P_fus 85.04 MW, major radius 1.20 m, minor radius 0.48 m, aspect ratio
2.5, elongation 2.0, triangularity -0.30, on-axis field 8 T, centrepost peak field 16.84 T), at which the controller
holds a normalised beta of 1.532, deep inside the certified safe set whose ceiling is the pressure-limited stability
boundary beta_N 3.5. The safe-learning anchors are the control-barrier demonstration (peak beta_N 3.500 shielded against
4.200 unshielded, minimum barrier value +0.000 against -0.700, 0 against 50 limit crossings over 100 steps, realised
actuation band 1.061 to 1.250 against an available floor 0.5; KX-L1-A13), the calibrated exploration bound (confinement
posterior H_98 1.007 +/- 0.030, effective sample size 26 of 120, from a 200-evaluation surrogate Bayesian optimisation
that reproduces Q 3.076 and reports a bound-limited best-so-far 8.316; KX-L1-A14), and the formal verification suite
(19/19 anchors cleared byte-for-byte; KX-L1-A6).

## How the evidence was produced
Each anchor names the code that produced it, a named module of the KRONOS toolkit, independently re-tested and reproduced:

| Domain | Module | Role |
|--------|--------|------|
| Control analysis (CBF) | KRONOS toolkit control-analysis module | synthesises the reduced beta_N state-space plant, the barrier h and the minimal-intervention projection quadratic program, and runs the 100-step shielded and unshielded exploration campaigns (beta_N 3.500 vs 4.200, min h +0.000, 0 vs 50 crossings, u in [1.061, 1.250]) |
| Uncertainty quantification | KRONOS toolkit uncertainty-quantification module | surrogate-accelerated Bayesian optimisation over a Gaussian-process surrogate (200 evaluations) and the approximate-Bayesian-computation calibration that returns the confinement posterior H_98 1.007 +/- 0.030 |
| Verification | KRONOS toolkit verification module | formal verification-and-validation suite: method of manufactured solutions, grid-convergence index, Sobol global sensitivity, PCMM maturity scoring; clears 19/19 anchors |
| Digital twin | neural-operator surrogate twin | an operator-learning transport emulator and a neural equilibrium reconstruction that let the twin run faster than the plant, trained with a physics-informed penalty that enforces the critical-gradient threshold |

The deterministic control-barrier quadratic-program filter, the hash-chained digital operator logbook (serial SH-063) and
the multi-rate orchestrator run on the in-house high-performance digital-twin node, so that the fastest protective loop
never contends with the training fleet. The heavy training and twin rollouts ran on a GPU high-performance-computing
campaign. No hardware model or vendor is named, and no economic quantity is computed anywhere in the pipeline.

## Validation standard
Two explicit verdict tiers, never conflated:
- **Reproduced / realised**: the criterion holds on the frozen, independently reproduced closed-loop campaign (the
  forward-invariance guarantee, the bounded authority, the calibrated bound, the verification suite), or is realised now
  in architecture or hardware (the Simplex runtime-assurance wrapper and the actuator-independent hardware trip).
- **Deferred**: a named confirming step or a reduced-level caveat that has not yet been discharged on the full system
  (grounding the override reward in the live operator logbook; the input-to-state-stability certificate as a promotion
  prerequisite; the extension of the forward-invariance certificate to the full coupled equilibrium-transport plant).

Reproducibility is enforced by a fixed global seed (20260726) and deterministic splits, so that the closed-loop
sequence, the optimisation trace and the posterior regenerate.

## The honest gate
1. **The override reward is twin-synthetic for now.** It is at present shaped from twin-synthetic operator corrections;
   grounding it in the accumulating live operator logbook is the one confirming step, and the natural first use of
   operating experience as it accrues.
2. **A reduced, one-dimensional demonstration.** The demonstrated beta_N dynamics are a one-dimensional,
   design-point-anchored surrogate; the forward-invariance certificate is proven at that reduced level over 100
   explicit-Euler steps, and its extension to the full coupled equilibrium-transport plant is the companion
   reference-governor MPC and four-twin work.
3. **The ISS certificate is a promotion prerequisite.** The closed-loop input-to-state-stability certificate is stated as
   a promotion prerequisite and is to be verified at the reduced level before it is required on the full coupled plant;
   unlike forward invariance, it is not among the runtime properties demonstrated here.

The safety shield that makes exploration safe to run, and the Simplex and hardware floors beneath it, are demonstrated or
hardware-realised now, independent of all three steps.

## Firewall (public-safe by construction)
This package is the **public safe-learning evidence set**. Redaction applied:
1. **Column-level.** Internal working annotations, compute-environment hardware detail, intellectual-property framing, and
   financials are dropped; only serial, domain, title, and verdict are published. Compute descriptions are kept
   qualitative ("a GPU high-performance-computing campaign"), with no hardware model or vendor named and no compute-cost
   information. The affiliation is given as "a family-owned American company" with no address.
2. **Scope-level.** The safe-learning design is a cross-cutting control method, demonstrated here on the breeder pressure
   limit. The breeder (Hyperion) is a fuel-mission machine with no net-electricity claim; the burner (Aegis and MetroVolt)
   is a separate machine. The breeder centrepost and the burner plug coil are held distinct throughout; no result borrows
   a plug-coil number. No supply-chain, blueprint, or roadmap content beyond the public canon timeline appears; economics,
   siting and service-level content are reported separately and are not part of this deposit.

`scripts/KFE-088_verify_canon.py` asserts the public canon is present and the competing-interests line is exact.

## Changelog v1 -> v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract, banded-pill results
  scorecard, dark/light, print-clean, table of contents, page-per-section PDF.
- **Live data:** the closed-loop exploration trajectory and crossings, the realised actuation band, the confinement
  posterior and the Bayesian-optimisation trace, the safe-learning cluster and the acceptance contract are shipped as
  CSV/JSON and rendered as inline figures regenerated from data.
- **Interlinking:** DataCite `relatedIdentifiers` to the register, the certified control-barrier safety filter, the
  maturity-gated authority, the reference-governor MPC, the calibrated-uncertainty and out-of-distribution layers, the
  signed-ledger runtime assurance, the cross-machine transfer, the gated-promotion backbone, the human-machine layer and
  operator logbook, the Bayesian optimal-experimental-design engine, and the AI and quantum-control foundation; a
  human-readable `KFE-088_RELATED.md`.
- **KODEX married in:** code family linked at github.com/KronosFE/kronos-ml with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal, and a canon
  verifier.
- **Byline:** resolved to the authoritative authors of the deposit record (P. I. Ford, G. L. Kulcinski).
