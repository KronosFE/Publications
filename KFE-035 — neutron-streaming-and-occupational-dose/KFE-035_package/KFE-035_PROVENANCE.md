# Provenance & validation, KFE-035

## Source of the numbers
Every value in this record is a **frozen public-canon anchor**, carried verbatim from the Kronos public freeze with
its gate serial attached. The record does not re-derive physics; it holds each anchor exactly and records the code
that produced it and the conditions that make it hold. Full precision is not claimed beyond the public canon
rounding (for example the source rate 3.009x10^19 per second, the leakage fraction 0.121, the net TBR with ports
1.12 single-null and 1.07 double-null, the tungsten-plug dose factor 0.15x, the first-wall shutdown activity
2.64x10^14 Bq/kg, and the Class-C index at or below 2.6x10^-3).

## How the evidence was produced
Each gate names the code that produced it. The public code stack for the streaming, breeding and shutdown-dose
account:

| Domain | Code | Role |
|--------|------|------|
| Neutron / photon transport | OpenMC + ENDF/B-VIII.0 | continuous-energy three-dimensional transport; the closed balance, breeding ratio, first-wall and breeder-zone spectra |
| CAD-faithful tracking | DAGMC | STEP-to-h5m faceting so ray-surface intersection runs on the machine's own CAD; as-built ducts and ports |
| Variance reduction | CADIS / FW-CADIS | adjoint-driven weight windows that concentrate histories on the streaming line of sight, restoring a workable figure of merit for deep penetrations |
| Activation / shutdown dose | ALARA (175-group VITAMIN-J) | rigorous-two-step inventory and decay-gamma source; matrix-exponential Bateman solve, transmutation tree to a 1e-7 truncation |
| Inventory cross-check | FISPACT-II | independent activation inventory on the same group structure |
| CAD geometry build | paramak / STEP tooling | parametric geometry construction |
| Reduced-order design point | KRONOS_TOOLKIT (KODEX) | design-point anchor set and the analytic streaming model |

The closed three-dimensional balance (BR-L1-A5) was run over 1.2x10^8 source histories; the CAD-faithful DAGMC
transport (BR-L2-A22) reproduces exact component volumes and returns a tritium-production rate of 1.014 +/- 0.004;
the R2S spectra (BR-L2-A23) were tallied on the three-dimensional OpenMC model in the 175-group VITAMIN-J structure
and normalized to the 85.04 MW design power. Convergence is governed by the Monte-Carlo relative error driven below
the reporting threshold by history count and CADIS weight windows, an uncollided-current cross-check of the
multigroup condensation (8.390x10^13 at the 1.89 MW/m^2 wall load against the tallied first-flight component), and
the activation matrix exponential verified against an analytic two-nuclide limit and the independent FISPACT-II
inventory. The overarching check is the global balance itself: leakage, absorption and multiplication sum to the
source to the reported 0.121 leakage fraction. Each transport and activation deck is archived with a fixed random
seed and a recorded nuclear-data revision, so the reported tallies regenerate byte-for-byte. The three-dimensional
transport ran on a GPU high-performance-computing campaign; the analytic streaming model and the CAD build were
supported on an in-house verification node, so that no reduced result enters the design record without a
reference-code check. No hardware model or vendor is named.

## Validation standard
Two explicit verdict tiers, never conflated:
- **Closed-on-model**: the criterion holds on the frozen, independently reproduced three-dimensional transport and
  the analytic streaming model, with any method condition stated plainly (for example the tungsten-plug dose factor
  as a dedicated penetration-streaming Monte-Carlo result, a condition and not a caveat).
- **Closed-demonstrated**: the named retirement experiment has measured the criterion on hardware.

A criterion is retired only by its named experiment, never by analysis alone. The streaming result sits squarely
within established fusion-neutronics practice: the a^2/L^2 line-of-sight law and the alpha^-2 dog-leg suppression are
the textbook results of duct-streaming theory, the tungsten-plug factor is consistent with high-Z plug attenuation
in port and diagnostic-penetration shielding studies, and the CADIS/FW-CADIS variance reduction follows the same
reasoning that governs device-scale Monte-Carlo shielding. The one open item is carried as an honest, binding
statement: the location-specific occupational dose rate at each named maintenance position (BR-L2-A23) is the staged
per-position tabulation of the same photon-transport step on the final built layout, requiring no new physics or
code, only the frozen layout.

## Firewall (public-safe by construction)
This package is the **public physics evidence set**. Redaction applied:
1. **Column-level.** Internal working annotations, compute-environment hardware detail, intellectual-property
   framing, and financials are dropped; only serial, machine, layer, domain, title, and verdict are published.
   Compute descriptions are kept qualitative ("a GPU high-performance-computing campaign"), with no hardware model
   or vendor named.
2. **Scope-level.** No net-electricity claim is made for the breeder; no supply-chain, blueprint, or roadmap content
   beyond the public canon timeline appears; economics is reported separately and is not part of this deposit. The
   waste classification is reported as the physics result (low-level waste, nothing greater-than-Class-C, tritium
   management setting the handling class), without any regulatory-posture or licensing argument.

`scripts/KFE-035_verify_canon.py` asserts the public canon is present and the competing-interests line is exact.

## Changelog v1 -> v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract, banded-pill results
  scorecard, dark/light, print-clean, table of contents, page-per-section PDF.
- **Live data:** the frozen anchors, the neutron balance, the breeding-fidelity ladder, the duct-streaming
  transmission and the R2S activation inventory are shipped as CSV/JSON and rendered as inline figures regenerated
  from data.
- **Interlinking:** DataCite `relatedIdentifiers` to the register, the breeder platform, the consumable centrepost,
  the isotopes and 14 MeV applications, the activation/waste-routing companion, and the strategic-materials platform;
  a human-readable `KFE-035_RELATED.md`.
- **KODEX married in:** code family linked at github.com/KronosFE/kronos-ml with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal, and a
  canon verifier.
