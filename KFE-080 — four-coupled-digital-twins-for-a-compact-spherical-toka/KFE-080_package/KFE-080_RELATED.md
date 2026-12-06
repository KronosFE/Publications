# Related records, KFE-080

This record is the **coupled digital-twin architecture** of the Kronos predictive control programme: a shadow that runs
ahead of the Hyperion breeder across four domains (MHD-stability, thermomechanics, neutronics, power-systems) while
conserving the invariants they share, carrying calibrated uncertainty, and auditing its reconciled state each tick. The
numerical core and the magnet twin are demonstrated; the remaining learned-operator twins are pre-registered along a
maturity-gated path to full-plant authority. Every anchor carries a gate serial that resolves in the register.

## Kronos sibling publications (Dec 2026 Edition)
| KFE | Title | Product line | DOI |
|-----|-------|--------------|-----|
| KFE-001 | The Physics De-Risking Register | evidence register | 10.5281/zenodo.24546453 |
| KFE-002 | Hyperion as a Strategic-Materials Platform | breeder | 10.5281/zenodo.24546741 |
| KFE-007 | AI and Quantum Computing for Fusion | cross-cutting | 10.5281/zenodo.24546750 |
| KFE-076 | A Certified Control-Barrier Safety Filter for Fusion Control | cross-cutting | 10.5281/zenodo.24546899 |
| KFE-077 | Maturity-Gated Actuation Authority | cross-cutting | 10.5281/zenodo.24546902 |
| KFE-078 | Sub-Millisecond Neural Equilibrium Reconstruction | cross-cutting | 10.5281/zenodo.24546903 |
| KFE-079 | Neural-Operator Flux Surrogates for Control-Latency Transport | cross-cutting | 10.5281/zenodo.24546906 |
| KFE-081 | Model-Predictive Burn Control Inside a Certified Safe Envelope | cross-cutting | 10.5281/zenodo.24546908 |
| KFE-084 | Calibrated Uncertainty, Conformal Prediction, and Abstention | cross-cutting | 10.5281/zenodo.24546914 |
| KFE-091 | The Plasma Diagnostic Suite and Real-Time State Estimation | cross-cutting | 10.5281/zenodo.24546926 |

(DOIs are the Dec 2026 Edition records.)

## How this record connects
- **Shadows** KFE-002 (the breeder platform): the Hyperion breeder is the machine whose four coupled domains this twin
  architecture runs ahead of.
- **Runs** KFE-078 (sub-millisecond neural equilibrium reconstruction) as the MHD twin's equilibrium operator, and
  **KFE-079** (neural-operator flux surrogates) as its transport channel: the two learned operators the controller
  linearises on the fly.
- **Is acted on by** KFE-081 (model-predictive burn control): the reference-governor model-predictive controller consumes
  the shadow's predicted, uncertainty-annotated state and the differentiable twin's Jacobian.
- **Sits above** KFE-076 (certified control-barrier safety filter) and KFE-077 (maturity-gated actuation authority): the
  last-line safety clamp and the authority policy beneath the twin, the same maturity-gated principle that caps twin
  authority here.
- **Shares its abstention discipline with** KFE-084 (calibrated uncertainty, conformal prediction and abstention): the
  out-of-distribution hand-back to a deterministic floor is that same discipline.
- **Is hardened by** KFE-091 (the plasma diagnostic suite): the graph-neural-network virtual-sensor mesh that imputes a
  lost diagnostic channel before it enters the ensemble-Kalman update.
- **Is part of** KFE-007 (AI and quantum computing for fusion): this architecture is the coupled-twin core of the broader
  Kronos AI-and-quantum control programme.
- **Resolves into** the de-risking register KFE-001: the gate serials cited here (BR-L1-A12, KFE-CF-SH-096, SH-031,
  SH-027/095, SH-026, SH-029, SH-093, SH-028, SH-030, SH-037, KX-L1-A20, KX-L1-A22, KX-L1-A15) are frozen register
  anchors.

## Breeder and burner
The machine shadowed here is the deuterium-tritium **breeder** (Hyperion). It is treated function-first as a breeder and
makes no net-electricity claim. The separate burner product's plug coil appears only in the magnet twin, named to keep
the two magnets distinct (centrepost 16.84 T, plug 26.49 T).

## Code family
KODEX is published at **https://github.com/KronosFE/kronos-ml** and re-runs each anchor alongside the standard community
codes (the five-point Delta-star operator and FreeGS/FreeGSNKE for the equilibrium; the KRONOS_TOOLKIT orchestrator for
the multi-rate co-simulation and the conservation gates; the ensemble-Kalman assimilation for the coverage experiment;
CGYRO for the gyrokinetic ground truth; OpenMC for the neutronics twin; and a DeepONet/Fourier-neural-operator build for
the learned flux and equilibrium operators).

## Archives
- Zenodo (this record): https://doi.org/10.5281/zenodo.24546907
- Edition front door: https://www.kronosfusionenergy.com/publications
