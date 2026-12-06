# Related records, KFE-083

This record is the **control suite** for the Kronos D-3He tandem-mirror burner: sixteen closed-loop controllers, each a
receding-horizon model-predictive controller confined to a forward-invariant safe set by a control-barrier projection,
each setpoint bound to a reproduced De-Risking Register anchor. It gathers the burner's plug, converter and
load-following physics into one closed-loop operating basis and wraps it in the Kronos autonomous-control stack. Every
anchor carries a gate serial that resolves in the register.

## Kronos sibling publications (Dec 2026 Edition)
| KFE | Title | Product line | DOI |
|-----|-------|--------------|-----|
| KFE-001 | The Physics De-Risking Register | evidence register | 10.5281/zenodo.24546453 |
| KFE-002 | Hyperion as a Strategic-Materials Platform | breeder | 10.5281/zenodo.24546741 |
| KFE-007 | AI and Quantum Computing for Fusion | cross-cutting | 10.5281/zenodo.24546750 |
| KFE-060 | RF Alpha-Channeling in a D-3He Tandem-Mirror Burner | burner | 10.5281/zenodo.24546871 |
| KFE-061 | Velocity-Space Microstability at the DCLC Knee | burner | 10.5281/zenodo.24546872 |
| KFE-064 | Sloshing-Ion Ambipolar-Potential Formation in a D-3He Tandem-Mirror Burner | burner | 10.5281/zenodo.24546875 |
| KFE-068 | Recirculation-Resolved Q_E Closure in a D-3He Tandem-Mirror Burner | burner | 10.5281/zenodo.24546884 |
| KFE-070 | Direct-Energy-Converter Collector Physics in a D-3He Tandem-Mirror Burner | burner | 10.5281/zenodo.24546886 |
| KFE-074 | The Direct-Energy-Converter-to-Load Interface (MetroVolt HVDC-native) | burner | 10.5281/zenodo.24546894 |
| KFE-076 | A Certified Control-Barrier Safety Filter for Fusion Control | cross-cutting | 10.5281/zenodo.24546899 |
| KFE-077 | Maturity-Gated Actuation Authority | cross-cutting | 10.5281/zenodo.24546902 |
| KFE-078 | Sub-Millisecond Neural Equilibrium Reconstruction Robust to Sensor Dropout | cross-cutting | 10.5281/zenodo.24546903 |
| KFE-080 | Four Coupled Digital Twins for a Compact Spherical-Tokamak Breeder | cross-cutting | 10.5281/zenodo.24546907 |
| KFE-081 | Model-Predictive Burn Control Inside a Certified Safe Envelope | cross-cutting | 10.5281/zenodo.24546908 |
| KFE-084 | Calibrated Uncertainty, Conformal Prediction, and Abstention for Safety-Critical Fusion Control | cross-cutting | 10.5281/zenodo.24546914 |
| KFE-086 | Out-of-Distribution Detection and Epistemic Gating for Autonomous Fusion Control | cross-cutting | 10.5281/zenodo.24546916 |

(DOIs are the Dec 2026 Edition records.)

## How this record connects
- **Is the control statement of** KFE-068 (recirculation-resolved Q_E closure): the DEC-dispatch sensitivity this suite
  regulates to, Q_E = 1.318 at the 0.70 design-basis eta_DEC (0.49 floor), is the operating-point statement of that closure.
- **Regulates the plug physics of** KFE-061 (DCLC loss-cone microstability), KFE-064 (sloshing-ion ambipolar potential)
  and KFE-060 (RF alpha-channeling): the warm-fill window, the plug-barrier shaping, and the up-to-195 MW
  alpha-channeling recovery are the reproduced anchors the plug controllers hold.
- **Dispatches the converter of** KFE-070 (direct-energy-converter collector physics) and **feeds** KFE-074 (the
  MetroVolt HVDC-native load interface): the collector-grading and end-loss-recovery controllers and the
  millisecond-class load-following are the burner's distinctive grid asset.
- **Is built in the safe-set and authority machinery of** KFE-076 (certified control-barrier safety filter) and KFE-077
  (maturity-gated actuation authority): every command is projected onto the forward-invariant safe set, and authority is
  earned by verification maturity.
- **Rolls forward the twin of** KFE-080 (four coupled digital twins) and **shares its predictive-control form with**
  KFE-081 (model-predictive burn control): the reduced twin the suite linearises is the coupled-twin architecture, and
  the receding-horizon MPC form is shared.
- **Applies the state-estimation and abstention discipline of** KFE-078 (sub-millisecond neural equilibrium
  reconstruction), KFE-084 (calibrated uncertainty, conformal prediction and abstention) and KFE-086 (out-of-distribution
  detection and epistemic gating): the graph-neural-network virtual-sensor mesh and the conformal and out-of-distribution
  guards that hand authority back to a deterministic floor.
- **Is part of** KFE-007 (AI and quantum computing for fusion): this suite is the burner control channel of the broader
  Kronos AI-and-quantum control programme.
- **Resolves into** the de-risking register KFE-001: the gate serials cited here (BU-L1-A10, BU-L2-A5, BU-L2-A7,
  AG-CX-07, BU-L2-A8, BU-L2-A6, SC-BU-1, SC-BU-2, MV-L1-A1, MV-L1-A2, KX-L1-A5-BU) are frozen register anchors.
- **Serves** KFE-002 (the Hyperion breeder platform): the breeder is the sibling product line; this record is the
  burner's control basis, named by function.

## Breeder and burner
The machine controlled here is the D-3He **burner** (Aegis / MetroVolt), a low-neutron tandem mirror whose charged-particle
end-loss is recovered directly to electricity. It is treated function-first as a burner; its electric gain Q_E = 1.318 is
the frozen recirculation-resolved operating point of the direct converter, not a grid-scale net-power claim. The sibling
deuterium-tritium machine, the Hyperion breeder, is a strategic-materials platform and makes no net-electricity claim.

## Code family
KODEX is published at **https://github.com/KronosFE/kronos-ml** and re-runs each anchor alongside the standard community
codes (WarpX for the DCLC/AIC particle-in-cell microstability; a reduced Fokker-Planck plus ICRF model in the GENRAY and
CQL3D lineage for the alpha-channeling balance; the Kronos tandem-mirror power-balance and direct-converter modules for
the dispatch and load-following; and the KRONOS-CTRL stack, a receding-horizon model-predictive controller with a
control-barrier projection, a neural-Lyapunov stability certificate, a graph-neural-network virtual-sensor mesh and
conformal abstention).

## Archives
- Zenodo (this record): https://doi.org/10.5281/zenodo.24546911
- Edition front door: https://www.kronosfusionenergy.com/publications
