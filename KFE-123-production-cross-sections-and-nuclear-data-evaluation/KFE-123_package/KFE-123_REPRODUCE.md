# Reproduce, KFE-123

Everything in this package regenerates from the public-safe data with no network access and no proprietary inputs. The record
reproduces its **figures** from the ENDF/B-VIII.0 data in `data/`. The data themselves can be rebuilt from the official
ENDF/B-VIII.0 files with the two ENDF scripts (step 4); those files are not redistributed here and are downloaded from the NNDC.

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
python3 KFE-123_make_figures.py
#    -> ../figures/KFE-123_fig1_n2n.{png,svg}
#    -> ../figures/KFE-123_fig2_np.{png,svg}
#    -> ../figures/KFE-123_fig3_sigma14.{png,svg}

# 2) verify the paper holds the public canon + evaluated-library anchors and the competing-interests line is exact
python3 KFE-123_verify_canon.py
#    -> "OK: public canon, evaluated-library names and cross-section anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-123_reproduce.ipynb

# 4) (optional) rebuild the ENDF/B-VIII.0 data from the official evaluated files
#    download ENDF-B-VIII.0_neutrons.zip from https://www.nndc.bnl.gov/endf-b8.0/ and unzip it
python3 KFE-123_endf_build.py /path/to/folder_with_n-endf_files /tmp/kfe123_out
#    -> endf_b8_kfe123.json and curve_*.csv; the 14.1 MeV values and the Mo-100 and Zn-67 curves
#       match data/KFE-123_sigma_14MeV.csv, KFE-123_xsec_n2n_Mo100.csv and KFE-123_xsec_np_Zn67.csv
```

## Expected outputs
- **Figure 1**: the ENDF/B-VIII.0 100Mo(n,2n)99Mo excitation function, rising from zero just above 8 MeV to a broad maximum of
  about 1.52 b at 15 MeV, with the 14.1 MeV DT line marked at 1.49 b.
- **Figure 2**: the ENDF/B-VIII.0 67Zn(n,p)67Cu excitation function, about 44 mb at 14.1 MeV and levelling at about 48 mb between
  16 and 18 MeV.
- **Figure 3**: the ENDF/B-VIII.0 cross sections of the eight fast channels at 14.1 MeV on a log scale, from 100Mo(n,2n) at
  1.49 b to 67Zn(n,p)67Cu at 44 mb, coloured by reaction family.
- **Canon check**: passes; all required public anchors present and the competing-interests line exact.

## A short reproduction of the headline values
```python
import csv

rows = [r for r in csv.reader(open('../data/KFE-123_sigma_14MeV.csv')) if r and not r[0].startswith('#')]
sig = {r[0]: dict(zip(rows[0], r)) for r in rows[1:]}
for rx, r in sig.items():
    p, a = float(r['sigma_14p1_mb']), float(r['sigma_DT_avg_mb'])
    print(f'{rx:18s} {p:8.1f} mb at 14.1 MeV   DT-line average {a:8.1f} mb')
assert abs(float(sig['100Mo(n2n)99Mo']['sigma_14p1_mb']) - 1492.5) < 1
assert min(sig, key=lambda k: float(sig[k]['sigma_14p1_mb'])) == '67Zn(np)67Cu'
```

## Data inputs
- `data/KFE-123_xsec_n2n_Mo100.csv`, the ENDF/B-VIII.0 100Mo(n,2n)99Mo excitation function, drives Figure 1.
- `data/KFE-123_xsec_np_Zn67.csv`, the ENDF/B-VIII.0 67Zn(n,p)67Cu excitation function, drives Figure 2.
- `data/KFE-123_sigma_14MeV.csv`, the ENDF/B-VIII.0 cross sections of the eight fast channels at 14.1 MeV, drives Figure 3.
- `data/KFE-123_channels.csv`, the full channel table (reaction, product, family, cross section, source; intercomparison pending).
- `data/KFE-123_canonical_anchors.csv`, `inputs/KFE-123_public_anchors.json`, the public canon and evaluated-data anchors.
- `data/KFE-123_gates.csv`/`.json`, the public results roster (established vs honest finding per row).

File integrity is checked against `KFE-123_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-123_CHECKSUMS.sha256
```
