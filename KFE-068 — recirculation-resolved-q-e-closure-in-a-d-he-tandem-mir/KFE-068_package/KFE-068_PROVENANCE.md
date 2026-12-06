# Provenance & validation, KFE-068

## Source of the numbers
Every value in this record is a **frozen public-canon anchor**, carried verbatim from the Kronos public freeze with its
gate serial attached. The record does not re-derive physics; it holds each anchor exactly and records the code that
produced it and the conditions that make it hold. Full precision is not claimed beyond the public canon rounding (for
example the engineering gain Q_E 1.318, which the evaluator returns to full precision as 1.318120832690072; the fusion
power 4298.5 MW and neutron fraction 5.44 percent; the self-consistent electron temperature 89.72 keV; the plug
potential 248.75 keV at e phi_i/T_i 2.764; the plant ledger gross 3522.0 / recirc 2672.0 / net +850.0 MWe; and the
recirculating fraction 0.759 = 1/Q_E).

## How the evidence was produced
Each gate names the code that produced it. The public code stack for the recirculation-resolved power balance:

| Domain | Code | Role |
|--------|------|------|
| Reference balance / synchrotron sweep / design-space scan | KRONOS_TOOLKIT 0-D mirror evaluator (solve_mirror) | closes the coupled fusion, radiation and Pastukhov-Fokker-Planck end-loss balances by a damped Newton iteration to a residual below 1e-8, seed 20260726; reference Q_E 1.318, P_fus 4298.5 MW, phi_i 248.75 keV, tau_p 3.73 s |
| Fusion reactivities | Bosch-Hale parametrisation | Maxwellian-averaged reactivities; branch resolution D–³He 3868.0, D-D n 124.8, D-D p 129.7, D-T 176.0 MW |
| Radiation closure | three-model synchrotron transfer (optically thin / AFJ / Trubnikov) | AFJ adopted 1803.0 MW gives Q_E 1.32; optically thin 66,676.7 MW gives 0.39; Trubnikov 918.6 MW gives 4.56; net gain needs R_wall >= 0.83 |
| Global sensitivity | SALib Saltelli-Sobol estimator | first- and total-order variance decomposition; plug density ratio S1 0.41, central-cell beta S_T 0.87 |
| Uncertainty quantification | 40,000-sample evaluator ensemble; 1000-sample net-power MC | Q_E 1.317 +/- 0.14, P(Q_E>1) 1.0; P(net>0) 73% at the cliff |
| Fusion-product confinement | velocity-space Fokker-Planck solve | the 14.68 MeV D–³He proton; deposited fraction 0.983 to 0.996, loss-cone loss below 2 percent |
| Neutron branch | OpenMC/DAGMC-class neutron transport | cross-checks the neutron budget that sets the shield basis |
| WHAM cross-check | CQL3D-class mirror solver with ray tracing | central field 0.828 T vs 0.86, mirror ratio 20.5 vs 19.8 |

The heavy sampling and kinetic solves ran on a GPU high-performance-computing campaign; the reduced-order 0-D layers
were cross-checked against the kinetic codes, so that no reduced result enters the design record without a reference-code
check. No hardware model or vendor is named.

## Validation standard
Two explicit verdict tiers, never conflated:
- **Closed-on-model**: the criterion holds on the frozen, independently reproduced solves, with any method condition
  stated plainly (for example the 0-D nature of the power balance, the Boltzmann closure standing in for the
  self-consistent kinetic plug-potential formation, the reduced-order treatment of radiation transport).
- **Closed-demonstrated**: the named retirement test has measured the criterion on hardware.

The reference balance, the synchrotron model-form sweep and the design-space database are closed-on-model by the
verified evaluator; the sensitivity ranking by the Saltelli-Sobol decomposition tied analytically to the Pastukhov
exponential; the robustness by the 40,000-sample Monte-Carlo; and the model fidelity, in the unplugged regime, by the
WHAM benchmark. The plugged-branch plug performance, the first-wall reflectivity requirement, and the central-cell
equilibrium are carried as open items (see the honest gate).

## The honest gate
1. **The plugged, net-gain branch is not yet validated against a plugged-mirror measurement.** WHAM benchmarks only the
   unplugged regime (e phi_i/T_i 0.03 to 0.07, below the 0.5 Pastukhov plugging threshold), where the closure is out of
   its validity domain and errs conservatively. The quantitative performance of the high-field plug at the design
   potential e phi_i/T_i 2.764 (tau_p 3.73 s) is therefore the one carried-open experimental item, addressed by the
   26.49 T plug-coil qualification and ultimately by a plugged end-cell test.
2. **The first-wall reflectivity requirement R_wall >= 0.83** is a hard optical-finish specification, confirmed on a
   reflectivity test coupon.
3. **The central-cell beta_c 0.55 is an assumed input** rather than an MHD-solved equilibrium; its stability is treated
   in the companion transport-and-MHD study.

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

`scripts/KFE-068_verify_canon.py` asserts the public canon is present and the competing-interests line is exact.

## Changelog v1 -> v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract, banded-pill results
  scorecard, dark/light, print-clean, table of contents, page-per-section PDF.
- **Live data:** the recirculation-resolved ledger, the branch resolution, the synchrotron model-form sweep, the
  reflectivity requirement, the design-space and uncertainty results, the Sobol indices, the DEC ladder and the WHAM
  benchmark are shipped as CSV/JSON and rendered as inline figures regenerated from data.
- **Interlinking:** DataCite `relatedIdentifiers` to the register, the Aegis housing, the design-space map, the
  synchrotron closure, the thermal barrier, the sloshing-ion potential, the plug coil, and the direct converter; a
  human-readable `KFE-068_RELATED.md`.
- **KODEX married in:** code family linked at github.com/KronosFE/kronos-ml with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal, and a
  canon verifier.
- **Byline:** resolved to the authoritative authors of the deposit record (P. I. Ford and G. L. Kulcinski).
