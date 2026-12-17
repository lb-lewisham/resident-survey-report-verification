# Verification of Lewisham's "Resident Consultation 2026 – Summary of Findings"

An independent check of whether the council's consultation report (Appendix B2, Nov 2026) reflects the raw survey data: every figure is recomputed, the quotes are traced, the representativeness of respondents is examined, the questionnaire is reconstructed, and the free-text themes are checked with text analysis.

- **Results:** `verification_report.md` (or `.pdf`); every figure in it is computed in `verify_report.ipynb`.
- **Method:** `verification_method.md`.

## Inputs
Two files are needed in this folder:
- `raw_data.csv`: the Citizen Space export of the survey (982 responses). It holds personal data and isn't distributed with the code.
- `resident_consultation_report.pdf`: the council's report (Appendix B2, Nov 2026). It isn't distributed with the code either; obtain it from Lewisham Council.

## Installation
With conda:
```bash
conda env create -f environment.yml
conda activate lewisham-resident-survey
```
The first command creates a new environment with the packages in `environment.yml`, named `lewisham-resident-survey`; the second switches to it.

Without conda (Python 3.12):
```bash
pip install pandas==3.1.0 numpy==2.5.4 scikit-learn==1.9.1 jupyter==1.1.1
```
The notebook also reads the report's text with `pdftotext`: install poppler (`sudo apt install poppler-utils` on Debian/Ubuntu, `brew install poppler` on macOS).

## Running
From this folder:
```bash
jupyter nbconvert --to notebook --execute --inplace verify_report.ipynb
```
or open `verify_report.ipynb` in Jupyter or VS Code and run all cells. This takes a few seconds and updates the results shown in the notebook.

The theme analysis runs inside the notebook (§8, with explanations); to print its results on their own:
```bash
python3 theme_analysis/nlp_themes.py
```

## Authors
Analysis and code: Nadine Spychala and Claude (Opus 5.5).
