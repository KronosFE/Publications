# Related records, KFE-093

This record establishes the human-machine layer for autonomous fusion operation: the certified control-barrier clamp that
decides, the three grounded domain copilots and the orchestrator that advise, and the hash-chained operator logbook that
records. It is organised around one demonstrated invariant: copilots advise, the certified clamp decides. Every anchor
carries a serial that resolves in the register.

## Kronos sibling publications (Dec 2026 Edition)
| KFE | Title | Product line | DOI |
|-----|-------|--------------|-----|
| KFE-001 | The Physics De-Risking Register | evidence register | 10.5281/zenodo.24546453 |
| KFE-007 | AI and Quantum Computing for Fusion: ML Surrogates, Real-Time Control | cross-cutting | 10.5281/zenodo.24546750 |
| KFE-076 | A Certified Control-Barrier Safety Filter for Fusion Control | cross-cutting | 10.5281/zenodo.24546899 |
| KFE-077 | Maturity-Gated Actuation Authority | cross-cutting | 10.5281/zenodo.24546902 |
| KFE-081 | Model-Predictive Burn Control Inside a Certified Safe Envelope | cross-cutting | 10.5281/zenodo.24546908 |
| KFE-084 | Calibrated Uncertainty, Conformal Prediction and Abstention | cross-cutting | 10.5281/zenodo.24546914 |
| KFE-085 | Runtime Assurance with Signed-Ledger Provenance for Autonomous Control | cross-cutting | 10.5281/zenodo.24546915 |
| KFE-086 | Out-of-Distribution Detection and Epistemic Gating | cross-cutting | 10.5281/zenodo.24546916 |
| KFE-088 | Safe Reinforcement Learning from Operator Feedback | cross-cutting | 10.5281/zenodo.24546920 |
| KFE-089 | Causal-Intervention Models for Regulator-Facing Plasma Control | cross-cutting | 10.5281/zenodo.24546921 |
| KFE-092 | Centrepost Prognostics and Remaining-Useful-Life Control | breeder | 10.5281/zenodo.24546927 |

(DOIs are the Dec 2026 Edition records.)

## How this record connects
- **Resolves into** KFE-001 (the de-risking register): the anchor serials cited here (KX-L1-A13, and the copilot /
  orchestrator / logbook serials SH-082, SH-083, SH-086, SH-063, SH-197/198/199) are frozen register entries.
- **Rests on** KFE-076 (certified control-barrier safety filter): the demonstrated clamp (KX-L1-A13) whose forward
  invariance the whole layer inherits. This paper builds directly on it.
- **Sits in** KFE-007 (AI and quantum-control foundation): the AI and real-time-control methodology this layer extends.
- **Is governed by** KFE-077 (maturity-gated actuation authority): the principle that binds verification credibility to
  runtime control authority, which the maturity ladder here realises.
- **Admits proposals from** KFE-081 (model-predictive burn control inside a certified safe envelope): a predictive
  controller may form the proposal that the clamp then projects; the guarantee is unchanged.
- **Inherits abstention from** KFE-084 (calibrated uncertainty, conformal prediction and abstention): the conformal
  wrapper and the principled abstention the copilots use to stay grounded.
- **Is realised beneath by** KFE-085 (runtime assurance with signed-ledger provenance): the zero-trust, hardware-failsafe
  runtime-assurance layer and the signed-ledger provenance the logbook feeds.
- **Defers off-envelope to** KFE-086 (out-of-distribution detection and epistemic gating): the out-of-distribution gate
  that hands authority back to the deterministic floor.
- **Learns within** KFE-088 (safe reinforcement learning from operator feedback): operator overrides become a gated
  training signal confined to the certified safe set.
- **Explains with** KFE-089 (causal-intervention models for regulator-facing plasma control): the do-calculus intervention
  ranking and per-decision explainability the engineering copilot uses for root-cause analysis.
- **Hands remaining-life to** KFE-092 (centrepost prognostics and remaining-useful-life control): the engineering copilot
  passes a ranked component-life estimate to the prognostics companion.

## Breeder and burner
Function-first naming throughout. The layer is demonstrated on the breeder (Hyperion): a fuel mission, with a gain Q 3.076
and fusion power P_fus 85.04 MW that are the fusion performance the control stack holds, and no net-electricity claim. The
burner (Aegis and MetroVolt) is a separate machine that carries the net-electric story. The clamp is anchored to the
breeder's normalised-beta dynamics; the interface pattern is the same for either machine.

## Code family
KODEX is published at **https://github.com/KronosFE/kronos-ml**: the control-analysis CBF-QP solver that builds the
reduced plant, synthesises the barrier and solves the quadratic program over the 100-trajectory ensemble; the
retrieval-augmented generation pipeline with a hard verification gate and a conformal abstention wrapper for the grounded
copilots; the do-calculus root-cause ranker with Shapley attribution; and the append-only hash-chain and Merkle
commitment for the tamper-evident logbook.

## Archives
- Zenodo (this record): https://doi.org/10.5281/zenodo.24546928
- Edition front door: https://www.kronosfusionenergy.com/publications
