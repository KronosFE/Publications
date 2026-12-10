# Reproduce - KFE-113

## Environment
- Python 3.10+ with `matplotlib` (3.x). No network access and no GPU are needed to regenerate the figures from the archived
  anchors; the neutronics ensembles that produced those anchors are described in `KFE-113_PROVENANCE.md`.

## Steps
1. `python3 scripts/KFE-113_make_figures.py`
   - reads `data/KFE-113_bom.csv`, `data/KFE-113_enrichment_tbr.csv`, `data/KFE-113_swu.csv`, `data/KFE-113_centrepost_shield.csv`
   - writes `figures/KFE-113_fig1_bottleneck.{png,svg}` … `figures/KFE-113_fig4_centrepost.{png,svg}`
   - passes every SVG through the coordinate-precision guard and asserts the superseded internal-canon tokens are absent.
2. `python3 scripts/KFE-113_verify_canon.py`
   - confirms the rendered paper HTML holds the frozen public-canon anchors, that the competing-interests line appears exactly
     once in the fixed wording, and that no forbidden token or em-dash is present.
3. `jupyter notebook scripts/KFE-113_reproduce.ipynb` (optional)
   - a one-cell walk-through that regenerates Figure 2 (the enrichment relaxation) from `data/KFE-113_enrichment_tbr.csv`.

## Expected outputs
- Four figures in `figures/`, byte-stable across runs (no randomness).
- `verify_canon: OK`.
- Checksums match `KFE-113_CHECKSUMS.sha256` (verify with `shasum -c KFE-113_CHECKSUMS.sha256` from inside the package).
