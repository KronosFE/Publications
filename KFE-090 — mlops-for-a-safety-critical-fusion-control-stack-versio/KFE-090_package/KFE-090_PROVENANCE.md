# Provenance & validation, KFE-090

## Source of the numbers
Every value in this record is a **frozen public-canon anchor**, carried verbatim from the Kronos public freeze with its
serial attached. The record does not re-derive physics; it holds each anchor exactly and records the code that produced
it and the conditions that make it hold. The design point is the frozen negative-triangularity Hyperion operating point
(I_p 9.66 MA, Q 3.076, P_fus 85.04 MW, major radius 1.20 m, minor radius 0.48 m, aspect ratio 2.5, elongation 2.0,
triangularity -0.30, on-axis field 8 T, centrepost peak field 16.84 T). The operations anchors are the frozen-anchor
reproduction (19 of 19 anchors reproduced by the reduced-order engine, KX-L1-A10; the same 19 of 19 cleared by the
independent formal MMS/GCI/Sobol/PCMM verification suite, KX-L1-A6; byte-for-byte within tolerance under configuration
22021 for the breeder and M-45 for the burner, bit-stable across three environments), the physics-loss-balanced
equilibrium surrogate (RMS psi 0.139 percent of range vs a free-boundary Grad-Shafranov solver, operator residual
0.32 percent, prior unbalanced attempt 1.79 percent, inference 0.87 ms vs about 2.5 s, 2877x; KX-L1-A11), the learned
ensemble estimator (AUC 0.980 above single channels 0.917 and 0.977, approaching the matched-filter fusion ceiling
0.9917, TPR 0.729 at 1 percent FPR; KX-L1-A12), and the Bayesian-optimisation calibration (ABC confinement posterior
H98 1.007 plus or minus 0.030 over 200 evaluations, effective sample size about 26 of 120; the bound-limited corner
Q 8.316 at P_fus 61.37 MW; KX-L1-A14). The lineage, ledger and data-contract properties are the engineering serials
KFE-CF-SH-128 (traceability), KFE-CF-SH-129 (reproducible-by-hash), KFE-CF-SH-133 (signed ledger) and KFE-CF-SH-135
(bit-stability).

## How the evidence was produced
Each anchor names the code that produced it. The public code stack:

| Domain | Code | Role |
|--------|------|------|
| Free-boundary reference | FreeGS / FreeGSNKE free-boundary Grad-Shafranov solver | ground-truth equilibria; the about 2.5 s solve the surrogate replaces |
| Transport / neutronics reference | CGYRO gyrokinetic solver; OpenMC Monte-Carlo neutronics | transport reference and breeding / activation anchors |
| Reduced-order anchor engine | KRONOS toolkit reduced-order engine (KX-L1-A11/A12) | the anchor map the gate evaluates; physics-informed surrogate and graph estimator |
| Formal verification | KRONOS-toolkit verify (KX-L1-A6) | MMS / GCI / Sobol / PCMM; the formal predicate the gate requires |
| Bayesian optimisation + calibration | KRONOS-toolkit uq (KX-L1-A14) | Gaussian-process expected-improvement optimiser and approximate-Bayesian calibration |

The heavy training and sweep solves ran on a GPU high-performance-computing campaign. No hardware model or vendor is
named, and no economic quantity is computed anywhere in the pipeline.

## Validation standard
Two explicit verdict tiers, never conflated:
- **Demonstrated / constructed**: the criterion holds on the frozen, independently reproduced solves (the frozen-anchor
  reproduction, the formal verification suite, the equilibrium surrogate, the learned ensemble and the calibration), or
  is constructed on a demonstrated result (the lineage traceability, the reproducible-by-hash property and the signed
  ledger).
- **Artifact / roadmap**: the Bayesian-optimisation corner is a reported bound-limited artifact, not a promoted result;
  on-plant integration and the fleet-scale frontier (fleet learning, certified adversarial robustness, independent
  red-team) are named roadmap items, not built capabilities.

Reproducibility is enforced by a fixed seed (20260726), deterministic train/validation splits, a pinned
collective-reduction order, and bit-stable reproduction across three environments: the in-house HPC node, the GPU
high-performance-computing campaign, and a cold-reproduction environment stood up from the manifest alone. For the
detection benchmark, an independently re-derived matched filter reproduced the frozen figure to five significant figures
(area under curve 0.99166 against the archived 0.99165), a separate-implementation reproduction rather than a re-run of
the same code.

## The honest gate
1. **On-plant integration is the one remaining step.** The pipeline and every component are demonstrated on the campaign
   and in simulation; integration with the operational-technology network (streaming ingest from live diagnostics, a
   canary on real pulse data, fleet-scale scheduling) inherits the frozen-anchor predicate, the bit-stability requirement
   and the drift/rollback loop unchanged, rather than re-opening the safety argument.
2. **The Bayesian-optimisation corner, stated plainly.** The 200-evaluation optimum (Q 8.316 at reduced P_fus 61.37 MW)
   sits on the prior bounds and raises gain only by cutting auxiliary power faster than fusion power, at lower absolute
   output. The pipeline flags it as a bound-limited artifact and the ratified anchor (Q 3.076, P_fus 85.04 MW) stands.
3. **The fleet-scale frontier is roadmap, not result.** Federated fleet learning, certified adversarial robustness as an
   additional promotion conjunct, and an independent replication-and-red-team program are named rather than claimed.
   None bears on the demonstrated gate.

## Firewall (public-safe by construction)
This package is the **public operations evidence set**. Redaction applied:
1. **Column-level.** Internal working annotations, compute-environment hardware detail, intellectual-property framing,
   and financials are dropped; only serial, domain, component, and verdict are published. Compute descriptions are kept
   qualitative ("a GPU high-performance-computing campaign"), with no hardware model or vendor named and no compute-cost
   information. The affiliation is given as "a family-owned American company" with no address.
2. **Scope-level.** The breeder (Hyperion) is the machine this control stack serves, with a fuel mission and no
   net-electricity claim; the burner (Aegis and MetroVolt) is a separate machine. The breeder centrepost and the burner
   plug coil are held distinct throughout; both appear in the 19-anchor set but no result conflates them. No
   supply-chain, blueprint, or roadmap content beyond the public canon timeline and the honest-gate posture appears;
   economics, siting and service-level content are reported separately and are not part of this deposit. The product
   lines are named by function throughout.

`scripts/KFE-090_verify_canon.py` asserts the public canon is present and the competing-interests line is exact.

## Changelog v1 -> v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract, banded-pill results
  scorecard, dark/light, print-clean, table of contents, page-per-section PDF.
- **Live data:** the frozen-anchor reproduction, the equilibrium surrogate and detection decks, the component-acceptance
  and calibration data are shipped as CSV/JSON and rendered as inline figures regenerated from data.
- **Interlinking:** DataCite `relatedIdentifiers` to the register, the AI and quantum-control foundation, the certified
  clamp and the maturity-gated authority policy, the surrogates promoted, the digital twins and controller fed, the
  calibrated-uncertainty and runtime-assurance layers, the safe-reinforcement-learning loop, the diagnostic suite, the
  optimisation backbone, and the verification-first provenance catalogue; a human-readable `KFE-090_RELATED.md`.
- **KODEX married in:** code family linked at github.com/KronosFE/kronos-ml with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal, and a canon
  verifier.
- **Byline:** the single author of the deposit record (P. I. Ford).
