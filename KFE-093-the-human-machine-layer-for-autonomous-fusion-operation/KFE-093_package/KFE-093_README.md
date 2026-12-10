# KFE-093: The Human-Machine Layer for Autonomous Fusion Operation

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.86.
DOI **10.5281/zenodo.24546928** (supersedes 10.5281/zenodo.22645909).
Author: P. I. Ford. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
The **operator interface** for an autonomous fusion plant: the surface through which a human supervises the Kronos plant
in natural language, the domain assistants (copilots) that turn that supervision into grounded engineering action, the
logbook that records it, and, beneath all of it, a certified safety clamp that no assistant can override. The record is
organised around one demonstrated invariant: **copilots advise, a certified clamp decides.**

This is a **presentation and packaging** release of the public baseline, with minor corrections to wording and stated values. Every public number is held exactly to the
frozen v1 deposit; nothing is re-derived, and no value is changed.

## The headline anchors (public canon)
- **The demonstrated clamp, gate KX-L1-A13.** A control-barrier-function quadratic program on the normalised beta renders
  the beta_N <= **3.5** safe set forward-invariant. On a **100**-trajectory Monte-Carlo test a greedy controller violates
  the bound on **50** of **100** trajectories and peaks at beta_N **4.200**, whereas the CBF-clamped loop violates on **0**
  of **100**, peaks at exactly the bound **3.500**, holds a minimum barrier value **+0.000** (forward invariance held), and
  keeps its control multiplier in **[1.061, 1.250]** without reaching the authority floor **u = 0.5**.
- **The no-bypass theorem.** Because every applied command is the CBF projection of the proposal, the reachable set of the
  closed loop is contained in the certified safe set for **any** advisory policy, including an adversarial one. This is the
  guarantee every copilot inherits: the consequence of any copilot proposal, correct or not, grounded or hallucinated, is
  bounded by a barrier that has been demonstrated.
- **The headroom defended.** Design point beta_N **1.532**, clamp bound **3.5**, ideal no-wall limit **4.2**,
  resistive-wall-mode limit **5.5**. The clamp holds the plant inside the certified band.
- **The layer above the clamp.** Three grounded, cited domain copilots (plasma SH-082, engineering SH-083, operations
  SH-197/198/199), a cross-copilot orchestrator (SH-086), and a hash-chained digital operator logbook (SH-063), each with
  a governing formulation (retrieval-grounded generation with conformal abstention, do-calculus root-cause ranking, and
  tamper-evident provenance) and an explicit pre-registered acceptance test.

The design point is the frozen Hyperion breeder operating point (Q **3.076**, P_fus **85.04 MW**, I_p **9.66 MA**,
triangularity **-0.30**, elongation **2.0**, major radius **1.20 m**, aspect ratio **2.5**).

## The honest gate
One assumption bounds the claims. The clamp is the single **demonstrated** component (0 of 100 violations,
h_min +0.000, bounded control effort), and the no-bypass property follows from it by theorem. The copilots'
scripted-scenario task-success and cross-copilot handoff metrics (SH-082/083/086) are **specified** acceptance tests whose
measured results are still being logged, so admitting a copilot to operational use is gated behind those measurements and
the maturity ladder. The clamp certificate is further stated at the fidelity of a design-point-anchored normalised-beta
surrogate; the confirming step to full-plant authority is a hardware-in-the-loop bench. None of this bears on the
demonstrated clamp or the no-bypass theorem.

## Contents of this package
```
KFE-093_README.md             this file
KFE-093_CITATION.cff          machine-readable citation
KFE-093_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-093_RELATED.md            human-readable interlink index
KFE-093_PROVENANCE.md         codes, canon anchor, firewall, v1->v2 changelog
KFE-093_REPRODUCE.md          environment + step-by-step re-run
KFE-093_DATA_DICTIONARY.md    field definitions for every data file
KFE-093_NOTICE.md             copyright + rights + no-competing-interests
KFE-093_LICENSE               Apache-2.0 (code / scripts)
KFE-093_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-093_CONTACT.md            public contact -> /contact
KFE-093_MANIFEST.txt          file list (generated)
KFE-093_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-093_public_anchors.json
data/     KFE-093_canonical_anchors.csv · KFE-093_clamp.csv · KFE-093_ladder.csv · KFE-093_cbfqp.csv · KFE-093_copilots.csv · KFE-093_modes.csv · KFE-093_gates.csv/.json
figures/  KFE-093_fig1_clamp.{png,svg} · KFE-093_fig2_ladder.{png,svg} · KFE-093_fig3_cbfqp.{png,svg} · KFE-093_figures_index.csv
scripts/  KFE-093_make_figures.py · KFE-093_verify_canon.py · KFE-093_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-093_make_figures.py        # regenerate all three figures from data/
python3 KFE-093_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property content, and no legal or
review meta. All numerical values are frozen public-canon anchors, each carrying its serial; the serials resolve in the
Physics De-Risking Register (KFE-001). The layer is demonstrated on the breeder (Hyperion), a machine with a fuel mission
and no net-electricity claim; the burner (Aegis and MetroVolt) is a separate machine. The clamp demonstration and the
copilot training ran on a GPU high-performance-computing campaign; the fast protective loop and the orchestrator run on the
in-house digital-twin node. No hardware model or vendor is named, and no compute-cost information is part of this record.
Economics, siting and service-level content are reported separately and are not part of this deposit.

Contact: **https://www.kronosfusionenergy.com/contact**
