# KFE-103: A Tensor-Network Kinetic Solver for Fusion Transport

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.96.
DOI **10.5281/zenodo.24546945** (supersedes 10.5281/zenodo.22645768).
Author: P. I. Ford. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
A numerical-methods record: it establishes that the **kinetic distribution function** of a collision-relevant fusion
transport model is strongly **compressible** in a low-rank tensor-network (matrix-product-state, or tensor-train)
representation, and that the compression yields a classical **solver** on present-day hardware, not merely a storage
economy. Kinetic physics lives on a six-dimensional phase space whose dense grid is astronomically large to store and
worse to advance; this is the curse of dimensionality that keeps first-principles kinetics out of an engineering design
loop. Borrowing the mathematics that lets quantum many-body physics solve exponentially large lattice problems, this
record shows, on a clean and fully analysable kinetic test, that the physically realised distribution sits firmly in the
compressible regime, and gives the machinery that turns that observation into a solver.

This is a **presentation and packaging** release of the public baseline, with minor corrections to wording and stated values. Every public number is held exactly to the
frozen v1 deposit; nothing is re-derived, and no value is changed. This is a **quantum / tensor-network** record, so its
code family is published at **github.com/KronosFE/kronos-quantum**.

## The headline anchors (public canon, gate KX-L1-A16)
- **Exponential error decay.** On a one-dimensional-in-space, one-dimensional-in-velocity Bhatnagar-Gross-Krook (BGK)
  test, discretised on a periodic **128x64** grid (collision rate nu = 1, 600 steps to t ~ 1.963) and advanced entirely
  inside the compressed manifold, the relative-L2 error of the distribution against the dense reference falls
  exponentially with bond dimension, well fit by **e^(-1.34 chi)** over the clean-decay window 3 <= chi <= 16, from
  **1.8e-1** at chi=1 to **2.2e-10** at chi=16.
- **Engineering accuracy at low rank.** The 1e-5 tolerance is crossed by chi=7; the relative-L2 error is **2.9e-6** at
  **chi=8**, where the low-rank factors occupy **0.19x** the dense grid (0.188 exact). A handful of separable
  space-velocity modes capture the distribution to one part in a million.
- **The moments inherit the convergence.** The density error is **1.1e-6** and the temperature error **2.8e-6** at
  chi=8, at or below the field error, so the truncation does not corrupt the conserved quantities at the working rank.
- **Convergence to the dense reference.** The error reaches the double-precision floor (about **6e-14**) by **chi=24**
  and does not improve thereafter, certifying that the truncation is the only approximation.
- **Bounded entanglement entropy.** The Schmidt entanglement entropy of the converged distribution saturates below
  **0.1 nats**, overwhelmingly concentrated in the first mode (**p1 > 0.98**) and essentially converged by chi=3: the
  area-law signature that makes it compressible.
- **A solver, not a storage trick.** The streaming and affine-collision maps act as low-bond matrix-product operators on
  the compressed state, re-truncated by a singular-value decomposition each step; the state never returns to dense form.
- **An exponential-to-linear crossover.** For the general d-dimensional problem the dense storage N^d becomes the linear
  dN chi^2 and the dense per-step arithmetic O(N^d) becomes one compressed step of order dN w^2 chi^2 + dN chi^3 with
  streaming operator bond w of order d; a derived, exact formula evaluation that motivates carrying the method to the
  five- and six-dimensional gyrokinetic problem. No solve is claimed at d > 2.
- **Design context (public canon).** The frozen Hyperion breeder operating point, which sets the transport the method is
  staged to accelerate: P_fus 85.04 MW, Q 3.076, I_p 9.66 MA, B_0 8.0 T, centrepost 16.84 T, R_0 1.20 m, aspect ratio
  2.5, delta -0.30, kappa 2.0. The companion mirror burner is a distinct product with a distinct plug-coil magnet
  (26.49 T, Q_E 1.318, eta_DEC 0.70 (design basis; 0.49 floor)); the two magnets are never conflated. Nothing here is a transport-physics claim
  about either machine.

## The honest gate
The demonstration is a collision-dominated 1D1V BGK problem, and BGK relaxation drives the distribution toward
near-separable Maxwellians, the friendliest possible case for a low-rank representation. Collisionless fine-scale
velocity-space filamentation (Landau damping, nonlinear gyrokinetic turbulence) generically grows the entanglement
entropy and hence the bond dimension; the exponential decay measured here is not guaranteed to survive into that regime,
and quantifying the rank growth of the fully nonlinear six-dimensional gyrokinetic distribution at reactor parameters is
the open question. Separately, the cost of the collision operator and of the truncation sweeps in the genuine five- or
six-dimensional tensor-train setting is a carried, defined risk, not a measured quantity.

## Contents of this package
```
KFE-103_README.md             this file
KFE-103_CITATION.cff          machine-readable citation
KFE-103_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-103_RELATED.md            human-readable interlink index
KFE-103_PROVENANCE.md         codes, canon anchor, firewall, v1->v2 changelog
KFE-103_REPRODUCE.md          environment + step-by-step re-run
KFE-103_DATA_DICTIONARY.md    field definitions for every data file
KFE-103_NOTICE.md             copyright + rights + no-competing-interests
KFE-103_LICENSE               Apache-2.0 (code / scripts)
KFE-103_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-103_CONTACT.md            public contact -> /contact
KFE-103_MANIFEST.txt          file list (generated)
KFE-103_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-103_public_anchors.json
data/     KFE-103_rank_error.csv - KFE-103_singular_spectrum.csv - KFE-103_entropy.csv - KFE-103_dim_scaling.csv - KFE-103_canonical_anchors.csv - KFE-103_gates.csv/.json
figures/  KFE-103_fig1_decay.{png,svg} - KFE-103_fig2_spectrum.{png,svg} - KFE-103_fig3_dim.{png,svg} - KFE-103_figures_index.csv
scripts/  KFE-103_make_figures.py - KFE-103_verify_canon.py - KFE-103_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-103_make_figures.py        # regenerate all three figures from data/
python3 KFE-103_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property content, and no legal
or review meta. All numerical values are frozen public-canon anchors, and every headline numerical-methods quantity is
the single frozen gate KX-L1-A16, which resolves in the Physics De-Risking Register (KFE-001). This is a
numerical-methods result about the representability of the kinetic state, not a transport-physics claim about either
machine; the breeder makes no net-electricity claim, and economics is reported separately and is not part of this
deposit. The dense reference is a machine-precision workstation solve; the scale-up tensor-train linear algebra and the
reference nonlinear-gyrokinetic ground truth ran on a GPU high-performance-computing campaign, with no hardware model or
vendor named.

Contact: **https://www.kronosfusionenergy.com/contact**
