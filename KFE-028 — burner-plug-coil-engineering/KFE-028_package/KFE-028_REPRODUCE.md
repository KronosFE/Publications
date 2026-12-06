# Reproduce, KFE-028

Everything in this package regenerates from the public-safe data with no network access and no proprietary inputs. The
record reproduces its **figures**; the underlying engineering gates are re-run upstream with the named codes (see
`KFE-028_PROVENANCE.md`) and frozen here as public-canon anchors.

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
python3 KFE-028_make_figures.py
#    -> ../figures/KFE-028_fig1_structural.{png,svg}
#    -> ../figures/KFE-028_fig2_conductor_margin.{png,svg}
#    -> ../figures/KFE-028_fig3_quench_miits.{png,svg}

# 2) verify the paper holds public canon and the competing-interests line is exact
python3 KFE-028_verify_canon.py
#    -> "OK: public canon anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-028_reproduce.ipynb
```

## Expected outputs
- **Figure 1**: the Maxwell magnetic pressure at the 17 T throat (115 MPa), the 26.49 T plug (279 MPa) and a 30 T
  program point (358 MPa) against the 667 MPa structural allowable, with the reconciling three-dimensional FE peak
  (440 MPa, 0.66 utilization) marked and the Lame required wall under each field.
- **Figure 2**: the conductor-margin closure, the thin-wall screen at 0.86x, the real-CAD FE at 1.34x, and the REBCO
  strain margin 2.85-3.54x under a graded preload, against a one-times feasibility line.
- **Figure 3**: the adiabatic hot-spot (MIITs) curve crossing the 150 K material limit at Gamma 1.5e17 A^2 s m^-4, with
  the two detect-and-dump operating points (100 A/mm^2 at 4 s, 200 A/mm^2 at 1.9 s) both inside the limit.
- **Canon check**: passes; all required public values present.

## Data inputs
- `data/KFE-028_structural_loads.csv`, the magnetic pressure and Lame wall at the three fields, drives Figure 1.
- `data/KFE-028_conductor_margin.csv`, the thin-wall screen, the FE closure and the strain band, drives Figure 2.
- `data/KFE-028_quench_miits.csv`, the detect-and-dump operating points and the material limit, drives Figure 3.
- `data/KFE-028_loadlines.csv`, the plug and centrepost temperature-margin load lines.
- `data/KFE-028_gates.csv`/`.json`, the public qualification gate roster (verdict and domain per gate).
- `data/KFE-028_canonical_anchors.csv`, `inputs/KFE-028_public_anchors.json`, the frozen anchors.

File integrity is checked against `KFE-028_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-028_CHECKSUMS.sha256
```
