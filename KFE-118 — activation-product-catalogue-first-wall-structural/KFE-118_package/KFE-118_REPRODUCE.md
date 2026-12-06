# Reproduce, KFE-118

Everything in this package regenerates from the public-safe data with no network access and no proprietary inputs. The record
reproduces its **figures** from the public nuclear data in `data/`; the nuclear data themselves are the published public values,
cited to their libraries in `KFE-118_PROVENANCE.md`.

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
python3 KFE-118_make_figures.py
#    -> ../figures/KFE-118_fig2_relay.{png,svg}
#    -> ../figures/KFE-118_fig3_materials.{png,svg}
#    -> ../figures/KFE-118_fig1_channels.{png,svg}

# 2) verify the paper holds the public canon + nuclear-data anchors and the competing-interests line is exact
python3 KFE-118_verify_canon.py
#    -> "OK: public anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-118_reproduce.ipynb
```

## Expected outputs
- **Figure 2 (relay)**: the shutdown-dose relay, with the dominant activation product persisting over each interval from
  Mn-56 at hours through Mn-54 at months to years, to Co-60 at years and Nb-94 at millennia.
- **Figure 3 (materials)**: the material classes ranked by the illustrative time to a recycling / clearance level, silicon
  carbide and the vanadium alloy lowest, reduced-activation steel at about a century, tungsten higher, copper higher still, and
  conventional austenitic steel above the threshold for millennia.
- **Figure 1 (channels)**: the dominant fast activation cross sections at 14.1 MeV, 54Fe(n,p) and 58Ni(n,p) about 0.30 b,
  56Fe(n,p) 0.112 b, 27Al(n,alpha) about 0.12 b and 93Nb(n,2n) about 0.46 b.
- **Canon check**: passes; all required public values present and the competing-interests line exact.

## A one-line reproduction of two central claims
The relay nuclides span the shutdown-dose timescales (short-lived ones vanish while long-lived ones persist), and the source is
a 14 MeV loading field:
```python
# half-lives in years for the steel relay nuclides (public NNDC/DDEP values)
thalf = {"Mn-56": 2.58/8766, "Mn-54": 312/365.25, "Co-60": 5.27, "Nb-94": 2.0e4}
for t_yr in (1/8766, 30/365.25, 3.0, 300.0):   # ~1 hour, ~1 month, 3 years, 3 centuries
    frac = {n: 0.5 ** (t_yr / th) for n, th in thalf.items()}
    kept = ", ".join(f"{n} {frac[n]:.2f}" for n in thalf)   # fraction remaining
    print(f"at {t_yr*365.25:9.3f} d after shutdown -> fraction remaining: {kept}")
# Mn-56 is gone within a day; Mn-54 governs months to a few years; Co-60 and then Nb-94 carry the long tail.

# the 14 MeV loading field follows from the public canon fusion power
P_fus_W, E_DT_J = 85.04e6, 17.59e6 * 1.602176634e-19   # 85.04 MW; 17.59 MeV per DT reaction
rate = P_fus_W / E_DT_J
print(f"order-of-magnitude DT source strength = {rate:.2e} neutrons/s  (public canon, not a measured yield)")
```

## Data inputs
- `data/KFE-118_nuclides.csv`, the radionuclide catalogue (half-lives, gamma lines, roles), drives Table 1 and Figure 2.
- `data/KFE-118_channels.csv`, the activation reactions and their public cross sections, drives Table 2 and Figure 1.
- `data/KFE-118_materials.csv`, the material-class ranking and illustrative clearance timescales, drives Figure 3 (materials).
- `data/KFE-118_canonical_anchors.csv`, `inputs/KFE-118_public_anchors.json`, the public canon and nuclear-data anchors.
- `data/KFE-118_gates.csv`/`.json`, the public results roster (established vs honest finding per row).

File integrity is checked against `KFE-118_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-118_CHECKSUMS.sha256
```
