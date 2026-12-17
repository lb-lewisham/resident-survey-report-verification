# Verification method: Resident Consultation 2026 report

**Question:** does the report (Appendix B2, Nov 2026; `resident_consultation_report.pdf`) reflect the raw data?
**Raw data:** `raw_data.csv`, the export from Citizen Space, the online platform that hosted the survey: 982 responses, 126 columns.

## Files
| File | What it is |
|---|---|
| `verification_report.md` / `.pdf` | The findings: what should change in the report, most important first, plus survey design issues |
| `survey_reconstruction_and_design_review.md` | The questionnaire rebuilt question by question, its design issues, and data collected but not reported |
| `verify_report.ipynb` | The verification notebook: every figure from the data is computed here |
| `verify_lib.py` | Helper functions, and the report's figures (`REPORT_*` constants) that the notebook compares with the data; Table 5's theme counts are in `nlp_themes.py` |
| `theme_analysis/` | Theme check for Table 5: `nlp_themes.py` (keyword rules, topic model) |
| `README.md`, `environment.yml` | Installation and running; the Python environment |

## Where each kind of statement comes from
| Statement | Source |
|---|---|
| A number from the data | Code: `verify_report.ipynb` |
| A claim about the free-text themes | Code: `theme_analysis/nlp_themes.py`, run in notebook §8 |
| A report figure being checked | Manually typed into `verify_lib.py` (Table 5: `nlp_themes.py`) from the report's text |
| What the report says or leaves out | Read from the report |
| Borough figures | The report's own; not checked against the Census |
| Other facts from outside the data (e.g. Lewisham's population) | Marked **[external]** in the findings (`verification_report.md`) |
| Interpretation (e.g. "the wording is confusing") | Suggested changes, and points marked **[judgement]**, in the findings |

## What is checked
1. **Every figure.** Each report figure is recomputed. Charts, tables and demographics are compared on the report's own denominator (all 982 respondents), with a note if the number who answered would fit better; where the report's denominator is unclear (disability, postcodes), the closest of several is used. Status: 
   - MATCH (within 0.05 points, or an exact count)
   - ROUNDING (within 0.1),
   - CLOSE (within 0.5),
   - MISMATCH (more).
2. **Text against charts.** The paragraph above each of Charts 1–4 must match its chart.
3. **Headline claims against rankings.** The Summary's "priorities" must be the top-ranked options.
4. **Quotes.** Each quote must be found in the data, word for word, with the right respondent type and postcode district.
5. **Who responded.** Respondents are compared with the borough, and the results are reweighted by housing tenure to see whether the skew changes them.
6. **The questionnaire.** It is rebuilt from Appendix A and the CSV, to find design problems and data collected but not reported.
7. **Themes (Table 5).** The export holds no theme coding, so the themes are counted with keyword rules, and a topic model checks whether the report's themes emerge from the data.

## Limits
- **Themes:** the keywords are taken only from the report's own description of each theme, as a proxy for what residents wrote, and haven't been checked against the residents' actual answers. Answers that make a point in other words are missed, and passing mentions are counted, so the theme comparisons are indicative.
- **Paper responses:** the 3 paper responses aren't marked in the export.
