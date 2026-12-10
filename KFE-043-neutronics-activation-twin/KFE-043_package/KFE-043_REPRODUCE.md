# Reproduce, KFE-043

Everything in this package regenerates from the public-safe data with no network access and no proprietary inputs.
The record reproduces its **figures**; the underlying physics gates are re-run upstream with the named codes (see
`KFE-043_PROVENANCE.md`) and frozen here as public-canon anchors.

## Environment
- **OS:** any (macOS / Linux / Windows)
- **Python:** 3.9 or newer
- **Dependencies:** `matplotlib` (for the figures). The CSV/JSON data read with the standard library.
  Optional: `jupyter` to run the notebook.

```bash
python3 -m pip install matplotlib        # only dependency
```

## Steps
```bash
cd scripts

# 1) regenerate all three figures from data/
python3 KFE-043_make_figures.py
#    -> ../figures/KFE-043_fig1_r2s_workflow.{png,svg}
#    -> ../figures/KFE-043_fig2_decay_heat.{png,svg}
#    -> ../figures/KFE-043_fig3_wdr.{png,svg}

# 2) verify the paper holds public canon and the competing-interests line is exact
python3 KFE-043_verify_canon.py
#    -> "OK: public canon anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-043_reproduce.ipynb
```

## Expected outputs
- **Figure 1** (`fig1_r2s_workflow`): a schematic of the rigorous-two-step pipeline, step-one CAD-to-OpenMC transport
  to a group flux, ALARA activation to a per-zone, per-cooling-time inventory, a decay-photon source, and the
  step-two photon transport to a shutdown-dose field, with the inventory also feeding the decay-heat and waste-class
  outputs and the live surrogate gated to within 5% of reference.
- **Figure 2** (`fig2_decay_heat`): post-shutdown decay heat of the first wall and breeder zone versus cooling time on
  a logarithmic axis, the first wall falling from 56.0 W/kg at shutdown to 1.22 at one year and 2.4e-8 at one hundred
  years, the breeder zone from 29.2 to 0.20 to 2.1e-4.
- **Figure 3** (`fig3_wdr`): the 10 CFR 61.55 Class-C waste-disposal-rating index for the first wall (1.5e-5) and the
  breeder zone (2.6e-3) against the Class-C boundary at index 1, both two to three orders of magnitude inside the
  boundary.
- **Canon check**: passes; all required public values present.

## Data inputs
- `data/KFE-043_activation.csv`, the specific activity, decay heat and Class-C index per zone and cooling time, drives
  Figure 2.
- `data/KFE-043_wdr.csv`, the Class-C waste-disposal-rating index by zone against the boundary, drives Figure 3.
- `data/KFE-043_transport_chain.csv`, the verification-solid tallies and the full-model transport balance.
- `data/KFE-043_flux_zones.csv`, the tallied first-wall and breeder-zone flux and the fast-flux fraction.
- `data/KFE-043_nuclides.csv`, the dominant-contributor nuclide sequence and half-lives.
- `data/KFE-043_gates.csv`/`.json`, the public neutronics-and-activation gate roster (verdict and domain per gate).
- `data/KFE-043_canonical_anchors.csv`, `inputs/KFE-043_public_anchors.json`, the frozen anchors.

File integrity is checked against `KFE-043_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-043_CHECKSUMS.sha256
```
