# Reproduce, KFE-008

Everything in this package regenerates from the public-safe data with no network access and no proprietary
inputs. The record reproduces its **figures** and the **flywheel closed-form result**; the underlying physics
gates are re-run upstream with the named codes (see `KFE-008_PROVENANCE.md`) and frozen here as public-canon
anchors.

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

# 1) regenerate both figures from data/
python3 KFE-008_make_figures.py
#    -> ../figures/KFE-008_fig1_breeding_ladder.{png,svg}
#    -> ../figures/KFE-008_fig2_fleet_ratio.{png,svg}

# 2) verify the paper holds public canon and the competing-interests line is exact
python3 KFE-008_verify_canon.py
#    -> "OK: public canon anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end (also inspects the flywheel curve)
jupyter nbconvert --to notebook --execute KFE-008_reproduce.ipynb
```

## The flywheel, by hand
The helium-3 release is a closed-form consequence of a measured half-life, reproducible with a calculator:
```
lambda = ln(2) / 12.32 yr = 0.0563 / yr
tau    = 1 / lambda       = 17.8 yr
He-3 release rate / surplus = 1 - exp(-t / tau)
  -> half the surplus at t = 12.32 yr; 63% at t = tau = 17.8 yr
Fleet ratio = (burner He-3 demand 170.2 kg/fpy) / (per-breeder surplus)
  -> 192 / 105 / 45 breeders per burner at net TBR 1.186 / 1.34 / 1.80 (about 85 at the 1.42 ceiling)
```

## Expected outputs
- **Figure 2 (fig1)**: the breeding ladder, net TBR rising from 0.742 (as-drawn) to 1.42 (advanced blanket),
  crossing the self-sufficiency line at 1.05.
- **Figure 4 (fig2)**: breeders per burner, 192 / 105 / about 85 / 45, all far above one.
- **Canon check**: passes; all required public values present, no forbidden internal value.

## Data inputs
- `data/KFE-008_breeding_ladder.csv`, drives Figure 2 (fig1).
- `data/KFE-008_fleet_ratio.csv`, drives Figure 4 (fig2).
- `data/KFE-008_flywheel.csv`, the surplus-law points that feed the flywheel.
- `data/KFE-008_gates.csv`/`.json`, the nine-gate public platform roster (verdict and domain per gate).
- `data/KFE-008_canonical_anchors.csv`, `inputs/KFE-008_public_anchors.json`, the frozen anchors.

File integrity is checked against `KFE-008_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-008_CHECKSUMS.sha256
```
