# KFE-082: A Real-Time Control Suite for a Compact Negative-Triangularity Spherical-Tokamak Breeder

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.75.
DOI **10.5281/zenodo.24546910** (supersedes 10.5281/zenodo.22645809).
Author: P. I. Ford. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
The real-time control suite for the **Hyperion** breeder. A compact, high-current spherical tokamak leaves little time to
react and no room for an uncontrolled excursion, so its controllers must be fast, coordinated, and provably safe at once.
This record presents a family of seventeen closed-loop controllers spanning core profile, plasma shape, vertical stability,
q-profile and solenoid-free current ramp, unified beneath a single certified control-barrier safety layer. The plant is
written as a control-affine coupling of the Grad-Shafranov equilibrium, the poloidal-flux current-diffusion equation, a
flux-driven transport closure and the axisymmetric conductor circuit.

This is a **presentation and packaging** release of the public baseline, with minor corrections to wording and stated values. Every public number is held exactly to the
frozen v1 deposit; nothing is re-derived, and no value is changed.

## The headline anchors (public canon)
- **The certified safety clamp, demonstrated, gate KX-L1-A13.** The control-barrier-function quadratic program projects any
  commanded action onto the nearest action keeping the closed loop inside the certified safe set betaN at or below 3.5.
  Across 100 episodes it holds the peak at the boundary (**3.500**) with the barrier value non-negative throughout, forward
  invariance, and zero violations, against a peak **4.200** and **50** violations for the unclamped policy, using a bounded
  command u in **[1.06, 1.25]**. In an injected-fault stress test it catches **3000** of 3000 unsafe actions with zero
  escapes over **150,000** control steps.
- **Reproduced free-boundary shape, gate BR-L1-A12.** The free-boundary solve converges at I_p **9.66 MA** with
  triangularity **-0.334**, q95 **2.90**, internal inductance **1.40**, poloidal beta **0.371** and operating normalized
  beta **2.13**, a **1.64x** margin to the ideal-wall / safe-set boundary of 3.5.
- **Stability margins, gate BR-L2-A19.** Mercier and ballooning stable on every surface with q greater than 1; the binding
  external-kink margin is **1.15 to 1.31x** the no-wall Troyon coefficient of **2.8**.
- **Flux-driven confinement, gate BR-L1-A11.** Confinement time **0.410 s** against a **0.358 s** reference, an effective
  H98 about **0.94**, with a residual floor of **0.61** that reflects the near-marginal negative-triangularity limit cycle.
- **Solenoid-free flat-top, gate BR-L1-A7.** The ramp controller reaches the **9.656 MA** flat-top at Q **3.076** with no
  central-solenoid loop-voltage source, the flat-top current carried entirely by bootstrap and auxiliary drive.
- **Equilibrium surrogate, gate KX-L1-A11.** The kilohertz reconstruction the controllers linearize reaches an RMS flux
  error of **0.139%** of range against the free-boundary solver (companion KFE-078).

## The honest gate
Two honest caveats bound the claims. First, the strongly-shaped column is vertically unstable on the ideal-MHD timescale,
and this is the one open flag in the suite: the free-boundary solve sits at an elevated elongation (**2.47** against the
design **2.0**), so the shape-and-vertical-stability controller (BR-003) must actively hold the vertical position against a
fast growth rate. Second, the closed-loop control results reported here are twin-synthetic: the safety-clamp episodes and
the solenoid-free ramp trajectory are numerically generated on the reduced model, with a hardware-in-the-loop bench as the
confirming measurement and the gate to full-plant authority. The CBF clamp itself is demonstrated; the reproduced physics
setpoints are frozen anchors; the remaining tracking controllers are built to the demonstrated certified pattern and are
stated as pre-registered acceptance targets, not measured closed-loop results.

## Contents of this package
```
KFE-082_README.md             this file
KFE-082_CITATION.cff          machine-readable citation
KFE-082_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-082_RELATED.md            human-readable interlink index
KFE-082_PROVENANCE.md         codes, canon anchor, firewall, v1->v2 changelog
KFE-082_REPRODUCE.md          environment + step-by-step re-run
KFE-082_DATA_DICTIONARY.md    field definitions for every data file
KFE-082_NOTICE.md             copyright + rights + no-competing-interests
KFE-082_LICENSE               Apache-2.0 (code / scripts)
KFE-082_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-082_CONTACT.md            public contact -> /contact
KFE-082_MANIFEST.txt          file list (generated)
KFE-082_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-082_public_anchors.json
data/     KFE-082_canonical_anchors.csv · KFE-082_cbf.csv · KFE-082_margins.csv · KFE-082_transport.csv · KFE-082_ramp.csv · KFE-082_vsgrowth.csv · KFE-082_latency.csv · KFE-082_controllers.csv · KFE-082_gates.csv/.json
figures/  KFE-082_fig1_cbf.{png,svg} · KFE-082_fig2_margins.{png,svg} · KFE-082_fig3_vsgrowth.{png,svg} · KFE-082_figures_index.csv
scripts/  KFE-082_make_figures.py · KFE-082_verify_canon.py · KFE-082_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-082_make_figures.py        # regenerate all three figures from data/
python3 KFE-082_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property content, and no legal or
review meta. All numerical values are frozen public-canon anchors, each carrying its serial; the serials resolve in the
Physics De-Risking Register (KFE-001). The product lines are named by function: the breeder (Hyperion) is the machine this
control suite serves, with a fuel mission and no net-electricity claim; the burner (Aegis and MetroVolt) is a separate
machine. The breeder centrepost (16.84 T) and the burner plug coil (26.49 T) are held distinct throughout, and no control
result borrows a plug-coil number. The training and sweep solves ran on a GPU high-performance-computing campaign; no
hardware model or vendor is named, and no compute-cost information is part of this record. Economics, siting and
service-level content are reported separately and are not part of this deposit.

Contact: **https://www.kronosfusionenergy.com/contact**
