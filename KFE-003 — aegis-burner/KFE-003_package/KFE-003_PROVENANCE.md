# Provenance & validation, KFE-003

## Source of the numbers
Every value in this record is a **frozen public-canon anchor**, carried verbatim from the Kronos public
freeze with its gate serial attached. The record does not re-derive physics; it presents each anchor and
records the verdict and the conditions that make it hold. Full precision is not claimed beyond the public
canon rounding (for example Q_E = 1.318, the plug potential 248.75 keV).

## How the evidence was produced
Each result names the code that produced it. The public code stack:

| Domain | Code | Role |
|--------|------|------|
| Reduced-order balance, design point, UQ | KRONOS_TOOLKIT (KODEX) | 0-D mirror power balance, design-space scan |
| Global sensitivity & uncertainty | SALib | 40 000-sample Saltelli / Sobol decomposition |
| Plug velocity-space (loss-cone) stability | WarpX | GPU particle-in-cell; cross-checked with SMILEI |
| Neutron source, dose, shield sizing | OpenMC | Monte-Carlo transport |
| Plug-coil structure | CalculiX | three-dimensional finite-element analysis |
| Central-cell gyrokinetic context | CGYRO / GENE | gyrokinetic turbulence, emulated by neural-operator surrogates at control latency |

The campaign runs GPU-accelerated on the Kronos HPC, organised in latency tiers so the fast design loops do
not contend with the training work. Every frozen anchor is regenerated from deposited code, a new model must
reproduce the deposited result before it is eligible for any control loop, and each gate is reproduced on an
independent second library. No result depends on unpublished or proprietary data, and no economic quantity is
used or reported.

## The honest separation (robust vs conditional)
The record is built around one distinction, carried in every section:

- **Robust**, independent of the plug gate: the neutron fraction (5.44 %), the neutron power (233.95 MW),
  and the fixed-installation shield that closes near personnel.
- **Conditional**, contingent on retiring the plug and converter levers by experiment: the engineering gain
  (1.318), the net electric of the 440 m reference core (+850.0 MWe) and the islanded net of the 55 m Aegis housing (+104.2 MWe at Q_E 1.309).
- **Requirement** (open gate): the plug density ratio n_p/n_c = 16, set by the 248.75 keV potential, retired
  only by a WHAM-scale plug-potential experiment, never by analysis. The Sobol budget shows this single gate
  carries 87 % of the gain variance.
- **Declared input**: the direct-converter efficiency, carried on a conservative-to-ideal ladder
  (0.49 / 0.70 / 0.85) with a net-electric break-even near 0.52.

## Firewall (public-safe by construction)
This package is the **public physics-and-engineering set**. Internal-boundary content is held back:
financials, supply-chain, intellectual-property specifics, forward roadmap beyond the public canon, and
compute-environment detail. `scripts/KFE-003_verify_canon.py` asserts the public canon is present, no
forbidden internal value appears, and the competing-interests line is exact.

## Changelog v1 -> v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract, banded-pill
  results scorecard (robust / on model / requirement / declared input / honest finding), dark/light,
  print-clean.
- **Live data:** the design point, power balance, and figure data are shipped as CSV and rendered as live
  SVG figures; the four figures regenerate from data with `scripts/KFE-003_make_figures.py`.
- **Interlinking:** DataCite `relatedIdentifiers` to the register (KFE-001), the breeder (KFE-002), the
  sibling MetroVolt burner (KFE-004), the magnet basis (KFE-005), and direct energy conversion (KFE-006), plus
  a human-readable `KFE-003_RELATED.md`.
- **KODEX married in:** code family linked at github.com/KronosFE/kronos-ml with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal,
  and a canon verifier.
