# Provenance & validation, KFE-066

## Source of the numbers
Every value in this record is a **frozen public-canon anchor**, carried verbatim from the Kronos public freeze with its
gate serial attached. The record does not re-derive physics; it holds each anchor exactly and records the code that
produced it and the conditions that make it hold. The headline anchors are the operating point (Q_E 1.318, neutron
fraction 5.44 percent, 26.49 T plug coil, 17 T throat, 5.50 T central cell, eta_DEC 0.70 (design basis; 0.49 floor)), the sloshing-ion well
(delta_phi +0.38 T_i at z/L_m 0.24, injection 50 degrees), the ECH thermal-barrier gain (x2.8, Q_E 0.47 -> 1.318), the
kinetic-stabilizer quench (gamma/omega_ci 0.037 to suppressed, f_s >= 0.30, amplitude 145x -> 3x), the mirror-ratio knee
(R_mc 4.61, diamagnetically deepened from R_vac 3.09 at beta_c 0.55), the expander floor (K ~ 1450x at the 2.5 MW m-2
limit), and the end-loss power handling (~816 MW at the limit, ~2780 MW first wall at 1.17 MW m-2, ~3596 MW total).

## How the evidence was produced
Each gate names the code that produced it. The public code stack for the end physics:

| Domain | Code | Role |
|--------|------|------|
| ECH barrier gain / mirror-ratio knee / power balance | KRONOS_TOOLKIT 0/1-D power-balance toolkit | couples Pastukhov-Cohen confinement, Bosch-Hale D–³He reactivity, the radiation sinks and the ambipolar potential to the frozen operating point by Newton iteration; ECH gain x2.8, mirror-ratio knee R_mc 4.61 |
| Sloshing-ion well | reduced kinetic-orbit integrator | sloshing-ion density and the off-midplane potential well from the adiabatic invariants; twin wells delta_phi +0.38 T_i at z/L_m 0.24 |
| End-cell microstability | WarpX-class hybrid particle-in-cell | residual interchange growth rate and its monotone quench by the energetic stabilizer; f_s >= 0.30 |
| Expander flux / end-wall flux | Biot-Savart / paraxial field solver | throat-to-expander coil set mapped to the end wall; K ~ 1450x floor at 2.5 MW m-2 |

The heavy kinetic and field solves ran on a GPU high-performance-computing campaign; the reduced-order power-balance
layer was cross-checked against the kinetic-orbit, particle-in-cell and field solves, with TGLF on the transport channel
and OpenMC on the end-wall loading, so that no reduced result enters the design record without a reference-code check. No
hardware model or vendor is named.

## Validation standard
Two explicit verdict tiers, never conflated:
- **Closed-on-model**: the criterion holds on the frozen, independently reproduced solves, with any method condition
  stated plainly (for example the reduced kinetic-orbit nature of the sloshing solve, which is not a self-consistent
  particle-in-cell run, and the one-dimensional hybrid nature of the stabilizer model).
- **Closed-demonstrated**: the named commissioning test has measured the criterion on hardware.

The sloshing-ion well, the ECH thermal-barrier gain, the mirror-ratio knee, the diamagnetic deepening, the expander
flux-expansion floor and the end-loss power handling are closed-on-model by the verified toolkit and the kinetic-orbit,
particle-in-cell and field solves; the magnetic requirement benchmarks against WHAM's demonstrated field. The specific
90 keV, D–³He operating point is carried as an open item (see the honest gate).

## The honest gate
1. **The 90 keV, D–³He operating point extrapolates beyond WHAM today.** The confinement physics (Pastukhov-Cohen,
   thermal barrier, sloshing well) and the stability physics (min-B anchor plus energetic stabilizer) are established,
   but the specific 90 keV ion temperature and the D–³He burn are extrapolations beyond WHAM's present operating regime,
   provisional anchors to be confirmed at commissioning. No achieved Q_E above 1.318 is claimed.
2. **The reduced-model scope.** The reduced kinetic-orbit sloshing model and the one-dimensional hybrid particle-in-cell
   stabilizer model are microstability- and orbit-channel calculations; a fully self-consistent multi-dimensional kinetic
   simulation of the coupled plug is a next-level verification, not a result claimed here.
3. **The ends lower the loss budget; they are retired at commissioning.** Each piece is benchmarked on the conservative
   side of WHAM, the gas-dynamic trap, TMX-U and the classical direct converter.

## Firewall (public-safe by construction)
This package is the **public physics evidence set**. Redaction applied:
1. **Column-level.** Internal working annotations, compute-environment hardware detail, intellectual-property framing,
   and financials are dropped; only serial, layer, domain, title, and verdict are published. Compute descriptions are
   kept qualitative ("a GPU high-performance-computing campaign"), with no hardware model or vendor named and no
   compute-cost information. Affiliation is given as "a family-owned American company," with no street address.
2. **Scope-level.** The burner (Aegis and MetroVolt) and the breeder (Hyperion) are named by function, and neither is
   presented as a net-power plant; the engineering gain Q_E reported here is a ratio of gross electric output to
   recirculating electric input. No supply-chain, blueprint, or roadmap content beyond the public canon timeline
   appears; economics is reported separately and is not part of this deposit.

`scripts/KFE-066_verify_canon.py` asserts the public canon is present and the competing-interests line is exact.

## Changelog v1 -> v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract, banded-pill results
  scorecard, dark/light, print-clean, table of contents, page-per-section PDF.
- **Live data:** the sloshing well, the kinetic-stabilizer quench, the mirror-ratio knee, the expander flux-expansion
  floor, the end-loss power channels, the end controllers and the mirror benchmark are shipped as CSV/JSON and rendered
  as inline figures regenerated from data.
- **Interlinking:** DataCite `relatedIdentifiers` to the register, the sloshing-ion potential, the thermal barrier, the
  end-cell alternatives, the plug coil, the design-space map, the direct converter and the central-cell transport; a
  human-readable `KFE-066_RELATED.md`.
- **KODEX married in:** code family linked at github.com/KronosFE/kronos-ml with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal, and a
  canon verifier.
- **Byline:** resolved to the authoritative authors of the deposit record (P. I. Ford and G. L. Kulcinski).
