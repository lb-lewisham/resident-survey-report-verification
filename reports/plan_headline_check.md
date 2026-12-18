# Consultation headlines in "Evidence, engagement and how they shaped Our Plan for Lewisham"

**Scope:** statements in the plan (`data/evidence_engagement_plan_for_lewisham.pdf`, Dec 2026) that draw on the Resident Consultation 2026 report: 4.4–4.19, 5.6 and 6.2. Each is checked against the report, and against the raw data where needed (`notebooks/verify_report.ipynb`).

**Result:** every figure matches the report. The plan also avoids three of the report's errors: the Summary's priorities, the 27.3% disability figure and "predominantly aged 45–49". Changes needed, most important first:

1. **4.19, wrong base.** Homeowners are "around 66% of those who answered", but 65.7% is of all 982 respondents; of those who answered it's 68.6%, so the skew is understated. (For Black respondents the same mislabel doesn't change the number: 5.7% vs 6.2%, both about 6%.)

2. **4.12 leaves out two themes:** active travel (47 mentions, as many as transport and young people, which are listed) and survey and outcome design (22, more than "no community left behind", 21, which is listed). The latter is the criticism of the consultation itself, which the report may already under-count (`verification_report.md`, item 10).

3. **4.11** repeats the report's "613 open-text responses" (the data has 611), and rewords two theme titles, dropping "gentrification" from housing and "safety" from crime.

4. **5.6 overstates how far staff agree with residents "particularly around housing".** They agree on homelessness (1st for both, Table 2), but not on homes: staff ranked affordable homes and safe, well-maintained homes 1st and 2nd of 7 in "The foundations of a good life"; residents ranked them 4th (42.1%) and last (29.0%) (Table 1).

5. **6.2 credits the two new Mission 2 outcomes (older adults, children and young people) to consultation feedback that the resident consultation doesn't show.** No "what have we missed?" theme is about older people; the young-people theme is joint 9th of 15, and only one respondent is reported as saying young people were left out; and the existing outcomes for these groups were chosen by about half of respondents (53.8%, 50.7%), which shows support, not a gap. If the feedback came from other engagement (e.g. Young Advisors, 4.25–4.27), the plan should say so.

6. **Wording.**
   - 4.7: "Safer neighbourhoods" for the outcome "people *feel* safe".
   - 4.7: "Supporting local businesses… (64%)" is only half of a double-barrelled option ("…and more wealth stays in Lewisham").
   - 4.19: the report's 43.5% (owners in the borough) rounds to 44%, not 43%.
