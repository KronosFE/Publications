# Provenance & validation, KFE-033

## Source of the numbers
Every value in this record is a **frozen public-canon anchor**, carried verbatim from the Kronos public freeze with
its gate serial attached. The record does not re-derive physics; it holds each anchor exactly and records the code
that produced it and the conditions that make it hold. Full precision is not claimed beyond the public canon rounding
(for example the fast fluence 2.928e25 to 1.729e23 n/m2/fpy across the 45 cm standoff, the removal coefficient 0.070
to 0.141 per cm, the REBCO ceiling 3.9e22 n/m2, the design cartridge life 0.226 fpy / register anchor 0.22 fpy, the
reference damage rate 18.85 dpa/fpy, the admissible current window [8.78, 9.66] MA, and the swap-limited fleet
availability 0.590 to 0.648).

## How the evidence was produced
Each gate names the code that produced it. The public code stack for the centrepost life-limiter:

| Domain | Code | Role |
|--------|------|------|
| Neutron transport | OpenMC 0.15.3 on ENDF/B-VIII.0 | 1-D radial fixed-source fast-fluence and net-TBR shield trade over the 45 cm standoff |
| Damage cross-section | NJOY (HEATR, reaction MT=444) | damage-energy cross-section for the NRT displacement rate |
| PKA / cascade | SPECTRA-PKA + NJOY21 -> LAMMPS | 15 keV Fe-9Cr and W displacement cascades fixing the arc-dpa efficiency (BR-L2-A24) |
| REBCO ceiling | DFT+U + YBCO cascade MD | the fast-fluence critical-current-degradation ceiling 3.9e22 n/m2 (BR-SX-04) |
| Reduced-order design point | KRONOS_TOOLKIT (KODEX) | design-point anchor set; cartridge life, current window, and cadence reduction |

The fast-fluence / net-TBR shield trade (gate BR-L1-A13b) is a 1-D radial infinite-cylinder OpenMC model with
reflective axial planes and a 14.06 MeV isotropic ring source at the major radius; the inboard build, axis outward, is
the homogenized Cu/SS316 centrepost bundle, the REBCO peak-tape monitor cell at which the fluence is tallied, the
fixed 45 cm standoff split between a tungsten-carbide shield (inner) and a lithium breeding mantle (outer), then the
steel liner and tungsten first wall. The shield thickness is swept over 0, 15, 30, and 45 cm, each point at
2.5e9 histories; the net-TBR relative error is ~2e-5 and the centrepost fast-flux relative error 0.02 to 0.24%. The
damage-energy cross-section (NJOY HEATR, MT=444) folded with the Norgett-Robinson-Torrens number gives the reference
structural damage rate 18.85 dpa/fpy on the conservative NRT convention (BR-L1-A13; wall-loading-anchored 19.66,
BR-SX-02); the arc-dpa efficiency (~0.3 at the ~15 keV cascade energies, BR-L2-A24) is carried as unclaimed margin.
The cartridge life is the REBCO ceiling divided by the fast-fluence rate (SC-BR-2); the admissible current window
[8.78, 9.66] MA follows from the centrepost-life ceiling (KX-L1-A21), and the replacement cadence and swap-limited
fleet availability (BR-SX-12, BR-SX-18, BR-SX-16) follow from the design life. The computationally dominant transport
and tally reduction ran on a GPU high-performance-computing campaign; the NJOY processing, the LAMMPS cascade
analysis, and the trade-curve reduction were cross-checked on an in-house verification node, so that no reduced result
enters the design record without a reference-code check. No hardware model or vendor is named.

## Validation standard
Two explicit verdict tiers, never conflated:
- **Closed-on-model**: the criterion holds on the frozen, independently reproduced design point and its coupled
  analyses, with any method condition stated plainly (for example the REBCO onset taken as the retirement fluence, a
  conservative condition and not a caveat).
- **Closed-demonstrated**: the named retirement experiment has measured the criterion on hardware.

A criterion is retired only by its named experiment, never by analysis alone. The one open item is carried as an
honest, binding statement: inboard radial-budget closure. The centrepost winding plus a 30 cm WC shield occupies
0.74 m against the available 0.72 m inboard envelope, a ~2 cm overrun (BR-SX-13, BR-SXD-06); the structural budget
(181 MPa bore stress, 6x margin) and the quench budget already pass, and the overrun requires a shield and winding
re-optimisation or a modest geometry relief.

## Firewall (public-safe by construction)
This package is the **public physics evidence set**. Redaction applied:
1. **Column-level.** Internal working annotations, compute-environment hardware detail, intellectual-property framing,
   and financials are dropped; only serial, machine, layer, domain, title, and verdict are published. Compute
   descriptions are kept qualitative ("a GPU high-performance-computing campaign"), with no hardware model or vendor
   named.
2. **Scope-level.** No net-electricity claim is made for the breeder; no supply-chain, blueprint, or roadmap content
   beyond the public canon timeline appears; economics is reported separately and is not part of this deposit. The
   breeder centrepost (16.84 T) is kept distinct from the separate burner plug coil (26.49 T).

`scripts/KFE-033_verify_canon.py` asserts the public canon is present and the competing-interests line is exact.

## Changelog v1 -> v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract, banded-pill results
  scorecard, dark/light, print-clean, table of contents, page-per-section PDF.
- **Live data:** the frozen anchors, the shield trade, the removal-coefficient segments, the cartridge-life and
  cadence figures are shipped as CSV/JSON and rendered as inline figures regenerated from data.
- **Interlinking:** DataCite `relatedIdentifiers` to the centrepost-integrity overview, the REBCO radiation-tolerance
  ceiling, the register, the breeder platform, the operating-window synthesis, and the swap-logistics RAMI study; a
  human-readable `KFE-033_RELATED.md`.
- **KODEX married in:** code family linked at github.com/KronosFE/kronos-ml with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal, and a
  canon verifier.
