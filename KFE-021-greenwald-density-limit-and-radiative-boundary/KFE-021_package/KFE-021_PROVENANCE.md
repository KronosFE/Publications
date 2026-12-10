# Provenance & validation, KFE-021

## Source of the numbers
Every value in this record is a **frozen public-canon anchor**, carried verbatim from the Kronos public freeze
with its gate serial attached. The record does not re-derive physics; it holds each anchor exactly and records the
code that produced it and the conditions that make it hold. Full precision is not claimed beyond the public canon
rounding (for example the Greenwald fraction 0.35, the density headroom 2.9, the fusion gain 3.076).

## How the evidence was produced
Each gate names the code that produced it. The public code stack for the density-axis operating-window study:

| Domain | Code | Role |
|--------|------|------|
| Operating window and gain surface | KRONOS reduced-order engine (KODEX) | deterministic 0/1-D power-balance solve; design point and corner-grid gain window |
| Edge detachment (1-D) | UEDGE | finite-volume scrape-off-layer solve; target-temperature collapse and detachment onset |
| Edge detachment (1-D, seeded) | SD1D / Hermes-3 (BOUT++) | self-consistent scrape-off-layer solve with neutral recycling and nitrogen seeding |
| Edge detachment (2-D arbiter) | SOLPS-ITER (B2.5-EIRENE) | reference two-dimensional edge code; detachment arbiter and radiated-fraction requirement |
| Equilibrium geometry | FreeGS | free-boundary Grad-Shafranov solve supplying the scrape-off-layer connection length |
| Neutron source | OpenMC | Monte-Carlo neutronics cross-check of the source strength that sets the wall loading |

The operating-window map is produced by Newton iteration on the volume-averaged density and temperatures with an
H-factor-scaled confinement law and a collisional-radiative radiation term. Two campaigns drive the results: the
design-closure corner map (register serial KX-L1-A1), a three-by-three grid in Greenwald fraction and ion
temperature evaluated with a deterministic seed (20260726) for byte-reproducibility, returning the gain window
Q 2.735-3.460 and fusion power 58.6-118.9 MW; and the mission-point re-optimisation (register serial BR-L1-A2), a
ninety-nine-point scan around the anchor returning the source-strength and wall-loading invariant. The high-density
boundary is set by the edge solves (register serials BR-L2-A21 for UEDGE, HX-14b and HX-15b for SD1D/Hermes-3,
HX-14 and BR-L2-A11 for SOLPS-ITER) and cross-checked: the UEDGE divertor-to-upstream density ratio at onset
(n_t/n_u 31) agrees within ~15% with the one-dimensional arbiter (~27), and the SD1D, self-written and Lengyel
estimates agree that a sub-one-percent nitrogen seed detaches. The computationally dominant first-principles runs
ran on a GPU high-performance-computing campaign; the reduced-order corner grid and mission-point scans were run
and cross-checked on an in-house verification node. No hardware model or vendor is named.

## Validation standard
Two explicit verdict tiers, never conflated:
- **Closed-on-model**: the criterion holds on the frozen, independently reproduced operating-window solve and its
  edge-transport metrics, with any method condition stated plainly (for example the full-flux edge solve reported
  as an owed item, a condition and not a caveat).
- **Closed-demonstrated**: the named retirement experiment has measured the criterion on hardware.

A criterion is retired only by its named experiment, never by analysis alone. The margins are conservative by
construction: the Greenwald value is a power-dependent boundary, and the first-principles turbulent-transport
scaling of Giacomin et al. predicts a limit above the raw Greenwald value for reactor-scale plasmas at full power,
so operating at a Greenwald fraction near 0.35 sits below even the most pessimistic reading of the limit. The one
open item is carried as an honest, binding statement: the full-flux two-dimensional SOLPS-ITER edge solve for
config-22021 (gate BR-L2-A21-FF) is a deferred strengthening item, the one-dimensional integrator having been
stiff at the full exhaust flux; the qualitative conclusion is cross-method-agreed and does not depend on closing
it.

## Firewall (public-safe by construction)
This package is the **public physics evidence set**. Redaction applied:
1. **Column-level.** Internal working annotations, compute-environment hardware detail, intellectual-property
   framing, and financials are dropped; only serial, machine, layer, domain, title, and verdict are published.
   Compute descriptions are kept qualitative ("a GPU high-performance-computing campaign"), with no hardware model
   or vendor named.
2. **Scope-level.** No net-electricity claim is made for the breeder; no supply-chain, blueprint, or roadmap
   content beyond the public canon timeline appears; economics is reported separately and is not part of this
   deposit. The separate burner line is cited only to show the design-inside-the-window discipline is common to
   both product lines; the breeder (16.84 T centrepost) and burner (26.49 T plug) magnets are two distinct devices
   and are never conflated.

`scripts/KFE-021_verify_canon.py` asserts the public canon is present and the competing-interests line is exact.

## Changelog v1 -> v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract, banded-pill results
  scorecard, dark/light, print-clean, table of contents, page-per-section PDF.
- **Live data:** the frozen anchors, the Greenwald-fraction margin, the corner-grid gain window, the mission-point
  invariant and the edge-code detachment scan are shipped as CSV/JSON and rendered as inline figures regenerated
  from data.
- **Interlinking:** DataCite `relatedIdentifiers` to the breeder platform paper, the edge/scrape-off-layer paper,
  the confinement paper, the disruptions paper, the register, and the KODEX code family; a human-readable
  `KFE-021_RELATED.md`.
- **KODEX married in:** code family linked at github.com/KronosFE/kronos-ml with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal, and
  a canon verifier.
