# KFE-022: Peeling-Ballooning Access to the ELM-Free Pedestal at Negative Triangularity

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.15.
DOI **10.5281/zenodo.24546810** (supersedes 10.5281/zenodo.22645949).
Authors: P. I. Ford, G. L. Kulcinski. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
The edge-stability case for **Hyperion**, the compact negative-triangularity spherical-tokamak breeder. A Type-I
edge-localized mode (ELM) is among the most demanding loads a fusion first wall must survive, and much of the
conventional reactor programme spends control authority (resonant magnetic perturbation coils, pellet pacing) to
mitigate it. The Hyperion breeder avoids the load structurally: at delta = -0.30 the edge carries no pressure
pedestal, so the coupled peeling-ballooning trajectory never reaches the stability boundary and there is no Type-I
ELM cycle to drive. This record formulates the edge-stability problem from the ideal-MHD energy principle, reduces
the high-toroidal-number limit to the Connor-Hastie-Taylor ballooning equation, locates the frozen operating point
inside the computed first-stability boundary, and converts the ELM-free property into the first-wall load it
removes.

This is a **presentation and packaging** release of the public baseline, with minor corrections to wording and stated values. Every public number is held exactly to
the frozen v1 deposit; nothing is re-derived, and no value is changed.

## The headline anchors (public canon)
- **Ballooning first-stability boundary, gate BR-L2-A19.** A Connor-Hastie-Taylor shooting solver returns a
  boundary alpha_crit ~ 0.6 s that reproduces the textbook s-alpha first-stability curve (convergence below 0.3%).
- **ELM-free edge, gate BR-CX-08.** The frozen negative-triangularity edge (alpha_e ~ 0.42, s ~ 0.95) sits a
  factor **1.45** inside the boundary (alpha_crit 0.61 at the edge shear). Negative triangularity inhibits the
  low-to-high-confinement (L-H) transition, so no pedestal forms and the coupled peeling-ballooning growth rate is
  negative for every toroidal number.
- **Removed transient, gate BR-CX-08.** The design removes a Type-I ELM transient of order **1028 MW/m2**, about
  **128x** the steady divertor load, leaving the plasma-facing components a steady detachable flux rather than
  impulsive megajoule pulses.
- **Retained steady load, gate BV-06.** The steady single-null divertor load is **8.0 MW/m2** (4.4 MW/m2 with a
  double null), held below the CuCrZr stationary limit of 4.0 MW/m2 at ~94% radiated fraction with a modest
  impurity seed.
- **Resonant-coil-free operation, gate BR-CX-33.** The 2/1 locked-mode penetration threshold reaches ~1e-3 at the
  canon Greenwald fraction 0.30, a factor **2.3** above the intrinsic error field (~4e-4) at a <=1 mm assembly
  tolerance; resonant magnetic perturbation coils are not required to control ELMs, and the residual field does not
  lock a tearing mode.
- **Design point, gate BR-L1-A12.** I_p 9.66 MA, B_0 8.0 T, centrepost 16.84 T, R_0 1.20 m, aspect ratio 2.5,
  delta -0.30, kappa 2.0, Q 3.076, P_fus 85.04 MW, with confinement H_98 ~ 1 retained through the quiescent core.

## The honest finding
The exact value of the frozen edge state (alpha_e, j_e) is fixed here by the reduced edge-transport model. The
first-principles flux-driven edge-gradient solve (TGYRO, GACODE; gate BR-CX-08) that pins it to high fidelity is
staged. That refinement moves the **margin** of the stability picture (how far inside the boundary the operating
point sits), not the **conclusion**, which follows from the absence of an L-H transition and a pedestal at
delta = -0.30. The ELM-absence verifier (KFE-CF-BR-076) that carries the condition into operations as a real-time
peeling-ballooning proximity metric is scheduled on the build-and-view track.

## Contents of this package
```
KFE-022_README.md             this file
KFE-022_CITATION.cff          machine-readable citation
KFE-022_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-022_RELATED.md            human-readable interlink index
KFE-022_PROVENANCE.md         codes, canon anchor, firewall, v1->v2 changelog
KFE-022_REPRODUCE.md          environment + step-by-step re-run
KFE-022_DATA_DICTIONARY.md    field definitions for every data file
KFE-022_NOTICE.md             copyright + rights + no-competing-interests
KFE-022_LICENSE               Apache-2.0 (code / scripts)
KFE-022_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-022_CONTACT.md            public contact -> /contact
KFE-022_MANIFEST.txt          file list (generated)
KFE-022_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-022_public_anchors.json
data/     KFE-022_canonical_anchors.csv · KFE-022_ballooning.csv · KFE-022_heatloads.csv · KFE-022_errorfield.csv · KFE-022_gates.csv/.json
figures/  KFE-022_fig1_ballooning.{png,svg} · KFE-022_fig2_heatloads.{png,svg} · KFE-022_fig3_errorfield.{png,svg} · KFE-022_figures_index.csv
scripts/  KFE-022_make_figures.py · KFE-022_verify_canon.py · KFE-022_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-022_make_figures.py        # regenerate all three figures from data/
python3 KFE-022_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property content, and no
legal or review meta. All numerical values are frozen public-canon design-point anchors, each carrying its gate
serial; the serials resolve in the Physics De-Risking Register (KFE-001). The breeder makes no net-electricity
claim, and economics is reported separately and is not part of this deposit. The computationally dominant
gyrokinetic and transport layers ran on a GPU high-performance-computing campaign; the ballooning and equilibrium
solves of this paper were cross-checked on an in-house verification node, with no hardware model or vendor named.

Contact: **https://www.kronosfusionenergy.com/contact**
