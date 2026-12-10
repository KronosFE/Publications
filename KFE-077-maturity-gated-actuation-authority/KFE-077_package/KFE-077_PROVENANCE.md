# Provenance & validation, KFE-077

## Source of the numbers
Every value in this record is a **frozen public-canon anchor**, carried verbatim from the Kronos public freeze with its
serial attached. The record does not re-derive physics; it holds each anchor exactly and records the code that produced
it and the conditions that make it hold. The design point is the Hyperion breeder (Q 3.076, P_fus 85.04 MW, I_p 9.66 MA,
triangularity -0.30, centrepost peak field 16.84 T; BR-SX-10, KX-L1-A15). The governance evidence is the certified
control-barrier clamp (normalised-beta margin below 3.5, 0/150,000 adversarial violations, min h +0.000, 3,000/3,000
unsafe commands intercepted; KX-L1-A13), the calibrated coverage (+/- 3 percent, H_98 posterior 1.007 +/- 0.030;
KX-L1-A14), the equilibrium surrogate (0.139 percent RMS flux error, 0.32 percent operator residual, 2877x; KX-L1-A11),
the anchor-confidence ensemble (40,000 samples, ensemble mean 3.43, P(Q>=3.0) 52 percent; FREEZE-CONF / VV-010), and the
quench-precursor and open-gate pair (AUC 0.992 vs 0.980, 0.089 s vs 3.02 s, SNR 323; KX-L1-A12, and the ~39x neutron
tolerance gap; BR-SX-14).

## How the evidence was produced
Each anchor names the code that produced it. The public code stack:

| Domain | Code | Role |
|--------|------|------|
| Verification and validation | KRONOS_TOOLKIT V&V gate (MMS / GCI / Sobol / PCMM) | code verification by manufactured solutions, solution verification by the grid-convergence index (below 0.4 percent), variance-based sensitivity, and PCMM scoring against the frozen anchors (19/19 reproduced; KX-L1-A6) |
| Core transport | CGYRO Eulerian gyrokinetic-Maxwell, cross-checked by quasilinear TGLF | the negative-triangularity transport that confirms the breeder gain Q 3.076 (BR-SX-10 / HX-17) |
| Equilibrium / shape | physics-informed neural equilibrium operator vs free-boundary FreeGS | the nominal controller's surrogate, 0.139 percent RMS flux error (KX-L1-A11) |
| Neutronics / breeding | OpenMC with DAGMC CAD geometry | CAD-faithful Monte-Carlo neutronics and tritium breeding (VV-006) |
| Offline authority proof | Hamilton-Jacobi reachability with neural-network output bounds | the per-tier whole-set reachability certificate (interval-bound propagation / beta-CROWN closes the learned-controller term) |

The heavy verification, transport, equilibrium and reachability solves ran on a GPU high-performance-computing campaign.
No hardware model or vendor is named, and no economic quantity is computed anywhere in the pipeline.

## Validation standard
Two explicit verdict tiers, never conflated:
- **Closed-on-model**: the criterion holds on the frozen, independently reproduced solves, with any method condition
  stated plainly (for example the forward-invariance guarantee of the gated law, which rests on the clamp being a valid
  control-barrier-function controller for the certified safe set).
- **Closed-demonstrated**: the named retirement test has measured the criterion on hardware.

The forward invariance, the calibrated coverage, the surrogate maturity and the anchor-confidence ensemble are
closed-on-model by the named solvers. The quench detector is demonstrated on synthetic data (converged, not yet
machine-validated), and the in-winding magnetometer tolerance gap is carried as an open item (see the honest gate).

## The honest gate
1. **The law is an architecture, not a controller.** The mapping from maturity to a concrete authority envelope (the
   magnitude, rate and irreversibility functions and the threshold mu*) is design-specific and must be instantiated and
   re-validated per subsystem; a mis-scored maturity axis mis-sets the authority. Closed-loop stability is provided by
   the control-barrier clamp beneath the gate (forward invariance), not by the gate.
2. **One subsystem carries a genuine open gate.** The in-winding nitrogen-vacancy diamond magnetometer that would give
   the magnet twin a local, single-shot quench precursor needs a neutron tolerance about 39 times above the demonstrated
   level (BR-SX-14). The maturity matrix scores it representative on model validation, and the gate holds it to advisory
   authority behind the already-mature fused precursor until an irradiation study closes it.

## Firewall (public-safe by construction)
This package is the **public control-governance evidence set**. Redaction applied:
1. **Column-level.** Internal working annotations, compute-environment hardware detail, intellectual-property framing,
   and financials are dropped; only serial, domain, title, and verdict are published. Compute descriptions are kept
   qualitative ("a GPU high-performance-computing campaign"), with no hardware model or vendor named and no
   compute-cost information. The affiliation is given as "a family-owned American company" with no address.
2. **Scope-level.** The governance law is demonstrated on the breeder (Hyperion), a fuel machine with a neutron
   mission that makes no net-electricity claim; the gain Q 3.076 is a scientific energy gain. The burner (Aegis and
   MetroVolt) is the power machine, and the burner ensemble confidence is held distinct from the breeder. No
   supply-chain, blueprint, or roadmap content beyond the public canon appears; economics, siting and service-level
   content are reported separately and are not part of this deposit. The product lines are named by function throughout.

`scripts/KFE-077_verify_canon.py` asserts the public canon is present and the competing-interests line is exact.

## Changelog v1 -> v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract, banded-pill results
  scorecard, dark/light, print-clean, table of contents, page-per-section PDF.
- **Live data:** the PCMM credibility matrix, the authority envelope, the runtime membership, the gated law under an
  out-of-distribution excursion, the evidence pillars and the capability ladder are shipped as CSV/JSON and rendered as
  inline figures regenerated from data.
- **Interlinking:** DataCite `relatedIdentifiers` to the register, the certified clamp, the model-predictive controller,
  the calibrated-uncertainty layer, the signed-ledger runtime assurance, the out-of-distribution gating, the coupled
  twins, the MLOps stack, the verification-first record, and the licensing thesis; a human-readable `KFE-077_RELATED.md`.
- **KODEX married in:** code family linked at github.com/KronosFE/kronos-ml with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal, and a
  canon verifier.
- **Byline:** resolved to the authoritative authors of the deposit record (P. I. Ford, G. L. Kulcinski).
