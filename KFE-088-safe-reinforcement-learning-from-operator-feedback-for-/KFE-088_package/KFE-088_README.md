# KFE-088: Safe Reinforcement Learning from Operator Feedback for Fusion Control

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.81.
DOI **10.5281/zenodo.24546920** (supersedes 10.5281/zenodo.22645823).
Authors: P. I. Ford, G. L. Kulcinski. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
A safe-reinforcement-learning design for the Kronos controller of a compact negative-triangularity spherical-tokamak
**breeder**. Reinforcement learning improves a controller by exploring, and on a nuclear fusion plant unconstrained
exploration is precisely what must never happen. This record formalises and demonstrates a design that separates the two
questions safe learning usually conflates: **where** the policy may act is answered once, by a control-barrier-certified
safe set that no exploratory action may leave; **how** it improves inside that set is answered by learning from the
operators, imitation of a hash-chained logbook and a twin-scored override reward. The whole learned loop sits inside a
Simplex runtime-assurance architecture with an actuator-independent hardware trip beneath it, so safety is enforced
structurally, in three certified floors, and never delegated to the learner.

This is a **presentation and packaging** release of the public baseline, with minor corrections to wording and stated values. Every public number is held exactly to the
frozen v1 deposit; nothing is re-derived, and no value is changed.

## The headline anchors (public canon)
- **Exploration confined to the certified set, gate KX-L1-A13.** The safe set is C = {x : beta_N(x) <= **3.5**}, and the
  design point sits deep inside it at beta_N **1.532**. Over a **100**-step closed-loop exploration campaign the
  control-barrier-shielded policy holds the peak on the boundary (beta_N **3.500**) against **4.200** for the unshielded
  policy, with the barrier value non-negative throughout (min h **+0.000**, forward invariance) and **zero** limit
  crossings against **50**. The realised clamp actuation stays within **[1.061, 1.250]** and never reaches the available
  floor u_min **0.5**, so the certificate is not authority-limited.
- **Calibrated bound on exploration, gate KX-L1-A14.** A **200**-evaluation surrogate Bayesian-optimisation campaign
  reproduces the design-point gain (Q **3.076**, P_fus **85.04 MW**) and, through an approximate-Bayesian-computation
  calibration, returns a confinement posterior H_98 **1.007 +/- 0.030** (effective sample size **26** of **120**). The
  best-so-far gain **8.316** rests on the prior bounds and is reported as a bound-limited artefact, not a design point.
- **Formal verification and gated promotion, gate KX-L1-A6.** A formal verification-and-validation suite (method of
  manufactured solutions, grid-convergence index, Sobol global sensitivity, PCMM maturity scoring) clears **19/19** frozen
  anchors byte-for-byte within tolerance; a model is promoted to control authority only at full maturity and is rolled
  back automatically otherwise.
- **The safe-learning cluster, serials SH-052 / SH-053 / SH-054 and SH-063 / SH-050.** An active-learning experiment
  designer selects queries by expected information gain and beats random; continual learning regularises toward the last
  validated model and shows no regression; imitation pre-trains the policy from a hash-chained operator logbook, and a
  twin-scored override reward turns each operator override into a physically grounded lesson inside the safe set.
- **Defense in depth.** The control-barrier shield is one certified floor; beneath it a Simplex verified baseline reclaims
  authority near the boundary with a signed-ledger record of every takeover, and beneath both an actuator-independent
  FPGA hardware trip fires on a microsecond-deterministic path with zero learned components. A zero-trust IT/OT layering
  joined by a one-way data diode makes the learner architecturally unable to actuate outside the safe set.

## The honest gate
One honest gate remains, with two reduced-level caveats. The override reward is at present shaped from twin-synthetic
operator corrections; grounding it in the accumulating **live** operator logbook is the one confirming step. The
demonstrated beta_N dynamics are a one-dimensional, design-point-anchored surrogate: the forward-invariance certificate is
proven at that reduced level over 100 explicit-Euler steps, and its extension to the full coupled equilibrium-transport
plant is the companion reference-governor MPC and four-twin work. The closed-loop input-to-state-stability certificate is
stated as a promotion prerequisite and is to be verified at the reduced level; unlike forward invariance, it is not among
the runtime properties demonstrated here. The safety shield, and the Simplex and hardware floors beneath it, are
demonstrated or hardware-realised now, independent of all three steps.

## Contents of this package
```
KFE-088_README.md             this file
KFE-088_CITATION.cff          machine-readable citation
KFE-088_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-088_RELATED.md            human-readable interlink index
KFE-088_PROVENANCE.md         codes, canon anchor, firewall, v1->v2 changelog
KFE-088_REPRODUCE.md          environment + step-by-step re-run
KFE-088_DATA_DICTIONARY.md    field definitions for every data file
KFE-088_NOTICE.md             copyright + rights + no-competing-interests
KFE-088_LICENSE               Apache-2.0 (code / scripts)
KFE-088_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-088_CONTACT.md            public contact -> /contact
KFE-088_MANIFEST.txt          file list (generated)
KFE-088_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-088_public_anchors.json
data/     KFE-088_canonical_anchors.csv · KFE-088_trajectory.csv · KFE-088_safety.csv · KFE-088_h98.csv · KFE-088_bo.csv · KFE-088_cluster.csv · KFE-088_acceptance.csv · KFE-088_gates.csv/.json
figures/  KFE-088_fig1_trajectory.{png,svg} · KFE-088_fig2_crossings.{png,svg} · KFE-088_fig3_h98.{png,svg} · KFE-088_figures_index.csv
scripts/  KFE-088_make_figures.py · KFE-088_verify_canon.py · KFE-088_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-088_make_figures.py        # regenerate all three figures from data/
python3 KFE-088_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property content, and no legal or
review meta. All numerical values are frozen public-canon anchors, each carrying its serial; the serials resolve in the
Physics De-Risking Register (KFE-001). The safe-learning design is a cross-cutting control method, demonstrated here on
the breeder pressure limit; the breeder (Hyperion) is a fuel-mission machine with no net-electricity claim, and the burner
(Aegis and MetroVolt) is a separate machine. The breeder centrepost (16.84 T) and the burner plug coil (26.49 T) are held
distinct throughout. The training and twin rollouts ran on a GPU high-performance-computing campaign; no hardware model or
vendor is named, and no compute-cost information is part of this record. Economics, siting and service-level content are
reported separately and are not part of this deposit.

Contact: **https://www.kronosfusionenergy.com/contact**
