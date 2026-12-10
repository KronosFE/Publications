# KFE-091: The Plasma Diagnostic Suite and Real-Time State Estimation

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.84.
DOI **10.5281/zenodo.24546926** (supersedes 10.5281/zenodo.22645943).
Author: P. I. Ford. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
The **Hyperion** breeder diagnostic suite and its real-time state estimator. An autonomous controller can act only on
the state it can see, and in a compact spherical tokamak that state must be produced faster than the plant evolves, from
a diagnostic set that survives a 14 MeV neutron field and keeps working when individual channels drop out. This record
formalises the suite (magnetics, Thomson scattering, interferometry, bolometry, a neutron camera, an in-winding
NV-diamond channel) and its estimator as one Bayesian inverse problem, writes the forward observation model of each
channel and the maximum-a-posteriori estimator with its posterior covariance, and casts observability of the internal
state as the rank and conditioning of the Fisher information.

This is a **presentation and packaging** release of the public baseline, with minor corrections to wording and stated values. Every public number is held exactly to the
frozen v1 deposit; nothing is re-derived, and no value is changed.

## The headline anchors (public canon)
- **Graph-neural state estimator, gate KX-L1-A12.** A graph-neural-network reconstructor, identified as an amortised
  posterior-mean estimator over the sensor graph, recovers the plasma state and a quench precursor jointly at AUC
  **0.980** (above either single channel) at a reconstruction normalised RMS error of **0.396** on twin-synthetic data,
  and degrades gracefully rather than catastrophically as channels are removed.
- **Multi-modal fusion detector, gate KX-L1-A20.** A quadrature fusion of the uncorrelated fibre-Bragg strain-rate and
  magnetization channels reaches AUC **0.992** (against **0.976** and **0.921** alone) and a true-positive rate of
  **0.857** at a **1%** false-positive rate (**0.597** at 0.1%); the reconstructed ROC follows the binormal model and
  reproduces the frozen operating points to within **0.01**.
- **Precursor lead time, gate KX-L1-A20.** The fused detector issues its warning **47.2 ms** before the quench against
  **2.6 ms** for the raw magnetization signal, an about **18x** lead time.
- **Observability, gate AG-CX-30.** The reduced internal state (ambipolar potential, electron temperature and density,
  normalised pressure) is reconstructable from as few as **six** diagnostics at a mean coefficient of determination
  R-squared about **0.86**.
- **In-winding NV-diamond channel, gate KX-L1-A22.** A shot-noise-limited sensitivity **0.189 pT Hz^-1/2** at
  **125 kHz**; a **100 mT** conductor-scale quench step stands of order **10^9** above the per-shot floor, caught in a
  single 4 microsecond shot.
- **Design point.** The estimator holds the plasma state at I_p **9.66 MA**, Q **3.076**, P_fus **85.04 MW**,
  triangularity **-0.30**, centrepost peak field **16.84 T**; the burner plug coil (**26.49 T**) is a wholly separate
  magnet of the distinct burner product.

## The honest gate
One engineering gate bounds the claims. The in-winding NV sensor's **neutron tolerance** is the open item: the analytic
sensitivity assumes a dephasing time and readout contrast that degrade under the high background field, cryogenic
operation and neutron irradiation of the diamond. The mitigation is a registered model-fusion backup that retains
precursor discrimination at AUC at or above **0.95** with the NV channel degraded by up to **39x** (KFE-CF-SH-037); the
confirming irradiation-plus-charge-state study is the follow-on. The graph estimator's reconstruction NRMSE **0.396**
matches but does not beat the linear baselines (**0.384** interpolation, **0.354** ridge / linear-MMSE) on the
jointly-Gaussian synthetic set where linear-MMSE is provably optimal; its advantage is reserved for the non-Gaussian,
drifting-signature regime. All learned metrics are at twin-synthetic fidelity, and the physical-inversion analyzers for
the classical diagnostics are a staged, acceptance-gated build (SH-107 to SH-110, BR-71). None bears on the demonstrated
core.

## Contents of this package
```
KFE-091_README.md             this file
KFE-091_CITATION.cff          machine-readable citation
KFE-091_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-091_RELATED.md            human-readable interlink index
KFE-091_PROVENANCE.md         codes, canon anchor, firewall, v1->v2 changelog
KFE-091_REPRODUCE.md          environment + step-by-step re-run
KFE-091_DATA_DICTIONARY.md    field definitions for every data file
KFE-091_NOTICE.md             copyright + rights + no-competing-interests
KFE-091_LICENSE               Apache-2.0 (code / scripts)
KFE-091_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-091_CONTACT.md            public contact -> /contact
KFE-091_MANIFEST.txt          file list (generated)
KFE-091_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-091_public_anchors.json
data/     KFE-091_canonical_anchors.csv · KFE-091_diagnostics.csv · KFE-091_auc.csv · KFE-091_observability.csv · KFE-091_dropout.csv · KFE-091_leadtime.csv · KFE-091_nv.csv · KFE-091_gates.csv/.json
figures/  KFE-091_fig1_auc.{png,svg} · KFE-091_fig2_observability.{png,svg} · KFE-091_fig3_nvdeg.{png,svg} · KFE-091_figures_index.csv
scripts/  KFE-091_make_figures.py · KFE-091_verify_canon.py · KFE-091_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-091_make_figures.py        # regenerate all three figures from data/
python3 KFE-091_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property content, and no legal
or review meta. All numerical values are frozen public-canon anchors, each carrying its serial; the serials resolve in
the Physics De-Risking Register (KFE-001). The product lines are named by function: the breeder (Hyperion) is the machine
this suite instruments, with a fuel mission and no net-electricity claim; the burner (Aegis and MetroVolt) is a separate
machine. The breeder centrepost (16.84 T) and the burner plug coil (26.49 T) are held distinct throughout. The training
and sweep solves ran on a GPU high-performance-computing campaign; no hardware model or vendor is named, and no
compute-cost information is part of this record. Economics, siting and service-level content are reported separately and
are not part of this deposit.

Contact: **https://www.kronosfusionenergy.com/contact**
