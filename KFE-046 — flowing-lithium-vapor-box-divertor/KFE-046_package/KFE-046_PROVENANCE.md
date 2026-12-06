# Provenance & validation, KFE-046

## Source of the numbers
Every value in this record is a **frozen public-canon anchor**, carried verbatim from the Kronos public freeze with
its gate serial attached. The record does not re-derive physics; it holds each anchor exactly and records the code
that produced it and the conditions that make it hold. Full precision is not claimed beyond the public canon
rounding (for example the retention ranking Li 1x, Li62Sn38 6,812x, PbLi 41,889x, Sn 4,760,504x at 673 K; the
exhaust ladder 1370 to 171 MW/m2 to below the ~10 MW/m2 PFC limit to ~0.16 MW/m2; the handled film flux
2.8 / 4.9 / 6.7 MW/m2; the vapour escape fraction below 3e-3; and the static 1.3 kg lithium trap reduced in loop to a
milligram-scale inventory).

## How the evidence was produced
Each gate names the code that produced it. The public code stack for the flowing-lithium vapor-box divertor:

| Domain | Code | Role |
|--------|------|------|
| Permeation and retention | FESTIM on the FEniCS platform | finite-element solution of the diffusion-trapping permeation problem for the four candidate metals (Li, Li62Sn38, PbLi, Sn) at a representative 673 K, with candidate-specific D_0, E_D, K_s0, E_s and trap parameters; the Sieverts solubility ordering sets the retention ranking |
| Cross-check (permeation) | TMAP tritium-migration analysis program | code-to-code cross-check of the steady permeation flux; FESTIM and TMAP agree, and both match the analytic slab solution to a relative residual of order 1e-7 |
| Edge and detachment | two-point / Lengyel model (KRONOS_TOOLKIT) | reduced-order SOL and detachment chain on the negative-triangularity Hyperion equilibrium; the attached peaks, required radiated fraction and detachment window (the two-dimensional SOLPS-ITER solve is the open next-fidelity step, HX-15) |
| Cross-check (edge) | SD1D / Hermes-3 (BOUT++) | one-dimensional detachment roll-over cross-check; reproduces the onset near 0.6 n_GW and the sub-1% nitrogen-seed detachment (T_e ~ 1.9 eV) |
| Film thermofluids | in-house reduced thermofluid model | film heat balance q_max = rho u delta c_p dT_evap, the Hertz-Knudsen evaporation ceiling, and the redeposition and containment analysis, consistent with the Hartmann-number MHD constraints; the handled-flux ladder and the vapor-box cap |
| Surface chemistry and coatings | density-functional-theory hydride energetics + permeation modelling | the lithium-over-tin wall-chemistry ranking and the permeation-barrier coating factors (Al2O3, Er2O3, TiC, TiN) |
| Reduced-order design point | KRONOS_TOOLKIT (KODEX) | design-point anchor set |

The retention ranking was computed at a representative surface temperature of 673 K; the permeation lag time falls
from about 190 s at 600 K to about 30 s at 800 K, so permeation reaches steady state within minutes at the operating
point, which is why the steady loss is the governing figure of merit. The incident load reaching the film is set
upstream by the two-point detachment model, with the parallel heat flux and heat-flux width taken from the
negative-triangularity edge companion. The heavy first-principles transport and edge solves ran on a GPU
high-performance-computing campaign; the reduced-order thermofluid and containment sweeps and the analytic
verifications were cross-checked on an in-house verification node, so that no reduced result enters the design record
without a reference-code check. No hardware model or vendor is named.

## Validation standard
Two explicit verdict tiers, never conflated:
- **Closed-on-model**: the criterion holds on the frozen, independently reproduced coupled solves, with any method
  condition stated plainly (for example the single representative temperature of the retention ranking, the
  one-dimensional detachment cross-check, the reduced-order film thermofluid model).
- **Closed-demonstrated**: the named retirement test has measured the criterion on hardware.

The retention ranking is established as robust by the permeability ordering and verified by the FESTIM-TMAP-analytic
agreement; the exhaust ladder and detachment are established by the two-point model and the SD1D cross-check. The flowing-lithium
loop stability and the two-dimensional full-load confirmation are carried as open items (see the honest gates). The
two open items are stated as honest, binding statements rather than solved numbers.

## The honest gates
1. **Retention multipliers are single-temperature.** The retention ranking is a modelling result at a single
   representative temperature (673 K). The ordering is robust because it follows from the permeability ordering, but
   the exact multipliers depend on candidate-specific solubility and trap parameters and on the operating-temperature
   profile across the film, which a built system would need to measure.
2. **Flowing-lithium loop and the 2-D full-load solve are open.** The free-surface stability of flowing lithium under
   the combined Lorentz, gravitational and capillary forces, the vapour-cloud control that maintains the escape
   fraction below 3e-3, and the MHD pumping head are engineering risks carried but not retired; they require
   flowing-lithium loop experiments in a prototypic field. The full two-dimensional SOLPS-ITER confirmation of the
   detached solution at the full parallel load is the next-fidelity step. None of these changes the down-select,
   which rests on the permeation ordering alone.

## Firewall (public-safe by construction)
This package is the **public physics evidence set**. Redaction applied:
1. **Column-level.** Internal working annotations, compute-environment hardware detail, intellectual-property
   framing, and financials are dropped; only serial, machine, layer, domain, title, and verdict are published.
   Compute descriptions are kept qualitative ("a GPU high-performance-computing campaign"), with no hardware model
   or vendor named and no compute-cost information.
2. **Scope-level.** No net-electricity claim is made for the breeder; no supply-chain, blueprint, or roadmap content
   beyond the public canon timeline appears; economics is reported separately and is not part of this deposit. The
   breeder divertor is kept distinct from the burner product line, which is a separate machine.

`scripts/KFE-046_verify_canon.py` asserts the public canon is present and the competing-interests line is exact.

## Changelog v1 -> v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract, banded-pill results
  scorecard, dark/light, print-clean, table of contents, page-per-section PDF.
- **Live data:** the frozen anchors, the retention ranking, the exhaust ladder, and the tritium-inventory decision
  are shipped as CSV/JSON and rendered as inline figures regenerated from data.
- **Interlinking:** DataCite `relatedIdentifiers` to the register, the breeder platform, the concept down-select, the
  stacked detachment portfolio, the real-time detachment control, the negative-triangularity edge, the
  thermal-hydraulics paper, the permeation-barrier coatings, and the tritium-accountancy twin; a human-readable
  `KFE-046_RELATED.md`.
- **KODEX married in:** code family linked at github.com/KronosFE/kronos-ml with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal, and
  a canon verifier.
