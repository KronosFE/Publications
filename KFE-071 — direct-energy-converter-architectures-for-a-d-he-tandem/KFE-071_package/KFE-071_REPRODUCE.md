# Reproduce, KFE-071

Everything in this package regenerates from the public-safe data with no network access and no proprietary inputs. The
record reproduces its **figures**; the underlying physics anchors are re-run upstream with the named codes (see
`KFE-071_PROVENANCE.md`) and frozen here as public-canon anchors.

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

# 1) regenerate all four figures from data/
python3 KFE-071_make_figures.py
#    -> ../figures/KFE-071_fig1_spectrum.{png,svg}
#    -> ../figures/KFE-071_fig2_electrostatic.{png,svg}
#    -> ../figures/KFE-071_fig3_twdec.{png,svg}
#    -> ../figures/KFE-071_fig4_powerbalance.{png,svg}

# 2) verify the paper holds public canon and the competing-interests line is exact
python3 KFE-071_verify_canon.py
#    -> "OK: public canon anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-071_reproduce.ipynb
```

## Expected outputs
- **Figure 1**: the common end-loss spectrum, a flux-weighted Maxwellian over the 248.7 keV barrier with mean 428.5 keV,
  1st/99th percentiles 262/845 keV and a raw fractional spread of about 0.30.
- **Figure 2**: the periodic electrostatic collector, module efficiency rising with stage count under energy-optimal
  spacing to clear 0.70 at three stages (0.727) and reach 0.834 at six, against uniform-voltage spacing which needs
  about thirteen, both bounded by the grid-transparency ceiling 0.93.
- **Figure 3**: the traveling-wave DEC, extraction efficiency falling as a Gaussian in the beam spread from 0.80 on
  resonance to 0.57 at the raw 0.30 spread, below the electrostatic baseline 0.70.
- **Figure 4**: the burner DEC power balance, 1903.8 MWe DEC-direct plus 1618.2 MWe thermal for a gross 3522.0 MWe
  against a recirculating 2672.0 MWe, a net 850 MWe and Q_E 1.318.
- **Canon check**: passes; all required public values present.

## A one-line reproduction of a central claim
The traveling-wave converter is matched to one phase velocity, so its extraction efficiency is Gaussian in the beam
spread and a broad exhaust falls out of acceptance; and no electrostatic collector can exceed its own grid transparency:
```python
import math
eta_max, sigma_acc = 0.80, 0.18
eta_tw = lambda s: eta_max * math.exp(-s*s / (8*sigma_acc*sigma_acc))
assert round(eta_tw(0.00), 2) == 0.80     # on-resonance extraction efficiency
assert round(eta_tw(0.30), 2) == 0.57     # at the raw 0.30 burner spread, below the 0.70 baseline
eta_grid = 0.93                            # net grid transparency
assert 0.727 <= eta_grid and 0.834 <= eta_grid   # the grid transparency is a hard ceiling
assert round(3522.0 / 2672.0, 3) == 1.318  # the frozen engineering gain Q_E
assert round(3522.0 - 2672.0) == 850       # net MWe
```

## Data inputs
- `data/KFE-071_spectrum.csv`, the common end-loss spectrum (flux-weighted Maxwellian), drives Figure 1.
- `data/KFE-071_electrostatic.csv`, the electrostatic efficiency versus stage count (optimal and uniform), drives
  Figure 2.
- `data/KFE-071_twdec.csv`, the traveling-wave acceptance law (efficiency versus spread), drives Figure 3.
- `data/KFE-071_powerbalance.csv`, the burner DEC power-balance decomposition, drives Figure 4.
- `data/KFE-071_architectures.csv`, the architecture down-select table.
- `data/KFE-071_gates.csv`/`.json`, the public DEC anchor roster (verdict and domain per anchor).
- `data/KFE-071_canonical_anchors.csv`, `inputs/KFE-071_public_anchors.json`, the frozen anchors.

File integrity is checked against `KFE-071_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-071_CHECKSUMS.sha256
```
