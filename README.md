# Verification of Lewisham's "Resident Consultation 2026 – Summary of Findings"

An independent check of whether the council's consultation report (Appendix B2, Nov 2026) reflects the raw survey data: every figure is recomputed, the quotes are traced, the representativeness of respondents is examined, the questionnaire is reconstructed, and the free-text themes are checked with text analysis.

- **Results:** `reports/verification_report.md` (or `.pdf`).
- **Method:** `reports/verification_method.md`.

## Repository layout
| Path | What it is |
|---|---|
| `reports/verification_report.md` / `.pdf` | The findings: what should change in the report, most important first, plus survey design issues |
| `reports/survey_reconstruction_and_design_review.md` | The questionnaire rebuilt question by question, its design issues, and data collected but not reported |
| `reports/verification_method.md` | How the verification works, where each kind of statement comes from, and its limits |
| `reports/plan_headline_check.md` | Whether the plan document "Evidence, engagement and how they shaped Our Plan for Lewisham" (Dec 2026) takes over the report's findings correctly |
| `notebooks/verify_report.ipynb` | The analysis: every figure from the data is computed here |
| `src/verify_lib.py` | Helper functions, and the report's figures (typed in by hand) that the notebook compares with the data |
| `src/nlp_themes.py` | Theme check for Table 5 (keyword rules, topic model), with Table 5's figures |
| `data/` | The inputs; not in the repository (see below) |
| `environment.yml` | The Python environment |

## Inputs
Two files are needed in a folder `data/` (create it):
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
From the repository's top folder:
```bash
jupyter nbconvert --to notebook --execute --inplace notebooks/verify_report.ipynb
```
or open `notebooks/verify_report.ipynb` in Jupyter or VS Code and run all cells. This takes a few seconds.

The theme analysis runs inside the notebook (§8, with explanations); to print its results on their own:
```bash
python src/nlp_themes.py
```

## Outputs
- **The notebook** holds all results; no files are written. Each section shows its tables and states its result, and §9 lists every report figure that doesn't match the data.
- **The documents in `reports/`**:
  - `verification_report.md` / `.pdf` lists what should change, most important first.
  - `survey_reconstruction_and_design_review.md` is for whoever designs the next consultation.
  - `verification_method.md` explains how far the findings can be trusted: sources, method and limits.
- **To check a figure** in the documents, find it in the notebook: its sections follow the report (charts, tables, demographics, quotes, themes).
- **If the report changes** (e.g. a revised version): 
   * Its figures are typed into the code by hand, so first update them: the `REPORT_*` constants in `src/verify_lib.py`, and `REPORT` (Table 5's theme counts) and `REPORT_N` in `src/nlp_themes.py`. 
   * The theme titles (`THEME_NAMES`) and keywords (`KEYWORDS`) in `src/nlp_themes.py` are typed in too: the notebook checks that every keyword still occurs in its theme's description in the PDF, but changed titles or new wording have to be added by hand. Only the quotes are read from the PDF automatically.
   * Re-run the notebook, update the documents by hand where figures changed, and re-export `verification_report.pdf` from the Markdown.

## Authors
Analysis and code: Nadine Spychala and Claude (Opus 5.5).
