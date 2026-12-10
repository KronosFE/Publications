# Reproduce, KFE-037

Everything in this package regenerates from the public-safe data with no network access and no proprietary inputs. The
record reproduces its **figures**; the underlying damage gates are re-run upstream with the named codes (see
`KFE-037_PROVENANCE.md`) and frozen here as public-canon anchors.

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
python3 KFE-037_make_figures.py
#    -> ../figures/KFE-037_fig1_dpa.{png,svg}
#    -> ../figures/KFE-037_fig2_hedpa.{png,svg}
#    -> ../figures/KFE-037_fig3_ranking.{png,svg}

# 2) verify the paper holds public canon and the competing-interests line is exact
python3 KFE-037_verify_canon.py
#    -> "OK: public canon anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-037_reproduce.ipynb
```

## Expected outputs
- **Figure 1**: the first-wall displacement-damage accumulation; the structural rate of 9.78 dpa/fpy behind 3 mm of
  tungsten armor reaches the replacement-class band of 20 to 30 dpa at about two full-power-years, while the bare-wall
  18.85 dpa/fpy is the reduced-order upper bound.
- **Figure 2**: the helium-to-displacement ratio by neutron spectrum on a log axis; the 14 MeV fusion first-wall
  spectrum gives about 12 appm/dpa, roughly 40 times the fast-fission value and two orders of magnitude above a thermal
  spectrum.
- **Figure 3**: the fraction of the design service life consumed by each of the four damage channels; displacement
  embrittlement reaches the admissible limit and binds, while helium swelling, armor erosion and tritium permeation are
  far short of their limits over the same interval.
- **Canon check**: passes; all required public values present.

## Data inputs
- `data/KFE-037_dpa.csv`, the bare-wall and structural displacement-damage accumulation versus full-power-years, drives
  Figure 1.
- `data/KFE-037_hedpa.csv`, the helium-to-displacement ratio by neutron spectrum, drives Figure 2.
- `data/KFE-037_channels.csv`, the four damage channels with the fraction of the admissible limit each reaches, drives
  Figure 3.
- `data/KFE-037_gates.csv`/`.json`, the public first-wall-lifetime gate roster (verdict and domain per gate).
- `data/KFE-037_canonical_anchors.csv`, `inputs/KFE-037_public_anchors.json`, the frozen anchors.

File integrity is checked against `KFE-037_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-037_CHECKSUMS.sha256
```
