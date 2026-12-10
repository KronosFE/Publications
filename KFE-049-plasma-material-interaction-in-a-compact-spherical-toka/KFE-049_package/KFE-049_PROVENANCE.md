# Provenance & validation, KFE-049

## Source of the numbers
Every value in this record is a **frozen public-canon anchor**, carried verbatim from the Kronos public freeze with
its gate serial attached. The record does not re-derive physics; it holds each anchor exactly and records the code
that produced it and the conditions that make it hold. Full precision is not claimed beyond the public canon rounding
(for example the deuterium-on-tungsten peak yield 1.35e-2 atoms per ion, the all-species tungsten peak 8.92e-2, the
divertor-alloy peak 1.44e-1, and the analytic deuterium-on-tungsten threshold 213 eV).

## How the evidence was produced
The forward model is the binary-collision approximation: the passage of an energetic ion through a solid is followed
as a sequence of screened-Coulomb two-body collisions interspersed with continuous electronic energy loss, and every
recoil that reaches the surface with normal kinetic energy above the surface binding energy is counted as sputtered.

| Domain | Code | Role |
|--------|------|------|
| Sputter-yield matrix | RustBCA (binary-collision approximation) | the full 36-case ion-on-surface yield map on tungsten and on the divertor alloy, with partial yields resolved natively for the five-component target (BR-L2-A27) |
| Analytic verification | Bohdansky-Yamamura yield + Sigmund threshold + Yamamura angular law | the parameter-free reductions used as the internal check: the threshold E_th = E_s / (gamma (1 - gamma)) gives 213 eV for deuterium on tungsten, coinciding with the code's 100 eV zeros |
| Erosion budget | KRONOS_TOOLKIT (KODEX) | the surface mass balance (recession rate, monolayer fluence) and the sheath closure E_imp = 2 T_i + 3 Z T_e |
| Reduced-order design point | KRONOS_TOOLKIT (KODEX) | design-point anchor set (BR-L1-A12) |

The matrix uses the frozen breeder design point (Q 3.076, P_fus 85.04 MW, delta -0.30, I_p 9.66 MA, centrepost
16.84 T). Each case launches 1e5 to 5e5 incident ions and their full recoil cascades; the alloy cases use the largest
samples because the light-element partial yields must be resolved to several significant figures. The Monte-Carlo
estimator has a statistical standard error that scales as the inverse square root of the number of sputtered atoms
recorded: at the alloy peak the relative error is 0.4%, at the deuterium-on-tungsten peak 2.7%, and in the
near-threshold tungsten cases it rises to about 15%, which is why those small yields are reported to two significant
figures. Three independent verification layers back the matrix: the internal, parameter-free coincidence between the
code's 100 eV zeros and the analytic threshold; agreement of the deuterium-on-tungsten peak with the accepted
literature yield of order 1e-2; and cross-checking against the frozen anchor BR-L2-A27, stamped independently
re-tested and reproduced. All runs use a fixed pseudo-random seed (20260726), so the matrix is regenerable
byte-for-byte. The matrix ran on a GPU high-performance-computing campaign inside a single version-controlled
evidence pipeline that also carries the neutron-transport, first-principles and edge-transport codes supplying the
boundary conditions and the alloy composition; no cost figures are reported anywhere, and no hardware model or vendor
is named.

## Validation standard
Two explicit verdict tiers, never conflated:
- **Closed-on-model**: the criterion holds on the frozen, independently reproduced binary-collision matrix, with any
  method condition stated plainly (for example the two-significant-figure precision of the near-threshold tungsten
  cases, a condition and not a caveat; the single-temperature evaluation of the alloy partial yields at the peak).
- **Closed-demonstrated**: the named retirement experiment has measured the criterion on hardware.

A criterion is retired only by its named experiment, never by analysis alone. The one open item is carried as an
honest, binding statement: these are physical-sputtering yields in the binary-collision approximation, without
chemical sputtering or redeposition-resolved surface evolution, both of which act to reduce net erosion below the
source-term values reported here, and both are the named next step set up as the real-time erosion/redeposition
tracker (feature KFE-CF-BR-033) that this reference set validates. The binary-collision approximation itself assumes
an amorphous target and independent binary collisions, so it does not resolve crystalline channelling or many-body
high-fluence morphology; for the low yields and refractory targets of interest these are second-order.

## Firewall (public-safe by construction)
This package is the **public physics evidence set**. Redaction applied:
1. **Column-level.** Internal working annotations, compute-environment hardware detail, intellectual-property
   framing, and financials are dropped; only serial, machine, layer, domain, title, and verdict are published.
   Compute descriptions are kept qualitative ("a GPU high-performance-computing campaign"), with no hardware model or
   vendor named.
2. **Scope-level.** No net-electricity claim is made for the breeder; no supply-chain, blueprint, or roadmap content
   beyond the public canon timeline appears; economics is reported separately and is not part of this deposit. The
   breeder is kept distinct from the D-3He tandem-mirror burner, which is a separate machine in a separate fuel cycle
   and is named by function throughout.

`scripts/KFE-049_verify_canon.py` asserts the public canon is present and the competing-interests line is exact.

## Changelog v1 -> v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract, banded-pill results
  scorecard, dark/light, print-clean, table of contents, page-per-section PDF.
- **Live data:** the frozen anchors, the peak-yield map, the thresholds and alloy speciation, and the sheath-closure
  and monolayer-fluence budget are shipped as CSV/JSON and rendered as inline figures regenerated from data.
- **Interlinking:** DataCite `relatedIdentifiers` to the register, the breeder platform, the divertor-exhaust
  down-select, the low-activation refractory alloys, the real-time detachment control, and the first-wall lifetime
  assessment; a human-readable `KFE-049_RELATED.md`.
- **KODEX married in:** code family linked at github.com/KronosFE/kronos-ml with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal, and a
  canon verifier.
