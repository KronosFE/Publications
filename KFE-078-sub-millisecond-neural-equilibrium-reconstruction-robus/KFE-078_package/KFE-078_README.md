# KFE-078: Sub-Millisecond Neural Equilibrium Reconstruction Robust to Sensor Dropout

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.71.
DOI **10.5281/zenodo.24546903** (supersedes 10.5281/zenodo.22645801).
Authors: P. I. Ford, G. L. Kulcinski. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
A real-time reconstruction stack for the **Hyperion** breeder. Every control decision in a compact spherical tokamak
begins with the equilibrium, and in a nuclear device that equilibrium must be reconstructed faster than the plant,
verified against the governing physics, and kept trustworthy when a diagnostic degrades or drops out under a neutron
field. This record formalises and demonstrates a physics-informed neural surrogate for the poloidal flux, a graph
virtual-sensor mesh that assimilates the diagnostics and watches for disruption and quench precursors, a
radiation-survivable in-winding NV-diamond channel, and a calibrated-uncertainty and epistemic-gating layer that defers
to a deterministic baseline when the plant leaves the validated envelope.

This is a **presentation and packaging** release of the public baseline, with minor corrections to wording and stated values. Every public number is held exactly to the
frozen v1 deposit; nothing is re-derived, and no value is changed.

## The headline anchors (public canon)
- **Solver-grade equilibrium at control latency, gate KX-L1-A11.** A physics-informed surrogate reconstructs the
  poloidal flux of the frozen negative-triangularity equilibrium (I_p **9.66 MA**, Q **3.076**, P_fus **85.04 MW**,
  triangularity **-0.30**) to RMS **0.139%** of range against a free-boundary Grad-Shafranov reference, inside the **1%**
  acceptance target and improving a prior **1.79%**, at a **2877x** speedup (**0.87 ms** vs **about 2.5 s**). The
  discretised Grad-Shafranov operator residual is **0.32%** on the interior, certifying physical consistency; the maximum
  error **4.39%** sits at the X-point.
- **Precursor discrimination, gates KX-L1-A12 / A20.** A learned GNN state estimator reaches AUC **0.980**, above the
  magnetization (**0.977**) and strain-rate (**0.917**) channels; the quadrature fusion reaches **0.992** with a
  true-positive rate **0.852** at a **1%** false-positive rate, reproduced across implementations to five significant
  figures (**0.99166** vs **0.99165**).
- **Precursor lead time, gate KX-L1-A20.** The fused precursor buys **47.2 ms** of quench warning against **2.6 ms** for
  terminal-voltage detection, an **about 18x** margin; the fused window-statistic SNR **3.38** is the quadrature sum of
  **2.00** (strain) and **2.78** (magnetization).
- **In-winding NV-diamond channel, gate KX-L1-A22.** A shot-noise-limited sensitivity **0.189 pT Hz^-1/2** at **125 kHz**;
  a **100 mT** quench step stands about **1.5e9** above the per-shot floor.
- **Radiation retention, gate SH-037.** A model-fusion backup holds the fused precursor AUC at or above the **0.95**
  acceptance floor with the NV channel degraded by up to **39x** (an acceptance-gated target).
- **Calibrated uncertainty, gates KX-L1-A5 / A14.** A **40,000**-sample joint envelope places the gain at mean **3.847**
  with a 5th/95th band **1.34 to 8.51** containing the frozen **3.076** and a mean fusion power **85.5 MW** consistent
  with **85.04 MW**; split-conformal intervals carry a distribution-free coverage guarantee at the **90%** operating
  point, and a Mahalanobis out-of-distribution gate hands authority to a deterministic Simplex fallback off-envelope.

## The honest gate
One assumption bounds the equilibrium claim. The surrogate is demonstrated as a **single-configuration** reconstruction
of the frozen breeder operating point; the parametric generalisation across poloidal beta, plasma current and shape is
the open modelling item. Two related items are registered work: the graph estimator's reconstruction advantage is
unproven on real non-Gaussian signals (on the jointly-Gaussian synthetic set the mesh NRMSE **0.396** matches but does
not beat the linear baselines **0.354 to 0.384**, where linear-MMSE is provably optimal), and the in-winding NV sensor's
neutron tolerance (the **39x** retention of criterion C5, SH-037) is an acceptance target whose confirming
irradiation-plus-charge-state study is the follow-on. None bears on the demonstrated core.

## Contents of this package
```
KFE-078_README.md             this file
KFE-078_CITATION.cff          machine-readable citation
KFE-078_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-078_RELATED.md            human-readable interlink index
KFE-078_PROVENANCE.md         codes, canon anchor, firewall, v1->v2 changelog
KFE-078_REPRODUCE.md          environment + step-by-step re-run
KFE-078_DATA_DICTIONARY.md    field definitions for every data file
KFE-078_NOTICE.md             copyright + rights + no-competing-interests
KFE-078_LICENSE               Apache-2.0 (code / scripts)
KFE-078_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-078_CONTACT.md            public contact -> /contact
KFE-078_MANIFEST.txt          file list (generated)
KFE-078_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-078_public_anchors.json
data/     KFE-078_canonical_anchors.csv · KFE-078_recon.csv · KFE-078_roc.csv · KFE-078_leadtime.csv · KFE-078_nv.csv · KFE-078_radhard.csv · KFE-078_uq.csv · KFE-078_gates.csv/.json
figures/  KFE-078_fig1_recon.{png,svg} · KFE-078_fig2_roc.{png,svg} · KFE-078_fig3_radhard.{png,svg} · KFE-078_figures_index.csv
scripts/  KFE-078_make_figures.py · KFE-078_verify_canon.py · KFE-078_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-078_make_figures.py        # regenerate all three figures from data/
python3 KFE-078_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property content, and no legal
or review meta. All numerical values are frozen public-canon anchors, each carrying its serial; the serials resolve in
the Physics De-Risking Register (KFE-001). The product lines are named by function: the breeder (Hyperion) is the machine
this reconstruction stack serves, with a fuel mission and no net-electricity claim; the burner (Aegis and MetroVolt) is a
separate machine. The breeder centrepost (16.84 T) and the burner plug coil (26.49 T) are held distinct throughout. The
training and sweep solves ran on a GPU high-performance-computing campaign; no hardware model or vendor is named, and no
compute-cost information is part of this record. Economics, siting and service-level content are reported separately and
are not part of this deposit.

Contact: **https://www.kronosfusionenergy.com/contact**
