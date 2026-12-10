# Related records, KFE-049

This record is the physical-sputtering source term for the breeder's plasma-facing surfaces. It states the governing
binary-collision transport, the analytic sputtering-yield and threshold laws it reduces to, and the net-erosion
surface balance including the preferential-sputtering altered-layer steady state as explicit equations; computes a
36-case RustBCA yield map on a tungsten first wall and on the candidate low-activation divertor alloy; validates it
against both the accepted tungsten literature and its own analytic threshold; and converts the yields into a recession
budget closed through the sheath. The detached, cold-target operating point that holds sputtering below threshold is
set by the divertor-exhaust concept down-select; the divertor-alloy composition whose preferential sputtering is
resolved here comes from the low-activation refractory-alloy study; and the erosion source term feeds the first-wall
and plasma-facing-component lifetime assessment. Every anchor carries a gate serial that resolves in the register.

## Kronos sibling publications (Dec 2026 Edition, built records)
| KFE | Title | Product line | DOI |
|-----|-------|--------------|-----|
| KFE-001 | The Physics De-Risking Register | evidence register | 10.5281/zenodo.24546453 |
| KFE-002 | Hyperion as a Strategic-Materials Platform | breeder | 10.5281/zenodo.24546741 |
| KFE-037 | First-Wall and Plasma-Facing-Component Lifetime | breeder | 10.5281/zenodo.24546840 |
| KFE-045 | A Divertor-Exhaust Concept Down-Select | breeder | 10.5281/zenodo.24546854 |
| KFE-047 | Real-Time Detachment Control for a Super-X Divertor | breeder | 10.5281/zenodo.24546856 |
| KFE-053 | First-Principles Low-Activation Refractory Alloys | breeder | 10.5281/zenodo.24546862 |

(DOIs are the Dec 2026 Edition records.)

## How this record connects
- **Operates at the boundary set by** KFE-045 (the divertor-exhaust concept down-select): the detached, cold-target
  operation (target electron temperature of a few eV) that keeps the hydrogenic impact energies below the tungsten
  sputtering threshold is the design choice that makes erosion a slow, management-level process rather than a hard
  component-lifetime limit.
- **Resolves the preferential sputtering of** KFE-053 (first-principles low-activation refractory alloys): the
  divertor alloy Ta32Re26W18Ti14V10 engineered for near-neutral activation there is the multicomponent target whose
  light-element-carried, self-limiting erosion is quantified here.
- **Feeds** KFE-037 (first-wall and plasma-facing-component lifetime): physical sputtering is one of the four
  wall-lifetime channels alongside displacement damage, gas-driven swelling and fatigue; the source term here shows it
  is sub-monolayer per pulse at the design point, so it is not the binding wall-lifetime channel.
- **Is extended by** KFE-047 (real-time detachment control) and the real-time erosion/redeposition tracker (feature
  KFE-CF-BR-033): the strike-point-sweeping and detachment-control strategy keeps the target energy and flux in the
  low-yield regime, and the tracker reproduces this RustBCA case set as its ranking check before extending it to the
  swept, time-dependent surface map used in operation.
- **Resolves into** the de-risking register KFE-001: the gate serials cited here (BR-L1-A12, BR-L2-A27) are frozen
  register anchors, and the yield matrix (BR-L2-A27) is stamped independently re-tested and reproduced.
- **Underpins** KFE-002 (the breeder platform): whether Hyperion's plasma-facing surfaces survive their erosion
  environment is a load-bearing question for the machine, and this record answers its first, source-term half.

## Breeder, not burner
The plasma-facing surfaces treated here belong to the deuterium-tritium breeder (Hyperion). Its mission is tritium,
helium-3 and 14 MeV neutrons, never net electricity; surface lifetime is a materials-and-heat-handling problem, not a
net-power claim. The D-3He tandem-mirror burner is a distinct machine in a distinct fuel cycle, named by function
throughout and kept separate.

## Code family
KODEX is published at **https://github.com/KronosFE/kronos-ml** and re-runs each anchor alongside the standard
community codes (RustBCA for the binary-collision sputter-yield matrix; the Bohdansky-Yamamura and Sigmund analytic
threshold and angular laws as the parameter-free verification arbiter; and a reduced-order erosion-budget and
sheath-closure post-processor).

## Archives
- Zenodo (this record): https://doi.org/10.5281/zenodo.24546858
- Harvard Dataverse mirror: https://doi.org/10.7910/DVN/QCVFEQ
- Edition front door: https://www.kronosfusionenergy.com/publications
