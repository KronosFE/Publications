# Provenance & validation, KFE-096

## Source of the numbers
Every value in this record is a **frozen public-canon anchor**, carried verbatim from the Kronos public freeze with its
serial attached. The record does not re-derive physics; it holds each anchor exactly and records the code that produced
it and the conditions that make it hold. The design point is the frozen negative-triangularity Hyperion operating point
(I_p 9.66 MA, Q 3.076, P_fus 85.04 MW, major radius 1.20 m, minor radius 0.48 m, aspect ratio 2.5, elongation 2.0,
triangularity -0.30, on-axis field 8 T, centrepost peak field 16.84 T). The design-system anchors are the demonstrated
surrogate-accelerated optimiser and calibrated posterior (200 expected-improvement evaluations over the envelope f_G in
0.25 to 0.35, T_i0 in 12 to 18 keV, H_98 in 0.90 to 1.10; the anchor reproduced at (0.30, 15 keV, 1.0); the calibrated
posterior H_98 = 1.007 +/- 0.030 with effective sample size 26 of 200 from a single 5 percent gain observation; the
bound-limited envelope-edge optimum Q = 8.32 at (0.335, 12, 1.1) where P_fus falls to 61 MW; KX-L1-A14), the OED
acceptance test (information-driven selection beats random over 12 replicates; KX-L1-A14), the multi-fidelity
acceptance test (the fused search reaches the same optimum at a small fraction of the single-fidelity high-fidelity
spend; KX-L1-A14), and the burner transfer (40 initial points plus 160 expected-improvement evaluations confirm the
ratified engineering gain Q_E = 1.318; KX-L1-A14-BU). Each figure regenerates byte-for-byte from the archived fixed
seed and evaluation log.

## How the evidence was produced
The record was produced by the KRONOS research toolkit's uncertainty-quantification module (the Gaussian-process,
expected-improvement and calibration engine) driving a hierarchy of physics evaluators of increasing cost.

| Domain | Code | Role |
|--------|------|------|
| Surrogate, acquisition, calibration | KRONOS toolkit uncertainty-quantification module | the Gaussian-process posterior (Cholesky solve), expected-improvement candidate-set acquisition, and importance-sampling / quadrature calibration kernel |
| Cheapest fidelity tier | analytic 0-D power balance | the gain and fusion-power surrogate for the demonstrated 200-evaluation search; the tandem-mirror analogue supplies the burner engineering gain |
| Intermediate fidelity tier | quasilinear TGLF / TGYRO and neural-operator flux surrogates | the reduced-order flux emulators at control latency; the middle level of the multi-fidelity model |
| High-fidelity truth tier | nonlinear CGYRO gyrokinetics | the truth level that sets the negative-triangularity confinement fixing H_98, rationed by the acquisition and multi-fidelity rules |

Integrated-modelling glue follows the OMFIT pattern. The reduced-order transport surrogate is validated against the
nonlinear-gyrokinetic ground truth from CGYRO. The surrogate, optimisation and calibration runs ran on a GPU
high-performance-computing campaign. No hardware model or vendor is named, and no economic quantity is computed anywhere
in the pipeline.

## Validation standard
Two explicit verdict tiers, never conflated:
- **Demonstrated / reproduced**: the criterion holds on the frozen, independently reproduced kernels (the 200-evaluation
  optimiser and reproduced anchor, the calibrated posterior, the exploration-edge result, the OED-versus-random
  acceptance test, the multi-fidelity cost acceptance test, and the burner transfer).
- **Acceptance-gated / engineering-sequence**: the joint multi-parameter calibration is built to the demonstrated kernel
  patterns and carried by the same machinery, but its identifiability and parameter-correlation structure must be
  established run by run; it is the follow-on, not an in-scope claim.

Verification is by fixed-seed reproducibility: every figure regenerates byte-for-byte from the archived seed and
evaluation log, and the box optimum found by the optimiser coincides with the operating point returned by the
independent physics-closure search, in the spirit of the campaign's verification-first protocol.

## The honest gate
1. **Single-parameter calibration.** The demonstrated calibration recovers a single physics parameter (the confinement
   multiplier H_98), chosen because the companion global-sensitivity study identifies it as the breeder's dominant
   driver.
2. **The joint extension.** The joint multi-parameter calibration (H_98 together with the density and temperature
   peaking, impurity content and confinement-scaling coefficients) generalises to a vector without new method, but the
   posterior then lives on a higher-dimensional manifold whose identifiability and correlation structure must be
   established run by run.
3. **Bounded priors.** Unconstrained search leaves the operating regime (Q = 8.32 at the box edge, P_fus 61 MW), which
   is why the operating point is set by calibration to the anchor and not by maximisation of gain. The objective encodes
   the design intent, not a proxy for it.

## Firewall (public-safe by construction)
This package is the **public design-system evidence set**. Redaction applied:
1. **Column-level.** Internal working annotations, compute-environment hardware detail, intellectual-property framing,
   and financials are dropped; only serial, machine, domain, title and verdict are published. Compute descriptions are
   kept qualitative ("a GPU high-performance-computing campaign"), with no hardware model or vendor named and no
   compute-cost information. The affiliation is given as "a family-owned American company" with no address.
2. **Scope-level.** The breeder (Hyperion) is the machine the design system is anchored to, with a fuel mission and no
   net-electricity claim; the same Bayesian kernel closes the loop on the separate D-3He tandem-mirror burner, which
   carries its own frozen anchors (engineering gain 1.318, neutron fraction 5.44 percent, direct-conversion efficiency
   0.70 (design basis; 0.49 floor), plug field 26.49 T). The breeder centrepost (16.84 T) and the burner plug coil (26.49 T) are held distinct
   throughout; no breeder result borrows a plug-coil number. No supply-chain, blueprint, or roadmap content beyond the
   public canon timeline appears; economics are reported separately and are not part of this deposit. The product lines
   are named by function throughout.

`scripts/KFE-096_verify_canon.py` asserts the public canon is present and the competing-interests line is exact.

## Changelog v1 -> v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract, banded-pill results
  scorecard, dark/light, print-clean, table of contents, page-per-section PDF.
- **Live data:** the Bayesian-optimisation convergence, the calibration posterior, the OED-versus-random ensemble, the
  multi-fidelity cost study, the calibration-robustness sweep and the burner transfer are shipped as CSV/JSON and
  rendered as inline figures regenerated from data.
- **Interlinking:** DataCite `relatedIdentifiers` to the register, the negative-triangularity confinement physics, the
  Greenwald-fraction density limit, the neural-operator flux surrogates, the four coupled digital twins, the calibrated-
  uncertainty safety layer, the global-sensitivity ranking and the verification-first protocol; a human-readable
  `KFE-096_RELATED.md`.
- **KODEX married in:** code family linked at github.com/KronosFE/kronos-ml with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal, and a canon
  verifier.
- **Byline:** resolved to the authoritative author of the deposit record (P. I. Ford, single author).
