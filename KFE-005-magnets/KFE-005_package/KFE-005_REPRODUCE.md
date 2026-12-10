# Reproduce, KFE-005

Everything in this package regenerates from the public-safe data with no network access and no proprietary
inputs. The record reproduces its **figures**; the underlying physics gates are re-run upstream with the
named codes (see `KFE-005_PROVENANCE.md`) and frozen as public-canon anchors.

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

# 1) regenerate the four figures from data/
python3 KFE-005_make_figures.py
#    -> ../figures/KFE-005_fig1_field_envelope.{png,svg}
#    -> ../figures/KFE-005_fig2_pmag_reinforcement.{png,svg}
#    -> ../figures/KFE-005_fig3_strain_envelope.{png,svg}
#    -> ../figures/KFE-005_fig4_loadline.{png,svg}

# 2) verify the paper holds public canon and carries no forbidden value
python3 KFE-005_verify_canon.py
#    -> "OK: public canon anchors present; no forbidden value; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-005_reproduce.ipynb
```

## Expected outputs
- **Figure 1** (field envelope): the breeder centrepost (16.84 T), burner plug (26.49 T) and a 35 T
  conductor capability point, all far below the REBCO upper critical field of more than 100 T, with the
  SPARC TFMC (20.1 T), GdBCO no-insulation user magnet (26.4 T) and NHMFL (45.5 T) demonstrations marked.
- **Figure 2** (magnetic pressure and reinforcement): the quadratic p_mag = B^2/2mu0 curve with the three
  plug anchors 115, 279 and 358 MPa at 17, 26.49 and 30 T, under the 667 MPa allowable; reinforcement 0.16,
  0.48 and 0.71 m.
- **Figure 3** (strain-first envelope): peak hoop strain 0.595 % without pre-load and 0.283 % with the graded
  pre-load at 26.49 T, a 52.4 % cut, under the 0.40 % irreversible limit. The field-swept envelope between
  fields follows the stated p_mag proportional to B^2 scaling anchored to the frozen 26.49 T points.
- **Figure 4** (load line): the centrepost at load fraction 0.27 and margin 49.5 K; the plug at 0.43 and 37.1 K.
- **Canon check**: passes; all required public values present, no forbidden internal value.

## Data inputs
- `data/KFE-005_field_envelope.csv`, drives Figure 1.
- `data/KFE-005_pmag_reinforcement.csv`, drives Figure 2.
- `data/KFE-005_strain_envelope.csv`, drives Figure 3 (frozen anchors + the B^2 model).
- `data/KFE-005_loadline.csv`, drives Figure 4.
- `data/KFE-005_canonical_anchors.csv`, `inputs/KFE-005_public_anchors.json`, the frozen anchors.

File integrity is checked against `KFE-005_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-005_CHECKSUMS.sha256
```
