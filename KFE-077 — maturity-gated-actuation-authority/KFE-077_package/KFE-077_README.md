# KFE-077: Maturity-Gated Actuation Authority

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.70.
DOI **10.5281/zenodo.24546902** (supersedes 10.5281/zenodo.22645795).
Authors: P. I. Ford, G. L. Kulcinski. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
A control-governance law that binds the verification-and-validation credibility of each subsystem's models to the
actuation authority the automation is permitted at runtime. A controller or a learned advisor on a nuclear-regulated
machine should be trusted with exactly as much authority as the evidence behind its models can justify. This record
makes that principle quantitative and auditable: a static PCMM credibility index, a runtime trust built from a
calibrated conformal membership and an independent model-plant divergence monitor, a monotone authority envelope, and a
projection that makes the guarantee hard rather than advisory.

This is a **presentation and packaging** release of the public baseline, with minor corrections to wording and stated values. Every public number is held exactly to the
frozen v1 deposit; nothing is re-derived, and no value is changed.

## The headline anchors (public canon)
- **Authority is bound to evidence.** The six PCMM axes of a subsystem (representation, physics, code verification,
  solution verification, model validation, uncertainty quantification) aggregate by a conservative weakest-link power
  mean into a maturity index m_s in [0, 1]. The runtime trust T(x) = M(x) g(D) multiplies a calibrated conformal
  validated-envelope membership with an independent divergence monitor, so a single degraded signal withdraws authority.
  The effective maturity mu = m_s T(x) gates the admissible set.
- **The safe set stays invariant at every maturity, gate KX-L1-A13.** The certified control-barrier clamp holds the
  normalised-beta margin below the ceiling **3.5** with **0 / 150,000** adversarial violations and a minimum barrier
  value **+0.000**; the projection intercepts **3,000 / 3,000** unsafe candidate commands (peak **4.200** unclamped),
  keeping the applied command in the normalised band **1.06 to 1.25**.
- **Calibrated coverage, gate KX-L1-A14.** Post-calibration empirical coverage matches the nominal level to within
  **+/- 3 percent**; the confinement-multiplier posterior **1.007 +/- 0.030** (200 Bayesian-optimisation evaluations)
  fixes the conformal quantile.
- **The surrogate clears its bar, gate KX-L1-A11.** The physics-informed equilibrium operator reaches **0.139 percent**
  RMS flux error (a **0.32 percent** Grad-Shafranov operator residual) at **2877** times the free-boundary reference
  wall-clock, which is what makes a model-predictive nominal controller feasible at control latency.
- **The anchors are set conservatively, gate FREEZE-CONF / VV-010.** A **40,000**-sample ensemble places the frozen
  breeder gain **Q 3.076** below the ensemble mean **3.43**, with P(Q >= 3.0) = **52 percent** (breeder) and
  P(Q_E > 1) = **94 percent** (burner).
- **The capability ladder, gate KX-L1-A7 (requirement NFR-012).** The four-tier sequence 3D, shadow, twin, autonomy is
  governed by a single acceptance rule: no capability activates below its validated maturity.
- **Design point, gate BR-SX-10.** The governance law is instantiated on the Hyperion breeder: Q **3.076**, P_fus
  **85.04 MW**, I_p **9.66 MA**, triangularity **-0.30**, centrepost peak field **16.84 T**. The breeder is a fuel
  machine; Q is a scientific energy gain, not a net-electricity claim.

## The honest gate
One subsystem carries a genuine open gate the policy handles by design. The in-winding nitrogen-vacancy diamond
magnetometer that would give the magnet twin a local, single-shot quench precursor requires a neutron tolerance about
**39** times above the level demonstrated for such devices (BR-SX-14). The maturity matrix scores that subsystem
representative on model validation, so the gate holds it to advisory authority behind the already-mature fused
strain-rate-plus-magnetization precursor, which fires about 34 times earlier than terminal voltage (**0.089 s** versus
**3.02 s**) at SNR **323** with AUC **0.992** against **0.980** for the single graph-network detector (KX-L1-A12). The
law does not hide the open gate; it is the mechanism by which the open gate is safely tolerated until an irradiation
study closes it. A second, structural caveat: the law is an architecture, not a controller. The maturity-to-authority
envelope is design-specific and must be re-validated per subsystem, and closed-loop stability is provided by the clamp
beneath the gate, not by the gate itself.

## Contents of this package
```
KFE-077_README.md             this file
KFE-077_CITATION.cff          machine-readable citation
KFE-077_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-077_RELATED.md            human-readable interlink index
KFE-077_PROVENANCE.md         codes, canon anchors, firewall, v1->v2 changelog
KFE-077_REPRODUCE.md          environment + step-by-step re-run
KFE-077_DATA_DICTIONARY.md    field definitions for every data file
KFE-077_NOTICE.md             copyright + rights + no-competing-interests
KFE-077_LICENSE               Apache-2.0 (code / scripts)
KFE-077_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-077_CONTACT.md            public contact -> /contact
KFE-077_MANIFEST.txt          file list (generated)
KFE-077_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-077_public_anchors.json
data/     KFE-077_canonical_anchors.csv · KFE-077_pcmm_matrix.csv · KFE-077_authority_envelope.csv · KFE-077_membership.csv · KFE-077_gated_law.csv · KFE-077_evidence.csv · KFE-077_ladder.csv · KFE-077_gates.csv/.json
figures/  KFE-077_fig1_authority_envelope.{png,svg} · KFE-077_fig2_membership.{png,svg} · KFE-077_fig3_pcmm_matrix.{png,svg} · KFE-077_fig4_gated_law.{png,svg} · KFE-077_fig5_open_gate.{png,svg} · KFE-077_figures_index.csv
scripts/  KFE-077_make_figures.py · KFE-077_verify_canon.py · KFE-077_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-077_make_figures.py        # regenerate all three figures from data/
python3 KFE-077_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property content, and no legal
or review meta. All numerical values are frozen public-canon anchors, each carrying its serial; the serials resolve in
the Physics De-Risking Register (KFE-001). Function-first naming throughout: the governance law is demonstrated on
the breeder (Hyperion), a fuel machine with no net-electricity claim; the burner (Aegis and MetroVolt) is the power
machine, and the ensemble confidence for the burner is reported separately and held distinct from the breeder. The
verification, equilibrium, transport and formal-methods solves ran on a GPU high-performance-computing campaign; no
hardware model or vendor is named, and no compute-cost information is part of this record. Economics, siting and
service-level content are reported separately and are not part of this deposit.

Contact: **https://www.kronosfusionenergy.com/contact**
