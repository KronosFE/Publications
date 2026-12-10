# Provenance & validation, KFE-056

## Source of the numbers
Every value in this record is a **frozen public-canon anchor**, carried verbatim from the Kronos public freeze with its
gate serial attached. The record does not re-derive physics; it holds each anchor exactly and records the code that
produced it and the conditions that make it hold. Full precision is not claimed beyond the public canon rounding (for
example the peak structure temperatures 516 C self-cooled lithium and 712 C helium-cooled as configured against the
approximately 550 C creep limit; the Pugh ratios 1.83 to 2.22 against the 1.75 threshold; the helium swelling 0.017
percent Fe-9Cr and 0.024 percent tungsten armour; and the at-or-below-Class-C activation outcome).

## How the evidence was produced
Each gate names the code that produced it. The public code stack for the RAFM structural qualification:

| Domain | Code | Role |
|--------|------|------|
| Neutron transport and damage | OpenMC | continuous-energy Monte-Carlo transport on the frozen breeder geometry; damage-energy tally post-processed through the NRT and arc-dpa kernels; tally convergence below one percent relative standard error on the first-wall score |
| PKA spectra and cascades | NJOY21 + SPECTRA-PKA + LAMMPS | processed cross-sections to recoil spectra to molecular-dynamics displacement cascades (15 keV in Fe-9Cr and tungsten); surviving Frenkel pairs by Wigner-Seitz analysis; NRT displacements per 15 keV cascade 108.8 (Fe) and 52.7 (W), dimensionless, at E_d 40 / 90 eV |
| Helium swelling | rate theory (0-D van der Waals) + SPPARKS | stiff cluster-dynamics ordinary differential equations closed by a van der Waals bubble equation of state, corroborated by lattice kinetic Monte-Carlo; two independent methods agree to reporting precision |
| Elastic screen | Quantum ESPRESSO (pw.x), PBE | plane-wave pseudopotential density-functional theory; the reduced-order Born stability and Pugh ratio from computed bulk and shear moduli; formation energies reproduce the high-performance-computing reference to 0.0 meV/atom |
| Thermal envelope | conjugate heat transfer (2-D finite volume) | first-wall / channel / structure cross-section with temperature-dependent RAFM conductivity; the coolant selection |
| Activation | OpenMC depletion + a FISPACT-II class inventory + ALARA | Bateman transmutation-decay inventory and the sum-of-fractions waste-class index over a two-FPY exposure; the walk-away decay-heat transient |
| Reduced-order design point | KRONOS_TOOLKIT (KODEX) | design-point anchor set |

The reduced 0-D rate-theory form of the swelling model is used because a high-fidelity cluster-dynamics executable was
not available for the production run; a high-fidelity cluster-dynamics code remains the future arbiter and is a named
follow-on. The same transport solution is reused across the damage, activation, and thermal-source tallies, which keeps
the coupled models self-consistent by construction. The first-principles and transport workload ran on a GPU
high-performance-computing campaign; the reduced-order and analytic layers were cross-checked on an in-house
verification node, so that no reduced result enters the design record without a reference-code check. No hardware model
or vendor is named.

## Validation standard
Two explicit verdict tiers, never conflated:
- **Closed-on-model**: the gate clears on the frozen, independently reproduced first-principles and continuum solves at
  the operating point, with any method condition stated plainly (for example the reduced-order elastic screen, the
  single operating temperature of the recovery factor, the conservative NRT upper bound on displacement).
- **Closed-demonstrated**: the named retirement test has measured the gate on fabricated material (synthesized coupons,
  tensile and Charpy measurement, post-irradiation examination).

The thermal, ductility, swelling and activation gates are closed on model; the full anisotropic elastic tensor, a
directly computed DBTT anchor, and the measured coupon qualification are carried as open items (see the honest gates).
The DBTT shift is reported as a model estimate from the published irradiation-temperature dependence rather than as a
directly computed anchor, and is labelled as such everywhere it appears.

## The honest gates
1. **Reduced-order elastic screen.** The screen establishes Born stability and the Pugh ratio B/G from computed bulk and
   shear moduli, not from the full anisotropic elastic-constant tensor C_ij by finite strain. The complete C_ij
   computation is the one named next step; given that the formation energies already reproduce the reference to 0.0
   meV/atom, it is expected to confirm rather than overturn the ductility ranking.
2. **DBTT shift is a model estimate, not an anchor.** The ductile-brittle transition shift is reported from the
   published irradiation-temperature dependence (a sigmoidal recovery above the approximately 385 C knee), not as a
   directly computed Kronos anchor; the coefficient C_HE and the recovery knee carry real scatter across heats and
   fluences. The conclusion that the structure is run in the recovery regime at 516 C is robust to that scatter.
3. **A computed qualification, not a measured one.** The gates are closed on frozen, reproducible solves at the
   operating point; the confirming retirement tests are synthesized coupons, tensile and Charpy measurement, and
   post-irradiation examination, which are separate from this computational qualification.

## Firewall (public-safe by construction)
This package is the **public physics evidence set**. Redaction applied:
1. **Column-level.** Internal working annotations, compute-environment hardware detail, intellectual-property framing,
   and financials are dropped; only serial, machine, layer, domain, title, and verdict are published. Compute
   descriptions are kept qualitative ("a GPU high-performance-computing campaign"), with no hardware model or vendor
   named and no compute-cost information.
2. **Scope-level.** No net-electricity claim is made for the breeder; no supply-chain, blueprint, or roadmap content
   beyond the public canon timeline appears; economics is reported separately and is not part of this deposit. The
   breeder and burner product lines are named by function.

`scripts/KFE-056_verify_canon.py` asserts the public canon is present and the competing-interests line is exact.

## Changelog v1 -> v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract, banded-pill results
  scorecard, dark/light, print-clean, table of contents, page-per-section PDF.
- **Live data:** the frozen anchors, the coolant-selection thermal set, the helium-swelling results, the DBTT recovery
  curve, and the qualification gate roster are shipped as CSV/JSON and rendered as inline figures regenerated from data.
- **Interlinking:** DataCite `relatedIdentifiers` to the register, the breeder platform, the thermal-hydraulics study,
  the first-wall lifetime analysis, the component-activation study, the first-principles low-activation alloy screen,
  the radiation-tolerant high-entropy alloy, and the discovery pipeline; a human-readable `KFE-056_RELATED.md`.
- **KODEX married in:** code family linked at github.com/KronosFE/kronos-ml with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal, and a
  canon verifier.
- **Byline:** the author of record is P. I. Ford, resolved from the authoritative edition authorship map; the
  competing-interests line is kept singular.
