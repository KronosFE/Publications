# Related records, KFE-061

This record is the plug microstability gate of the Kronos D–³He tandem-mirror burner. It maps the drift-cyclotron
loss-cone (DCLC) stabilization boundary over the warm-ion fill fraction and the plug-edge gradient scale, places the
design fill on that boundary (the knee at L_n/ρ_i 25.3), quantifies the residual anisotropy-driven Alfven-ion-cyclotron
(AIC) branch that a warm fill leaves untouched, and identifies the energetic kinetic stabilizer that removes it. Every
anchor carries a gate serial that resolves in the register.

## Kronos sibling publications (Dec 2026 Edition)
| KFE | Title | Product line | DOI |
|-----|-------|--------------|-----|
| KFE-001 | The Physics De-Risking Register | evidence register | 10.5281/zenodo.24546453 |
| KFE-003 | The Aegis Forward-Base Burner: Q_E Closure, Plug Requirement, and Mirror Confinement | burner | 10.5281/zenodo.24546742 |
| KFE-059 | Tandem-Mirror Design-Space Mapping for a D–³He Burner | burner | 10.5281/zenodo.24546870 |
| KFE-028 | Engineering the 26.49 T Plug Coil of a D–³He Tandem-Mirror Burner | burner | 10.5281/zenodo.24546820 |
| KFE-064 | Sloshing-Ion Ambipolar-Potential Formation in a D–³He Tandem-Mirror Burner | burner | 10.5281/zenodo.24546875 |
| KFE-067 | Tandem-Mirror End-Cell and Plug Alternatives for a D–³He Burner | burner | 10.5281/zenodo.24546881 |
| KFE-083 | A Real-Time Control Suite for a D–³He Tandem-Mirror Burner | burner | 10.5281/zenodo.24546911 |
| KFE-104 | Verification-First Fusion Modeling | cross-cutting | 10.5281/zenodo.24546948 |

(DOIs are the Dec 2026 Edition records.)

## How this record connects
- **Bounds the plug of** KFE-003 (the Aegis forward-base burner): the plug that raises the confining ambipolar
  potential must be DCLC-stable, and this record measures how close it sits to that boundary.
- **Is the plug microstability slice of** KFE-059 (the tandem-mirror design-space map): the DCLC warm-fill requirement
  and the residual AIC branch that the design-space map carries as caveats (BU-L2-A5 / BU-L2-A7) are mapped in full
  here.
- **Sits behind the magnet of** KFE-028 (the 26.49 T plug-coil engineering study): the high-field plug coil produces
  the 17 T midplane field of the loss-cone geometry treated here.
- **Enters the potential of** KFE-064 (sloshing-ion ambipolar-potential formation): the loss-cone distribution whose
  free energy drives DCLC is the same distribution that builds the ambipolar potential, formed self-consistently there.
- **Draws its AIC actuator from** KFE-067 (tandem-mirror end-cell and plug alternatives): the energetic-stabilizer
  end-cell that removes the AIC residual is the kinetic-stabilizer concept developed there.
- **Supplies the boundary for** KFE-083 (the real-time control suite): the DCLC/AIC microstability controller holds the
  operating point inside the boundary mapped here; its acceptance test is exactly that.
- **Deposits its provenance with** KFE-104 (verification-first fusion modeling): the byte-for-byte computational
  provenance of the gate is cataloged there.
- **Resolves into** the de-risking register KFE-001: the gate serials cited here (BU-L2-A5, BU-L2-A7, AG-CX-03,
  AG-CX-07, BU-L2-A8, BU-L1-A1) are frozen register anchors.

## Breeder and burner
Function-first naming throughout. The burner (Aegis and MetroVolt) is the power machine; the two burner housings share
one physics and diverge only at balance of plant, Aegis the fixed forward-base unit and MetroVolt the data-centre unit.
The breeder (Hyperion) is a separate machine with a fuel mission and makes no net-electricity claim. The de-risking
programme covers the whole line, the breeder and both burners; this paper is the burner plug-microstability slice, and
its result is independent of the burner neutron-source performance (neutron fraction 5.44%).

## Code family
KODEX is published at **https://github.com/KronosFE/kronos-ml** and re-runs each anchor alongside the standard community
codes (a grid-based kinetic dispersion solver of the LEOPARD class for the γ = 0 boundary; the electromagnetic
particle-in-cell codes WarpX and Smilei for the first-principles cross-check of the DCLC and AIC branches and the
energetic-stabilizer sweep).

## Archives
- Zenodo (this record): https://doi.org/10.5281/zenodo.24546872
- Edition front door: https://www.kronosfusionenergy.com/publications
