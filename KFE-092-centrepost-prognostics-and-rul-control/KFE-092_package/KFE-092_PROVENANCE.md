# Provenance & validation, KFE-092

## Source of the numbers
Every value in this record is a **frozen public-canon anchor**, carried verbatim from the Kronos public freeze with its gate serial
attached. The record does not re-derive physics; it holds each anchor exactly and records the code that produced it and the
conditions that make it hold. Full precision is not claimed beyond the public canon rounding (for example the resolved centrepost
life 0.58 fpy behind 45 cm WC, the bare and shielded fluence rates 2.9e25 and 1.7e23 m^-2 fpy^-1, the conductor break-even
fluences 5.64e22 and 3.82e22 m^-2, the shielded displacement rate 0.0093 to 0.0104 dpa/fpy, the admissible current window 8.779 to
9.656 MA, and the mid-current life recovery 0.46 fpy against 0.21 fpy).

## How the evidence was produced
Each gate names the code that produced it. The physics the estimator is calibrated to is a frozen output of the de-risking
campaign; the real-time estimator is a light layer on top. The public code stack:

| Domain | Code | Role |
|--------|------|------|
| Fast fluence, dpa, breeding | OpenMC + DAGMC | CAD-faithful continuous-energy Monte Carlo on ENDF/B-VIII.0, in a CSG radial model and a full-height twenty-axial-bin 3-D column; the fluence-shield-life map and the shielded displacement rate (BR-L1-A13b, BR-SX-12) |
| Conductor break-even fluence | DFT+U + MD cascades | density-functional-theory-plus-Hubbard-U chain-oxygen-vacancy formation energies and YBCO displacement-cascade molecular dynamics for the un-doped-versus-APC ordering, robust across 4000 Monte-Carlo samples (BR-SX-04) |
| Structure and quench (non-binding) | FE elasticity + quench twin | finite-element elasticity on the real centrepost CAD with graded per-turn pre-compression, and the adiabatic quench/MIITs budget and fused precursor in the magnet-twin analysis (BR-SX-13, BR-SX-14, QS-09, QS-10) |
| RUL posterior | particle filter | a sequential-importance-resampling particle filter approximating the first-passage posterior of the damage trajectory, with the Kalman filter as its linear-Gaussian limit and a dropout-robust variant for sensor loss (SH-043) |
| Out-of-distribution backstop | Mahalanobis + conformal | a Mahalanobis regime score with a distribution-free conformal wrapper; abstains to the conservative physics bound out of distribution, a Simplex runtime-assurance switch (SH-040, SH-073) |
| Fluence surrogate | DeepONet / FNO | a multi-fidelity, physics-informed neural-operator fluence surrogate with a manifold-abstention monitor, run at control latency |
| Design point | KRONOS_TOOLKIT (KODEX) | the frozen design-point anchor set (BR-L1-A13b) |

The prognostic consumes the transport and materials physics but computes none of it in the loop: the fluence is computed, not
inferred, so the physics channel is a genuine model rather than a regression, and the data channel is a correction on it. The
transport, materials and surrogate-training stages ran on a GPU high-performance-computing campaign; the real-time estimator runs
on an in-house edge and verification node. No hardware model or vendor is named, and no compute-cost figure is reported.

## Validation standard
Two explicit tiers, never conflated:
- **Frozen anchor**: a measured de-risking gate reproduced on the independently re-run solver (the fluence-shield-life map, the
  conductor break-even fluence, the admissible current window, the swap cadence).
- **Target**: a pre-registered bar for the real-time layer (the conformal credible-interval coverage SH-073, the out-of-distribution
  abstention SH-040, the dropout-robust estimate SH-043, and the alpha-lambda accuracy, demonstrated on a synthetic run).

One honest open item is carried as a bounded statement: the in-winding damage observable that sharpens the data channel carries an
open neutron-tolerance item, about 39x above the demonstrated diamond-sensor state of the art (BR-SX-14, BR-SXD-05). The framework
is designed so this does not compromise the protective function: on a degraded observable the Mahalanobis gate flags the loss of
support and the estimator falls back to the physics bound. A separate geometry item, a roughly 2 cm radial-budget overrun of the
winding-plus-shield stack (BR-SXD-06), bounds how much shield, and therefore life, is available to the physics channel. Neither
changes the fail-safe behaviour: out of distribution the served estimate is the conservative physics bound.

## Firewall (public-safe by construction)
This package is the **public methods-and-evidence set**. Redaction applied:
1. **Column-level.** Internal working annotations, compute-environment hardware detail, intellectual-property framing, and
   financials are dropped; only serial, domain, role, status, and title are published. Compute descriptions are kept qualitative
   ("a GPU high-performance-computing campaign"), with no hardware model or vendor named.
2. **Scope-level.** No net-electricity claim is made for the breeder; no supply-chain, blueprint, or roadmap content beyond the
   public canon timeline appears; economics is reported separately and is not part of this deposit. The breeder centrepost peak
   field (16.84 T) and the separate D-helium-3 burner plug coil (26.49 T) are kept as the two distinct magnet systems they are and
   are never conflated.

`scripts/KFE-092_verify_canon.py` asserts the public canon is present and the competing-interests line is exact.

## Changelog v1 -> v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract, banded-pill results scorecard,
  dark/light, print-clean, table of contents, page-per-section PDF.
- **Live data:** the frozen anchors, the fluence-shield-life map, the life-spread bases, the conductor break-even fluences and the
  current-window damage rates are shipped as CSV/JSON and rendered as inline figures regenerated from data.
- **Interlinking:** DataCite `relatedIdentifiers` to the centrepost life-limiter, the consumable-centrepost integrity-and-quench
  sibling, the REBCO irradiation and first-principles conductor studies, the out-of-distribution, conformal-abstention and
  neural-operator control-stack methods, and the register; a human-readable `KFE-092_RELATED.md`.
- **KODEX married in:** code family linked at github.com/KronosFE/kronos-ml with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal, and a canon verifier.
