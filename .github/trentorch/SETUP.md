# TrenTorch README automation

The GitHub Action regenerates the root README on pushes to `main`. Save each solution as `solution.py` or `solution.ipynb` directly inside a top-level folder named for the official TrenTorch problem slug.

- Preview locally: `python .github/trentorch/update_readme.py`
- Refresh the public curriculum snapshot (requires curl): `python .github/trentorch/refresh_catalog.py`
- Commit and push the refreshed snapshot to apply changes.
- Check **Actions → Update TrenTorch README** for runs or to trigger one manually.

The workflow updates only the marked README block. Solutions absent from the curriculum snapshot are listed separately.
