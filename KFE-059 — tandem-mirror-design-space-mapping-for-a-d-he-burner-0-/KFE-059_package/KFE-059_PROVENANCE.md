# Provenance & validation, KFE-059

## Source of the numbers
Every value in this record is a **frozen public-canon anchor**, carried verbatim from the Kronos public freeze with its
gate serial attached. The record does not re-derive physics; it holds each anchor exactly and records the code that
produced it and the conditions that make it hold. Full precision is not claimed beyond the public canon rounding (for
example the engineering gain Q_E 1.318, which the evaluator returns to full precision as 1.318120832690072; the fusion
power 4298.5 MW and neutron fraction 5.44 percent; the plug potential 248.75 keV at e phi_i/T_i 2.764; the plugged
confinement time tau_p 3.73 s; and the net-gain database range Q_E 1.107 to 1.414).

## How the evidence was produced
Each gate names the code that produced it. The public code stack for the tandem-mirror design-space map:

| Domain | Code | Role |
|--------|------|------|
| Reference balance / design-space scan | KRONOS_TOOLKIT 0-D mirror evaluator (solve_mirror) | closes the Pastukhov-Fokker-Planck end-loss model by a damped Newton iteration to a residual below 1e-10; reference Q_E 1.318, P_fus 4298.5 MW, phi_i 248.75 keV, tau_p 3.73 s |
| Fusion reactivities | Bosch-Hale parametrisation | Maxwellian-averaged reactivities by adaptive Gauss-Legendre quadrature to a relative tolerance 1e-8 |
| Global sensitivity | SALib Saltelli-Sobol estimator | first- and total-order variance decomposition; plug density ratio S1 0.41, central-cell beta S_T 0.87 |
| Uncertainty quantification | 40,000-sample evaluator ensemble | correlated draw of density, 3He fraction, T_i, beta and mirror field; Q_E 1.317 +/- 0.14, P(Q_E>1) 1.0 |
| Loss-cone microstability | particle-in-cell (WarpX-class) | drift-cyclotron-loss-cone and Alfven-ion-cyclotron branches setting the warm-fill requirement |
| Plug / end-loss kinetics and WHAM cross-check | CQL3D-class mirror solver with ray tracing | Fokker-Planck plug and end-loss kinetics; WHAM benchmark (central field 0.828 T, mirror ratio 20.5) |

The heavy sampling and kinetic solves ran on a GPU high-performance-computing campaign; the reduced-order 0-D layers
were cross-checked against the kinetic codes, so that no reduced result enters the design record without a reference-code
check. No hardware model or vendor is named.

## Validation standard
Two explicit verdict tiers, never conflated:
- **Closed-on-model**: the criterion holds on the frozen, independently reproduced solves, with any method condition
  stated plainly (for example the 0-D nature of the power balance, the Boltzmann closure standing in for the
  self-consistent kinetic plug-potential formation, the reduced-order treatment of radiation transport).
- **Closed-demonstrated**: the named retirement test has measured the criterion on hardware.

The reference balance and the design-space database are closed-on-model by the verified evaluator; the sensitivity
ranking by the Saltelli-Sobol decomposition tied analytically to the Pastukhov exponential; the robustness by the
40,000-sample Monte-Carlo; and the model fidelity, in the unplugged regime, by the WHAM benchmark. The plugged-branch
plug performance, the central-cell equilibrium, and the residual AIC branch are carried as open items (see the honest
gate).

## The honest gate
1. **The plugged, net-gain branch is not yet validated against a plugged-mirror measurement.** WHAM benchmarks only the
   unplugged regime (e phi_i/T_i 0.03 to 0.07, below the 0.5 Pastukhov plugging threshold), where the closure is out of
   its validity domain and errs conservatively (modelled 73 us against about 7.2 ms derived). The quantitative
   performance of the high-field plug at the design potential e phi_i/T_i 2.764 (tau_p 3.73 s) is therefore the one open
   experimental item, addressed by the 26.49 T plug-coil qualification and ultimately by a plugged end-cell test.
2. **The central-cell beta_c 0.55 is an assumed input** rather than an MHD-solved equilibrium; its stability is treated
   in the companion transport-and-MHD study.
3. **A residual Alfven-ion-cyclotron branch** remains after the warm-fill stabilises the DCLC loss-cone: a plug-gate
   caveat, not a showstopper.

## Firewall (public-safe by construction)
This package is the **public physics evidence set**. Redaction applied:
1. **Column-level.** Internal working annotations, compute-environment hardware detail, intellectual-property framing,
   and financials are dropped; only serial, layer, domain, title, and verdict are published. Compute descriptions are
   kept qualitative ("a GPU high-performance-computing campaign"), with no hardware model or vendor named and no
   compute-cost information.
2. **Scope-level.** The burner (Aegis and MetroVolt) is the power machine and carries the net-electric story; the
   breeder (Hyperion) is a separate machine with a fuel mission and makes no net-electricity claim. No supply-chain,
   blueprint, or roadmap content beyond the public canon timeline appears; economics is reported separately and is not
   part of this deposit. The product lines are named by function throughout.

`scripts/KFE-059_verify_canon.py` asserts the public canon is present and the competing-interests line is exact.

## Changelog v1 -> v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract, banded-pill results
  scorecard, dark/light, print-clean, table of contents, page-per-section PDF.
- **Live data:** the reference power balance, the 25-point net-gain database, the Sobol indices, the DEC ladder, the
  two-housing scaling and the WHAM benchmark are shipped as CSV/JSON and rendered as inline figures regenerated from
  data.
- **Interlinking:** DataCite `relatedIdentifiers` to the register, the Aegis housing, the plug coil, the direct
  converter, the sloshing-ion potential, the synchrotron closure, the recirculation study, and the cross-machine
  uncertainty analysis; a human-readable `KFE-059_RELATED.md`.
- **KODEX married in:** code family linked at github.com/KronosFE/kronos-ml with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal, and a
  canon verifier.
- **Byline:** resolved to the authoritative single author of the deposit record (P. I. Ford).
