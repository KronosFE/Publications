# KFE-030: Cryogenics and the Cold-Mass Thermal Budget of a High-Field Spherical-Tokamak Breeder

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.23.
DOI **10.5281/zenodo.24546824** (supersedes 10.5281/zenodo.22645840).
Authors: P. I. Ford, G. L. Kulcinski. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
The cryogenic case for **Hyperion**, the compact negative-triangularity spherical-tokamak breeder. The cold-mass
thermal budget decides whether a compact spherical tokamak can be built at all, because the toroidal-field current
must pass through the tightest radius in the machine, where the current density and the 14 MeV neutron flux are both
highest. This record establishes that high-temperature superconductivity is a requirement of the architecture, not
an optimisation: a fully-resistive centrepost would dissipate about 282 MW of ohmic heat, which is why the post is superconducting, while a fully superconducting REBCO centrepost replaces that dissipation with a cryogenic load of order 5 MW, which draws less refrigeration input than the resistive dissipation while at most about 18 percent of it is lifted from 4.5 K. It then derives the cold-mass heat balance channel by channel, shows that the
classical parasitic leaks close below 0.1 MW at 4.5 K, and closes the quench transient, its relief sizing, and the
thermal-stress margin as a coupled cryogenic-structural problem.

This is a **presentation and packaging** release of the public baseline, with minor corrections to wording and stated values. Every public number is held exactly to the
frozen v1 deposit; nothing is re-derived, and no value is changed.

## The headline anchors (public canon)
- **Why HTS is required, gate BR-CX-22.** A fully-resistive copper centrepost dissipates about **282 MW** of ohmic heat, the reason the post is superconducting; a fully superconducting REBCO post replaces it with a cryogenic load of
  order **5 MW**, whose refrigeration input runs from about **55 MW** (all at 80 K) to about **1.3 GW** (all at 4.5 K); it stays below the resistive dissipation while at most about **18 percent** of the load is lifted from 4.5 K. A hybrid keeps only a thin (~12%, ~39 MW) resistive innermost
  sacrificial layer in the region of highest neutron damage.
- **The classical parasitic budget closes, gate BR-CX-22.** Solid conduction, multilayer-insulation radiation, HTS current
  leads, demountable joints (QS-13), and steady AC loss sum to below **0.1 MW** at 4.5 K, two orders of magnitude
  under the register envelope.
- **Refrigeration and the wall-plug, gate BR-CX-22.** The Carnot penalty is about **263 W/W** at 4.5 K, about
  56 W/W at 20 K, and about 11 W/W at 80 K for a real plant (efficiency fraction 0.25); intercepting a watt at the
  80 K shield is about **24 times** cheaper than at 4.5 K, which is why staged shields keep the plant tractable.
- **The quench is intrinsically safe, gates QS-01/02/03/04/07.** REBCO normal-zone propagation is slow
  (~10.5 cm/s, 48x below a low-temperature superconductor), so a co-wound fibre (52 ms) plus a six-section dump caps
  the hot-spot at **63 K**, far inside the 1.10 s budget, where voltage-only detection (16.9 s) runs to destruction.
  A conduction-cooled dry winding removes the helium-expulsion hazard entirely; the channel-cooled fallback is
  bounded by a 5 mm relief passing 0.44 kg/s that holds the 20 MPa design pressure.
- **Cryogenic-structural coupling, gates QS-09/11/16.** The combined thermal and electromagnetic von Mises stress is
  **245 MPa** at the 63 K hot-spot (safety factor 3.3), against 476 MPa at a 200 K hot-spot (safety factor 1.7) and
  the 800 MPa allowable. The 316LN jacket leaks before it breaks: the critical flaw is ~333 mm at the operating
  stress, far above the 2 mm non-destructive-examination threshold.
- **Design point, gate BR-L1-A12.** I_p 9.66 MA, B_0 8.0 T, centrepost 16.84 T, R_0 1.20 m, aspect ratio 2.5,
  delta -0.30, kappa 2.0, Q 3.076, P_fus 85.04 MW; total toroidal-field current linking the post 48 MA.

## The honest finding
The single budgeted item still to be closed at full fidelity is the centrepost nuclear heating deposited into the
cold mass and its split across temperature stages, whose three-dimensional CAD-faithful evaluation is staged (gate
BR-CX-23). This term dominates the cold-mass balance and, through the 4.5 K load fraction, sets the cryoplant
wall-plug; until the full-fidelity map is stamped, it is bounded by the ~5 MW register envelope, within which the
parasitic budget already closes with two orders of magnitude to spare. We report it as an open gate rather than a
solved number.

## Contents of this package
```
KFE-030_README.md             this file
KFE-030_CITATION.cff          machine-readable citation
KFE-030_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-030_RELATED.md            human-readable interlink index
KFE-030_PROVENANCE.md         codes, canon anchor, firewall, v1->v2 changelog
KFE-030_REPRODUCE.md          environment + step-by-step re-run
KFE-030_DATA_DICTIONARY.md    field definitions for every data file
KFE-030_NOTICE.md             copyright + rights + no-competing-interests
KFE-030_LICENSE               Apache-2.0 (code / scripts)
KFE-030_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-030_CONTACT.md            public contact -> /contact
KFE-030_MANIFEST.txt          file list (generated)
KFE-030_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-030_public_anchors.json
data/     KFE-030_canonical_anchors.csv · KFE-030_budget.csv · KFE-030_refrigeration.csv · KFE-030_quench.csv · KFE-030_gates.csv/.json
figures/  KFE-030_fig1_budget.{png,svg} · KFE-030_fig2_refrigeration.{png,svg} · KFE-030_fig3_stress.{png,svg} · KFE-030_figures_index.csv
scripts/  KFE-030_make_figures.py · KFE-030_verify_canon.py · KFE-030_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-030_make_figures.py        # regenerate all three figures from data/
python3 KFE-030_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property content, and no
legal or review meta. All numerical values are frozen public-canon design-point anchors, each carrying its gate
serial; the serials resolve in the Physics De-Risking Register (KFE-001). The breeder makes no net-electricity
claim, and economics is reported separately and is not part of this deposit. The cryogenic case here is for the
breeder centrepost at 16.84 T and should not be conflated with the burner plug coil at 26.49 T, a distinct magnet
in a distinct device. The first-principles transport and finite-element work ran on a GPU high-performance-computing
campaign; the reduced-order models were cross-checked on an in-house verification node, with no hardware model or
vendor named.

Contact: **https://www.kronosfusionenergy.com/contact**
