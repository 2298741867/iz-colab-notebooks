# iZ.WorlD Colab Notebooks

Dedicated repository for Google Colab Jupyter notebooks migrated out of `2298741867/.github` and local `iz-colab` workspaces.

## Notebooks
- `notebooks/iZ.WorlD.ipynb` — Primary local workspace notebook (64 cells)
- `notebooks/Copy_of_iZ_WorlD.ipynb` — Archived Colab notebook migrated from `2298741867/.github` (69 cells)

## Opening in Google Colab
- [Open `iZ.WorlD.ipynb` in Colab](https://colab.research.google.com/github/2298741867/iz-colab-notebooks/blob/main/notebooks/iZ.WorlD.ipynb)
- [Open `Copy_of_iZ_WorlD.ipynb` in Colab](https://colab.research.google.com/github/2298741867/iz-colab-notebooks/blob/main/notebooks/Copy_of_iZ_WorlD.ipynb)

## Running locally
```bash
pip install -r requirements.txt
jupyter execute notebooks/iZ.WorlD.ipynb
jupyter execute notebooks/Copy_of_iZ_WorlD.ipynb
pytest
```

Google Drive, Colab file upload, and Colab AI cells skip themselves when those Colab services are unavailable.
