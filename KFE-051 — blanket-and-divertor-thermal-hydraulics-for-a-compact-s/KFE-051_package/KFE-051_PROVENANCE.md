# Provenance & validation, KFE-051

## Source of the numbers
Every value in this record is a **frozen public-canon anchor**, carried verbatim from the Kronos public freeze
with its gate serial attached. The record does not re-derive physics; it holds each anchor exactly and records
the code that produced it and the conditions that make it hold. Full precision is not claimed beyond the public
canon rounding (for example P_th = 95.2 MW, M_E = 1.119, mdot = 91.7 kg/s, q_par = 27.4 GW/m2, the first-wall
peak 712 C against the 710 C limit, and the decay heat 0.95 MW to 95 kW).

## How the evidence was produced
The thermal-hydraulic path was closed on the frozen config-22021 equilibrium by a verification-first solver
chain. Each governing equation is solved by a production code, the anchor is frozen in the register, and a
second, independent library reproduces the gate. The public code stack:

| Governing stage | Code | Role |
|-----------------|------|------|
| Volumetric neutron heating | OpenMC (ENDF/B-VIII.0) | 3-D Monte-Carlo transport; 74.6 MW with leakage 0.121, net TBR 1.026 |
| Coolant balance & pumping | thermofluid network to conjugate-heat CFD | 95.2 MW removed; 5.8 MW pumping (Dittus-Boelter, Darcy-Weisbach) |
| First-wall temperature stack | conjugate-heat CFD (RAFM / CuCrZr) | 712 C at as-configured depth; the <= 6 mm channel gate; Li variant 516 C |
| Parallel exhaust | two-point model + Eich width | lambda_q 0.21 mm, q_par 27.4 GW/m2, attached 1370 / 171 MW/m2 |
| Detachment (1-D) | UEDGE (ADAS) | target 14.4 / 5.3 / 1.05 eV; compression n_t/n_u about 31 |
| Detachment cross-check | SD1D / Hermes-3 on BOUT++ | sub-percent seed detaches; independent library |
| 2-D edge standard (owed) | SOLPS-ITER (B2.5-EIRENE) | the decisive two-dimensional confirmation; deck built, run owed |
| Decay heat | OpenMC depletion / R2S (FISPACT-II class) | 0.95 MW to 95 kW; walk-away transient |

Verification is by **cross-method redundancy**: the coolant balance closes the first law exactly and is
checked by the conjugate-heat CFD; the detachment requirement is computed by UEDGE and cross-checked by
SD1D/Hermes-3, and the two libraries agree on the physically load-bearing quantity, the seed fraction required
for detachment. The UEDGE compression ratio is checked against an independent one-dimensional arbiter
(n_t/n_u about 31 vs about 27). Every figure is regenerated deterministically from the archived data by a
single deposited script. The computationally dominant Monte-Carlo transport and the edge-code sweeps ran on a
GPU high-performance-computing campaign; the one-dimensional network, two-point and Lengyel engines ran on
commodity CPU. No proprietary or licence-gated data is required to reproduce the reduced-order and
one-dimensional results.

## Validation standard
Two explicit verdict tiers, never conflated:
- **Closed-on-model**: the criterion holds on the frozen, independently reproduced physics, with any method
  condition stated plainly (for example the coolant balance closed to the first digit, and the first-wall gate
  expressed as the controlling channel depth rather than a target).
- **Closed-demonstrated**: the named retirement experiment has measured the criterion on hardware.

A criterion is retired only by its named experiment, never by analysis alone. The thermal-hydraulic case is
corroborated against the established record: the DEMO-class helium-cooled and liquid-metal breeding-blanket
strategies and their energy multiplication M_E about 1.1 to 1.2, the ITER tungsten-divertor physics basis that
sets the ~10 MW/m2 steady limit, the compact-high-field exhaust conclusions reached for the ARC pilot plant,
and the Lengyel impurity-seeding framework from present devices through ITER to DEMO. The one open item is
carried as an honest, binding statement: the two-dimensional SOLPS-ITER detachment solve (gate BR-L2-A11b-s3),
which either confirms or refutes the one-dimensional screening, is the confirming step, blocked by a grid-
topology issue in the Carre2 chain and in progress.

## Firewall (public-safe by construction)
This package is the **public physics evidence set**. Redaction applied:
1. **Column-level.** Internal working annotations, compute-environment hardware detail, intellectual-property
   framing, and financials are dropped; only serial, stage, code, layer, key number, and verdict are published.
   Compute descriptions are kept qualitative ("a GPU high-performance-computing campaign"), with no hardware
   model or vendor named.
2. **Scope-level.** No net-electricity claim is made for the breeder; no supply-chain, blueprint, or roadmap
   content beyond the public canon timeline appears; economics is reported separately and is not part of this
   deposit.

`scripts/KFE-051_verify_canon.py` asserts the public canon is present and the competing-interests line is exact.

## Changelog v1 -> v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract, banded-pill
  results scorecard, dark/light, print-clean, table of contents, page-per-section PDF.
- **Live data:** the frozen anchors, the power balance, the divertor mitigation cascade, the walk-away
  decay-heat transient, and the solver chain are shipped as CSV/JSON and rendered as inline figures
  regenerated from data.
- **Interlinking:** DataCite `relatedIdentifiers` to the register, the breeder platform, the CAD-faithful
  neutronics source, the stacked detachment portfolio, the flowing-lithium and detachment-control companions,
  the first-wall thermomechanics, and the environmental and accident case; a human-readable `KFE-051_RELATED.md`.
- **KODEX married in:** code family linked at github.com/KronosFE/kronos-ml with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal,
  and a canon verifier.
