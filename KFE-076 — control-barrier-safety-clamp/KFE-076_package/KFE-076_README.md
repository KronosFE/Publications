# KFE-076: A Certified Control-Barrier Safety Filter for Fusion Control

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.69.
DOI **10.5281/zenodo.24546899** (supersedes 10.5281/zenodo.22645716).
Author: P. I. Ford. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
A deterministic, control-barrier-certified **safety filter** for the compact spherical-tokamak **breeder (Hyperion)**.
A nuclear-regulated fusion machine must guarantee that every automated actuation keeps the plasma inside a declared
safe operating envelope, and it must do so in a way an auditor can check, not merely trust. Learned and
optimisation-based controllers deliver performance but, by themselves, provide no such guarantee. The filter sits
between an arbitrary nominal controller and the actuators and returns the minimum-norm edit of the command that keeps
the operating point inside a safe set defined by three operational barriers, a Greenwald/first-wall-load density
margin, a normalised-pressure margin, and a q-kink margin. Because the actuation is diagonal the filter decouples into
three closed-form one-dimensional projections, so it runs solver-free in constant time, with a proof and a reproducible
zero-escape verification.

This is a **presentation and packaging** release of the public baseline, with minor corrections to wording and stated values. Every public number is held exactly to the
frozen v1 deposit; nothing is re-derived, and no value is changed.

## The headline anchors (public canon)
- **Certified beta_N clamp, gate KX-L1-A13.** From the design-point anchor (Q 3.076, P_fus 85.04 MW, I_p 9.66 MA,
  beta_N,0 1.532) an unfiltered greedy controller (u 1.25) drives beta_N to **4.200** and violates the barrier on
  **50 of 100** steps (min h **-0.20**), while the filtered controller holds beta_N <= **3.500** with min h **+0.000**
  and **0 of 100** violations, using authority confined to **u in [1.061, 1.250]** and never touching the actuator floor
  u_min **0.5**, so the certificate is not an artefact of saturation.
- **Closed form exact, gate KX-L1-A13.** The closed-form projection matches a general quadratic-program solver to
  machine precision, L-infinity residual **2.2 x 10^-16**: the solver-free filter is exact, not approximate.
- **Adversarial verification at scale, gate KX-L1-A13.** Over **3000 of 3000** deliberately unsafe proposed actions the
  filter projects every one back into the safe set, **0 escapes** across **150,000** filtered steps, with the barrier
  non-negative throughout.
- **Latency-split hardware floor, gate KX-L1-A13.** The closed form compiles to a look-up-table tier that enforces the
  barrier at **~0.055 microseconds**, beneath a software tier at **~42 microseconds**, so enforcement never waits on
  the learned controller.
- **Provenance-conditioned certificate (honest finding), gate KX-L1-A13.** Forward invariance is preserved on
  **10 of 10** barrier-preservation trials when the calibration feeding the barrier passes a signed-lineage integrity
  gate, and on only **1 of 10** when it does not: the deterministic proof rests on a data-integrity precondition, and
  lineage is load-bearing for safety.
- **Precursor ensemble, gate KX-L1-A20.** A fused strain-plus-magnetization quench-precursor detector reaches an
  area-under-ROC of **0.992** fused, against **0.976** magnetization-alone and **0.921** strain-alone, with a fused
  precursor lead of **47.2 ms**.
- **The surrounding de-risking layer, at honest maturity, gate KX-L1-A14.** A Bayesian-optimisation surrogate reaches a
  leave-one-out R2 of **0.987** on a pilot design (caveat carried); a tensor-train transport surrogate reaches a
  relative-L2 of **1.0 x 10^-4**; the centrepost remaining-useful-life prognostic places the p10/p50/p90 cartridge life
  at **0.084 / 0.166 / 0.333** full-power years.

## The honest findings
Two findings are carried openly rather than smoothed. First, the certificate is **provenance-conditioned** (10/10 with
the integrity gate, 1/10 without), stated as an explicit precondition of the theorem, not a buried caveat. Second, a
**pre-registered negative**: a physics-informed neural network intended as a fast native equilibrium solver reaches
only **1.4%** relative-L2 error, missing its **1.0%** acceptance target. It is reported as a miss; it does not affect
the safety guarantee, which does not depend on the PINN. The guarantee is scoped to the reduced-order
operating-envelope model and the declared disturbance bound; elevating it to a plant guarantee requires validating the
model against higher-fidelity core-transport, neoclassical and disruption simulation, named here as required-next.

## Contents of this package
```
KFE-076_README.md             this file
KFE-076_CITATION.cff          machine-readable citation
KFE-076_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-076_RELATED.md            human-readable interlink index
KFE-076_PROVENANCE.md         codes, canon anchor, firewall, v1->v2 changelog
KFE-076_REPRODUCE.md          environment + step-by-step re-run
KFE-076_DATA_DICTIONARY.md    field definitions for every data file
KFE-076_NOTICE.md             copyright + rights + no-competing-interests
KFE-076_LICENSE               Apache-2.0 (code / scripts)
KFE-076_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-076_CONTACT.md            public contact -> /contact
KFE-076_MANIFEST.txt          file list (generated)
KFE-076_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-076_public_anchors.json
data/     KFE-076_canonical_anchors.csv - KFE-076_clamp_trajectory.csv - KFE-076_maturity.csv - KFE-076_adversarial.csv - KFE-076_assurance_ladder.csv - KFE-076_provenance.csv - KFE-076_gates.csv/.json
figures/  KFE-076_fig1_clamp.{png,svg} - KFE-076_fig2_barrier.{png,svg} - KFE-076_fig3_maturity.{png,svg} - KFE-076_figures_index.csv
scripts/  KFE-076_make_figures.py - KFE-076_verify_canon.py - KFE-076_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-076_make_figures.py        # regenerate all three figures from data/
python3 KFE-076_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property content, and no legal
or review meta. All numerical values are frozen public-canon anchors, each carrying its gate serial; the serials
resolve in the Physics De-Risking Register (KFE-001). The product lines are named by function: the breeder (Hyperion)
is the machine whose control envelope is certified here and carries a fuel mission, making no net-electricity claim;
the burner (Aegis and MetroVolt) is the separate power machine. The guarantee is for the reduced-order
operating-envelope model and the declared disturbance bound, both stated openly. The verification and the surrounding
analyses ran on a GPU high-performance-computing campaign; no hardware model or vendor is named, and no compute-cost
information is part of this record.

Contact: **https://www.kronosfusionenergy.com/contact**
