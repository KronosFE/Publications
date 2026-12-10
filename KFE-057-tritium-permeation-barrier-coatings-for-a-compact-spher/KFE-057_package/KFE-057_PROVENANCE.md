# Provenance & validation, KFE-057

## Source of the numbers
Every value in this record is a **frozen public-canon anchor**, carried verbatim from the Kronos public freeze with its
gate serial attached. The record does not re-derive physics; it holds each anchor exactly and records the code that
produced it and the conditions that make it hold. Full precision is not claimed beyond the public canon rounding (for
example the permeation flux 5.16e14 T per square metre per second, about 0.082 g T per square metre per full-power
year; the diffusion-limited isothermal flux 6.00e14; the solubility partition about 2.4e-5 at 700 K; the retained
inventory about 8.8 ug per square metre on the operating gradient; the breakthrough times 192 s at 600 K and 29 s at
800 K; the liquid-retention advantage of lithium, about 6.7 orders over tin; and the flowing-lithium handled heat flux
2.8, 4.9 and 6.7 MW per square metre).

## How the evidence was produced
Each gate names the code that produced it. The public code stack for the first-wall tritium architecture:

| Domain | Code | Role |
|--------|------|------|
| First-wall permeation | FESTIM (on the FEniCS finite-element platform) | solves the McNabb-Foster diffusion-trapping system with the Sieverts chemical-potential interface condition across the tungsten/steel interface on a 573-node graded mesh; continuous Lagrange elements, Newton solver; the steady permeation flux and retained inventory (serial BR-L2-A25) |
| Verification | analytic two-layer series-resistance limit | the exact diffusion-limited solution the finite-element flux is checked against; matched to seven significant figures on every isothermal case; the standard implantation-driven, temperature-independent, load-linear result |
| Liquid-metal and barrier screen | Sieverts driving-pressure screen | equilibrium tritium driving-pressure ranking of the candidate plasma-facing liquids (lithium, tin, lead-lithium) and the oxide barrier permeation-reduction-factor ladder; the getter hydride-formation free energy (serial BR-SX-03) |
| Divertor thermofluids | flowing-lithium film model | evaporation-limited handled heat flux versus film velocity and the lithium vapour-shield self-limit (serials HX-16, BR-CX-25) |
| Reduced-order design point | KRONOS_TOOLKIT (KODEX) | design-point anchor set |

Material properties were taken from the cited literature rather than fitted: for tungsten, the Frauenfelder diffusivity
(pre-exponential 4.1e-7 square metres per second, activation energy 0.390 eV) and solubility (8.88e23 per cubic metre
per root pascal, 1.041 eV); for Eurofer97, the Montupet-Leblond diffusivity (2.52e-7, 0.160 eV) and solubility (1.06e23,
0.27 eV), whose fit range 473 to 673 K spans the operating wall. Because the tungsten solubility carries the larger
activation energy, the interface solubility partition is small, about 2.4e-5 at 700 K, which makes the series stack
tungsten-diffusion-limited. The transient solve diverged near 9e4 s under adaptive stepping; because the quantity of
interest is the steady permeation flux, the steady-state solve was used and converged in about 25 s of wall time, with
convergence confirmed by interface mesh refinement. A code-to-code cross-check against TMAP8 was attempted but the
local TMAP8 binary was unavailable (the build chain was incomplete); the analytic verification is the same limit the
TMAP permeation verification cases reduce to. The first-wall transport and chemistry workload ran on a GPU
high-performance-computing campaign; the reduced-order and analytic layers were cross-checked on an in-house
verification node, so that no reduced result enters the design record without a reference-code check. No hardware model
or vendor is named.

## Validation standard
Two explicit verdict tiers, never conflated:
- **Closed-on-model**: the criterion holds on the frozen, independently verified finite-element solve or the frozen
  chemistry screen, with any method condition stated plainly (for example the diffusion-limited regime, the
  clean-material trap set, the single implanted flux that sets the loss scale).
- **Closed-demonstrated**: the named retirement test has measured the criterion on hardware.

The permeation flux is established by the finite-element solve and its seven-significant-figure agreement with the
analytic two-layer limit; the plasma-facing-liquid ranking follows from the Sieverts driving-pressure physics; the
barrier ladder from the measured permeation-reduction factors. The first-principles barrier ranking and the
neutron-damage trapping are carried as open items (see the honest gates). The two open items are stated as honest,
binding statements rather than solved numbers.

## The honest gates
1. **Barrier ranking from measured data, not computed here.** The oxide barrier ranking is drawn from established
   permeation-reduction data and oxide chemistry. The first-principles DFT hydrogen-solution energies for the Al2O3 and
   Er2O3 barriers that would set their PRF from theory were not completed (the local MPI build was blocked) and are
   queued on the GPU campaign. The permeation loss term is robust to this: being diffusion-limited, it is unaffected by
   trap detail.
2. **Clean-material inventory lower bound.** Neutron-damage traps are omitted here. They can only raise the retained
   inventory (by an estimated factor of 10 to 100), never the steady loss flux, which they merely delay. The
   retained-inventory numbers are therefore a clean-material lower bound, while the loss flux stands as computed. Two
   secondary conservatisms bracket the flux the safe way: the absence of a front recombination barrier places the
   permeation on the conservative-high side, and a thicker armour would lower it in proportion to the inverse of the
   armour thickness.

## Firewall (public-safe by construction)
This package is the **public physics evidence set**. Redaction applied:
1. **Column-level.** Internal working annotations, compute-environment hardware detail, intellectual-property framing,
   and financials are dropped; only serial, machine, layer, domain, title, and verdict are published. Compute
   descriptions are kept qualitative ("a GPU high-performance-computing campaign"), with no hardware model or vendor
   named and no compute-cost information.
2. **Scope-level.** No net-electricity claim is made for the breeder; no supply-chain, blueprint, or roadmap content
   beyond the public canon timeline appears; economics is reported separately and is not part of this deposit. The
   breeder and burner product lines are named by function.

`scripts/KFE-057_verify_canon.py` asserts the public canon is present and the competing-interests line is exact.

## Changelog v1 -> v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract, banded-pill results
  scorecard, dark/light, print-clean, table of contents, page-per-section PDF.
- **Live data:** the frozen anchors, the liquid-metal retention ranking, the permeation and retained-inventory cases,
  the barrier PRF ladder, and the flowing-lithium divertor heat flux are shipped as CSV/JSON and rendered as inline
  figures regenerated from data.
- **Interlinking:** DataCite `relatedIdentifiers` to the register, the breeder platform, the breeding ladder, the
  tritium-accountancy twin, the flowing-lithium divertor, the reduced-activation-steel qualification, and the
  first-wall lifetime study; a human-readable `KFE-057_RELATED.md`.
- **KODEX married in:** code family linked at github.com/KronosFE/kronos-ml with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal, and a
  canon verifier.
