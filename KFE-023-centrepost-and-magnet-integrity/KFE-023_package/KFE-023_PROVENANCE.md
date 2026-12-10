# Provenance & validation, KFE-023

## Source of the numbers
Every value in this record is a **frozen public-canon anchor**, carried verbatim from the Kronos public freeze with
its gate serial attached. The record does not re-derive physics; it holds each anchor exactly and records the code
that produced it and the conditions that make it hold. Full precision is not claimed beyond the public canon
rounding (for example net TBR 1.196 to 1.097 across the shield scan, centrepost life 0.0048 to 0.194 fpy at the
Fischer onset, the iso-elastic margin 2.25, the coil hoop stress 625.3 versus 656.6 MPa, the fused protection lead
2.935 s inside the 3.672 MA2s MIITs budget, and the plant availability 0.5825 to 0.6477).

## How the evidence was produced
Each gate names the code that produced it. The public code stack for the centrepost-integrity study:

| Domain | Code | Role |
|--------|------|------|
| Neutron transport | OpenMC 0.15.3 on FENDL-3.2, ENDF/B-VIII.0 cross-check | 3-D coverage-versus-protection scan and full-machine neutron balance; net TBR and centrepost fast fluence |
| Deep-penetration variance reduction | MAGIC weight windows | conductor fast-flux relative error 0.01 to 0.03 at 4e5 source particles |
| Coil structure | Wedged-sector finite-element model, closed-form Lame bound | bore membrane hoop stress and the analytic verification |
| Quench protection | Adiabatic hot-spot integral | MIITs budget and the conductor temperature trajectory |
| Fused detection | Quadrature fusion of strain-rate and magnetization channels | the fused window statistic and the trigger lead |
| Availability | Time-domain RAMI renewal model | dedicated-versus-merged plant availability |
| Reduced-order design point | KRONOS_TOOLKIT (KODEX) | design-point anchor set |

The coverage-versus-protection trade (gate BR-L1-A13b) is a 3-D OpenMC scan of the 72 cm inboard-column split
(tungsten-carbide shield against the beryllium-multiplied breeding mantle, beryllium fraction 0.80, Li-6 enrichment
0.90); because the conductor sits deep behind the shield, MAGIC weight windows generated from a first coarse pass
cut the conductor fast-flux relative error to 0.01 to 0.03 at 4e5 source particles. The full-machine tally (gate
BR-L1-A5, 1.2e8 histories) closes the neutron balance to leakage 0.121 and reproduces the calibration anchor
bit-consistently: net TBR 1.0537, life 0.199 fpy at the reference split, and the mid-to-design life ratio 2.25
matches the iso-elastic law exactly, an independent check on the source normalization. The bore hoop stress (gate
02) is solved with a wedged-sector finite-element model refined toward the bore (convergence below 0.5% under a
further halving of the element size) and verified against the closed-form Lame bound (625.3 versus 656.6 MPa,
-4.75%). The adiabatic hot-spot integral (gate 03) gives the MIITs budget 3.672 MA2s and the fused-detector
statistics. The availability (gate 04) follows from a time-domain renewal model of the demountable-cartridge swap.
The computationally dominant neutron-transport and structural sweeps ran on a GPU high-performance-computing
campaign; the deterministic protection and availability integrations were cross-checked on an in-house verification
node, so that no reduced result enters the design record without a reference-code check. No hardware model or vendor
is named.

## Validation standard
Two explicit verdict tiers, never conflated:
- **Closed-on-model**: the criterion holds on the frozen, independently reproduced design point and its coupled
  analyses, with any method condition stated plainly (for example the Fischer onset taken as the retirement
  fluence, a conservative condition and not a caveat).
- **Closed-demonstrated**: the named retirement experiment has measured the criterion on hardware.

A criterion is retired only by its named experiment, never by analysis alone. The one open item is carried as an
honest, binding statement: the in-winding NV sensor's neutron tolerance is met with a 39x functional-life margin
over one cartridge life, and the fused detector retains its advantage with the NV channel heavily degraded, but a
dedicated NV neutron-tolerance study (irradiation plus first-principles charge-state modelling; gate 03) is the
follow-on that closes it.

## Firewall (public-safe by construction)
This package is the **public physics evidence set**. Redaction applied:
1. **Column-level.** Internal working annotations, compute-environment hardware detail, intellectual-property
   framing, and financials are dropped; only serial, machine, layer, domain, title, and verdict are published.
   Compute descriptions are kept qualitative ("a GPU high-performance-computing campaign"), with no hardware model
   or vendor named.
2. **Scope-level.** No net-electricity claim is made for the breeder; no supply-chain, blueprint, or roadmap
   content beyond the public canon timeline appears; economics is reported separately and is not part of this
   deposit. The breeder centrepost (16.84 T) is kept distinct from the separate burner plug coil (26.49 T).

`scripts/KFE-023_verify_canon.py` asserts the public canon is present and the competing-interests line is exact.

## Changelog v1 -> v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract, banded-pill results
  scorecard, dark/light, print-clean, table of contents, page-per-section PDF.
- **Live data:** the frozen anchors, the coverage-versus-protection trade, the fused quench-detection statistics,
  and the swap-availability figures are shipped as CSV/JSON and rendered as inline figures regenerated from data.
- **Interlinking:** DataCite `relatedIdentifiers` to the breeder platform, the register, the centrepost
  life-limiter, the fused NV quench-detection study, and the swap-logistics RAMI study; a human-readable
  `KFE-023_RELATED.md`.
- **KODEX married in:** code family linked at github.com/KronosFE/kronos-ml with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal, and
  a canon verifier.
