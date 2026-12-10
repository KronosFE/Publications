# Provenance & validation, KFE-065

## Source of the numbers
Every value in this record is a **frozen public-canon anchor**, carried verbatim from the Kronos public freeze with its
gate serial attached. The record does not re-derive physics; it holds each anchor exactly and records the code that
produced it and the conditions that make it hold. Full precision is not claimed beyond the public canon rounding (for
example the MHD operating pressure beta_c 0.55 at a factor 1.82 below the beta = 1 ideal limit; the DCLC warm-fill
threshold 5.9 to 6.25 percent = 1/16; the AIC normalised growth rate 0.037 +/- 0.003; the ambipolar potential
e phi_c/T_e = ln 16 = 2.77 and the plug design potential 248.75 keV; the global-UQ engineering gain 1.317 +/- 0.14 at
P(Q_E>1) 1.000; and the gyro-Bohm sideways confinement time about 0.35 s at rho_* about 1/144).

## How the evidence was produced
Each gate names the code that produced it. The public code stack for the central-cell stability and transport gates:

| Domain | Code | Role |
|--------|------|------|
| DCLC / AIC microstability | electromagnetic particle-in-cell (WarpX-class), with a Smilei-class cross-check | velocity-space branches; AIC growth rate flat at 0.037 +/- 0.003, four of four fits R^2 >= 0.987 |
| DCLC zero-growth threshold | kinetic-dispersion solver | the complex root of the loss-cone plus warm-Maxwellian distribution; warm-fill crossing near 5.9 percent |
| Central-cell radial transport | bounce-averaged Fokker-Planck / gyrokinetic mirror solver | cross-field heat flux; gyro-Bohm sideways confinement time about 0.35 s, rho_* about 1/144 |
| Interchange / beta-limit | burner de-risk reduced-MHD chain | flute integral and ballooning eigenproblem; beta_c 0.55 a factor 1.82 below beta = 1, lambda_min > 0 |
| Global UQ | KRONOS_TOOLKIT UQ driver on the 0-D mirror balance | 40,000-sample Monte-Carlo; Q_E 1.317 +/- 0.14, P(Q_E>1) 1.000, 0 failed, dominant driver beta_c at rank correlation 0.93 |

The heavy PIC scans and the gyrokinetic transport ran on a GPU high-performance-computing campaign; the reduced-order
dispersion, the analytic MHD chain and the Monte-Carlo UQ were cross-checked against the kinetic codes, so that no
reduced result enters the stability record without a reference-code check. No hardware model or vendor is named.

## Validation standard
Two explicit verdict tiers, never conflated:
- **Closed-on-model**: the criterion holds on the frozen, independently reproduced solves, with any method condition
  stated plainly (for example the 1D3V reduced-geometry of the plug PIC runs, the Boltzmann closure standing in for the
  self-consistent kinetic plug-potential formation, the reduced gyro-Bohm/Bohm treatment of radial transport).
- **Closed-demonstrated**: the named retirement test has measured the criterion on hardware.

The MHD interchange/ballooning gate, the DCLC threshold, the AIC map, the ambipolar potential and the global robustness
are closed-on-model by the verified solves; the central-cell radial transport, the residual AIC branch and the
central-cell equilibrium are carried as open items (see the honest gate).

## The honest gate
1. **The central-cell radial (cross-field) transport model is a reduced gyro-Bohm/Bohm closure**, not a converged
   nonlinear turbulence calculation, and it is deliberately excluded from the global UQ (which held the plug-density
   ratio fixed and excluded radial transport). It is being finalised against the central-cell radial-transport
   controller (BU-L2-A6). The large scale separation rho_* about 1/144 places the sideways loss two orders of magnitude
   below the pessimistic Bohm bound, but even the gyro-Bohm time (about 0.35 s) is shorter than the 3.73 s axial confinement time, so the radial channel is a potentially dominant open loss; it is carried separately, and the P(Q_E>1) robustness result covers the axial and stability envelope only.
2. **The central-cell beta_c 0.55 is a stabilised input** held by the min-B anchor rather than a fully MHD-solved
   equilibrium at every excursion of the UQ.
3. **A residual Alfven-ion-cyclotron branch** remains after the warm fill stabilises the DCLC loss-cone: a plug-gate
   caveat, not a showstopper, whose mitigation (anisotropy and profile control) is scoped for the demonstrated-closure
   programme.

## Firewall (public-safe by construction)
This package is the **public physics evidence set**. Redaction applied:
1. **Column-level.** Internal working annotations, compute-environment hardware detail, intellectual-property framing,
   and financials are dropped; only serial, layer, domain, title, and verdict are published. Compute descriptions are
   kept qualitative ("a GPU high-performance-computing campaign"), with no hardware model or vendor named and no
   compute-cost information.
2. **Scope-level.** Function-first naming throughout: the burner (Aegis and MetroVolt) and the breeder (Hyperion) are
   named by function; neither machine is framed as a net-power plant, and the engineering gain 1.318 is a model closure
   conditioned on the plug gate. The breeder is a separate machine with a fuel mission and makes no net-electricity
   claim. No supply-chain, blueprint, or roadmap content beyond the public canon timeline appears; economics is reported
   separately and is not part of this deposit.

`scripts/KFE-065_verify_canon.py` asserts the public canon is present and the competing-interests line is exact.

## Changelog v1 -> v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract, banded-pill results
  scorecard, dark/light, print-clean, table of contents, page-per-section PDF.
- **Live data:** the MHD beta gate, the DCLC warm-fill threshold, the AIC growth-rate map, the ambipolar potential and
  global-UQ gain, and the sideways-loss budget are shipped as CSV/JSON and rendered as inline figures regenerated from
  data.
- **Interlinking:** DataCite `relatedIdentifiers` to the register, the Aegis housing, the DCLC microstability companion,
  the sloshing-ion potential, the end-cell study, the plug coil, the design-space map, and the cross-machine uncertainty
  analysis; a human-readable `KFE-065_RELATED.md`.
- **KODEX married in:** code family linked at github.com/KronosFE/kronos-ml with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal, and a
  canon verifier.
- **Byline:** resolved to the authoritative authors of the deposit record (P. I. Ford, R. J. Weggel, C. F. Weggel).
