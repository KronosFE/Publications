# Provenance & validation, KFE-095

## Source of the numbers
Every value in this record is a **frozen public-canon anchor**, carried verbatim from the Kronos public freeze with its
serial attached. The record does not re-derive physics; it holds each anchor exactly and records the code that produced
it and the conditions that make it hold. The breeder design point is the frozen negative-triangularity Hyperion operating
point (I_p 9.66 MA, Q 3.076, P_fus 85.04 MW, major radius 1.20 m, minor radius 0.48 m, aspect ratio 2.5, elongation 2.0,
triangularity -0.30, on-axis field 8 T, centrepost peak field 16.84 T). The burner design point is the frozen D-3He
tandem-mirror operating point (engineering gain Q_E 1.318, parasitic-neutron fraction 5.44 percent, direct-energy-
conversion efficiency 0.49, plug-coil peak field 26.49 T). The global-UQ anchors are the breeder ensemble (mean Q 3.85,
standard deviation 4.21, P5 to P95 1.34 to 8.51; mean P_fus 85.5 MW; tritium 3.86 kg/yr; normalised beta 1.53;
KX-L1-A5), the burner ensemble (mean Q_E 1.317, median 1.304, P5 to P95 1.11 to 1.56; P(Q_E>1) = 1.0; mean f_n 5.39
percent; ion confining potential 246.0 keV; KX-L1-A5-BU), and the variance-based sensitivity ranking (breeder first-order
Sobol S1(H98) 0.885, total effect 0.905, HX-03; burner Pearson r(Q_E, core beta) 0.93, KX-L1-A5-BU).

## How the evidence was produced
Each anchor names the code that produced it. The public code stack for the global UQ:

| Domain | Code | Role |
|--------|------|------|
| Breeder evaluator | evaluate_breeder (0-D power/particle balance) | vectorised reduced-order evaluator closed at the frozen breeder configuration; returns Q, P_fus, tritium rate, normalised beta for a batch of samples in one call |
| Burner evaluator | solve_mirror (tandem-mirror power balance) | vectorised reduced-order evaluator at the frozen burner operating point; returns Q_E, P_fus, f_n and the ion confining potential |
| Sampler | Latin-hypercube sampler with rank-correlation control | one draw per equal-probability bin per input; the distribution-free Iman-Conover transform imposes rank correlation where warranted (inputs treated as independent here, the conservative default) |
| Sensitivity | Saltelli/Jansen radial-design Sobol estimator; Pearson screen | first-order and total-effect indices at a cost of N_b(d+2) evaluations; the pole-like breeder gain is winsorised at its 99th percentile for variance stabilisation; bootstrap confidence intervals |

The reduced-order evaluators are themselves calibrated against the higher-fidelity codes of the Kronos campaign: the
confinement prior on the H98 multiplier inherits from the nonlinear-gyrokinetic negative-triangularity result (CGYRO,
cross-checked by quasilinear TGLF), and the tritium-breeding-factor prior inherits from the CAD-faithful OpenMC
neutronics and its nuclear-data uncertainty budget. Propagating those calibrated priors through the fast 0-D evaluators
is the multi-fidelity structure the Monte-Carlo layer exploits: expensive codes fix the priors once, cheap evaluators
propagate them tens of thousands of times. The two 40,000-sample ensembles and the Saltelli design ran on a GPU
high-performance-computing campaign. No hardware model or vendor is named, and no economic quantity is computed anywhere
in the pipeline.

## Validation standard
Two explicit verdict tiers, never conflated:
- **Reproduced / demonstrated**: the result holds on the frozen, regenerable ensembles (both anchor-interior findings,
  the burner breakeven exceedance, the variance-based driver ranking, the Pearson screen, and the independent
  freeze-confidence ensemble FREEZE-CONF).
- **Deferred / carried-open**: the honest-gate analyses that bound the burner result (the unfrozen-plug Sobol analysis
  HX-05, the recirculation-resolved net-power UQ AG-DR-02, and the central-cell transport study BU-L2-A6).

Reproducibility is enforced by a fixed seed (20260726) matching the register node, so each 40,000-sample ensemble is
bit-for-bit regenerable; no evaluations failed in either run. The reconstruction reproduces the frozen register summary
statistics to within Monte-Carlo error on every quantity: the breeder anchor evaluates to Q 3.075 at nominal inputs
against the frozen 3.076, the Saltelli estimate returns a first-order index of about 0.92 against the frozen HX-03 value
0.885, and the burner exceedance P(Q_E>1) = 1.0 is recovered exactly. At N = 40,000 the relative standard error on each
reported mean is below 0.1 percent for P_fus, normalised beta, Q_E and the ion confining potential, and below 0.6 percent
for the heavy-tailed breeder gain.

## The honest gate
1. **Fixed plug density.** The 40,000-sample burner ensemble holds the plug-to-central density ratio at its design value
   and excludes central-cell radial transport; under that condition core beta is the sole leading driver (r 0.93) and
   P(Q_E>1) = 1.0.
2. **Unfrozen plug density (HX-05).** When the plug density is unfrozen, a separate Sobol analysis makes the plug-density
   ratio the first-order driver (S1 about 0.41), interacting strongly with core beta (total effect about 0.87); the plug
   density is therefore treated as a tightly regulated requirement rather than a free input.
3. **Recirculation-resolved net power (AG-DR-02).** Allowing the plug density to vary and accounting for the full
   recirculating power returns P(net>0) about 0.73, with the net gain nearer the Q_E = 1 line and its top drivers needing
   specification margin. The fixed-plug engineering-gain conclusion is robust; the two statements are complementary, and
   the closure is developed in the companion burner paper (KFE-068). The central-cell transport study (BU-L2-A6) is the
   dedicated follow-on that widens the burner priors.

## Firewall (public-safe by construction)
This package is the **public UQ evidence set**. Redaction applied:
1. **Column-level.** Internal working annotations, compute-environment hardware detail, intellectual-property framing, and
   financials are dropped; only serial, quantity, value, and verdict are published. Compute descriptions are kept
   qualitative ("a GPU high-performance-computing campaign"), with no hardware model or vendor named and no compute-cost
   information. The affiliation is given as "a family-owned American company" with no address.
2. **Scope-level.** The breeder (Hyperion) is a compact spherical-tokamak neutron source with a fuel mission and no
   net-electricity claim; the burner is the separate D-3He tandem-mirror machine that carries the engineering-gain story.
   The breeder centrepost (16.84 T) and the burner plug coil (26.49 T) are held distinct throughout; no result borrows a
   plug-coil number for the breeder. No supply-chain, blueprint, or roadmap content beyond the public canon timeline
   appears; economics, siting and service-level content are reported separately and are not part of this deposit.

`scripts/KFE-095_verify_canon.py` asserts the public canon is present and the competing-interests line is exact.

## Changelog v1 -> v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract, banded-pill results
  scorecard, dark/light, print-clean, table of contents, page-per-section PDF.
- **Live data:** the Monte-Carlo summary, the priors, the sensitivity ranking and the convergence traces are shipped as
  CSV/JSON and rendered as inline figures regenerated from data.
- **Interlinking:** DataCite `relatedIdentifiers` to the register, the negative-triangularity confinement and
  nuclear-data-UQ priors, the recirculation-resolved burner closure, the optimal-experimental-design and operating-window
  consumers, the verification backbone, and the red-team counterpart; a human-readable `KFE-095_RELATED.md`.
- **KODEX married in:** code family linked at github.com/KronosFE/kronos-ml with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal, and a canon
  verifier.
- **Byline:** resolved to the authoritative authors of the deposit record (P. I. Ford, G. L. Kulcinski).
