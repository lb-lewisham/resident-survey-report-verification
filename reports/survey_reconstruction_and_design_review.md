# Reconstructed questionnaire and design review: "Our Plan for Lewisham" Resident Consultation 2026

The questionnaire as reconstructed from the report and the raw data, with response counts per question, design issues, and which answers the report leaves out.

**Sources**
1. **Appendix A of the report:** question wording and answer options.
2. **CSV column headers:** in the Citizen Space format "Question – field label – option". The field labels are the sub-headings attached to each answer box, and may or may not have been visible to respondents.
3. **The response data:** what people actually could and did enter (limits, required fields, free-text boxes).

**Survey facts from the data:**
- Online via Citizen Space (versions 8.19.0–8.20.0).
- Open from 5 October 2026; the last submission was on 4 November 2026.
- 982 responses.
- Every respondent visited all nine pages, so there was no routing or skip logic.

**Where the evidence comes from:** question wording is from Appendix A, field labels from the CSV column headers. Every count and every ⚠ finding about the data is produced by `notebooks/verify_report.ipynb`:
- §1: survey metadata
- §6: per-question counts and design checks

**Legend**
- *n answered*: responses that are not `Not Answered`; for multi-select questions, people who ticked at least one option.
- ⚠ = an issue or discrepancy.
- ❓ = can't be recovered from the sources.

**Not recoverable at all:**
- ❓ the introduction and privacy text
- ❓ any description of the outcomes shown on each page before respondents rated them
- ❓ the order in which options appeared on screen (and whether it was randomised)
  ⚠ If the options always appeared in the same order (as listed in Appendix A), options near the top may have been picked more often simply because of their position. This could affect the rankings in Q5, Q7, Q9 and Q13.
- ❓ the paper version's layout (3 responses were reportedly on paper)

---

## Page 1: Part 1: About you

**Q1. How are you responding to this consultation? Select all which apply** *(Required)*
Field label: "How are you responding?"
Type: multi-select (tick boxes). n answered = 982 (the required field worked: nobody left it blank).
- I live in Lewisham
- I work in Lewisham
- I study in Lewisham
- I run a business in Lewisham
- I visit Lewisham
- I work for a community, voluntary or faith organisation in Lewisham
- I have another connection to Lewisham (please tell us below)
- I do not have a connection to Lewisham

Free text: "If you selected other above, please tell us below" (24 answers; only 19 people ticked "another connection"; 6 typed text without ticking).
⚠ The form has no option called "other": the text box refers to "I have another connection to Lewisham" (column G; the text is column I). This is confusing wording.
⚠ 226 respondents ticked two or more connections. The report quotes them as "resident, worker, business owner, student, 'other'", but doesn't report the mix quantitatively.

**Q2. Which part of Lewisham are you most connected to? Please tell us the first half of your postcode**
Field label: "Please share the first half of your postcode"
Type: free text. n answered = 976.
⚠ No format validation: answers include full postcodes, place names ("Catford", "Forest Hill") and several districts at once.

**Q3. How did you hear about this consultation? Select all that apply**
Type: multi-select. n answered = 933.
- Email from policy@lewisham.gov.uk
- From a charity or Voluntary, Community or Social Enterprise (VCSE)
- From another council
- From a friend or family member
- Facebook
- Instagram
- Lewisham.gov.uk website
- Lewisham's internal staff communication channels
- LinkedIn
- Newspaper
- Nextdoor
- Poster
- TikTok
- X (Twitter)
- Something else, please tell us:

Free text: "If you selected other above, please tell us where you heard about this consultation" (207 answers; 47 people wrote text without ticking "Something else").
⚠ Column AA is the "Something else" tick box: a cell reading "Something else, please tell us:" means *ticked*. Column AB is the text box that belongs to it, so it isn't a separate question. Again the text box says "other" while the option says "something else", that's confusing.
⚠ Not analysed in the report. 80 of the 207 AB answers name council emails, newsletters or councillors, a council channel that isn't among the tick boxes.

---

## Page 2: Part 2: The foundations for a good life

❓ The seven outcomes were presumably introduced before Q4; spreadsheet and report do not mention any explanatory text.

**Q4. To what extent do you agree that, taken together, these are the right outcomes for Lewisham over the next four years. Select one option.**
Field label: "Foundations of a good life"
Type: single choice. n answered = 974.
- Strongly agree
- Somewhat agree
- Neither agree nor disagree
- Disagree
- Strongly disagree
- Don't know

⚠ "These outcomes" means the seven listed in Q5, but they're rated *before* Q5 lists them (assumption: the survey page showed them first ❓).
⚠ (minor) Rating the set "taken together" is a coherent question: disagree if you object to any outcome. Its limit is that a "disagree" doesn't say *which* outcome is the problem, so Q4, Q6, Q8 and Q10 can't show which of the 18 draft outcomes to revise. Disagreement is small (1.8–7.6% of those who answered, per theme), so the practical impact is limited.

**Q5. Which THREE of these outcomes do you think matters most in Lewisham over the next four years? Select up to three options.**
That's the version of Q5 in the report; the field label in the spreadsheet also says, in addition to the above question: "Which three outcomes **most need to improve** (foundations of a good life)".
Type: multi-select, "up to three". n answered = 977.
- More people to have access to genuinely affordable homes that meet their needs.
- People to live in safer, comfortable and well-maintained homes.
- People have better mental and physical health throughout their lives, with health inequalities reduced.
- Children and young people get the best start in life and every opportunity to thrive.
- Neighbourhoods are cleaner, greener and places people are proud to call home.
- People feel safe in their neighbourhoods and public spaces.
- Nature and biodiversity thrive, and Lewisham is more sustainable and resilient to a changing climate.

⚠ The limit wasn't enforced: 41 people ticked 4–7 options. 33 ticked only 1–2 (allowed).
⚠ Each column header contains both phrases ( what "matters most", and "most need to improve"). These are different questions. If both appeared on the form, respondents were given two instructions at once.

---

## Page 3: Part 3: Support when you need it

❓ The four outcomes were presumably introduced before Q6; spreadsheet and report do not mention any explanatory text.

**Q6. To what extent do you agree that, taken together, these are the right outcomes for Lewisham over the next four years. Select one option.**
Field label: "extent of agreement (support when you need it)"
Type: single choice, same six options as Q4. n answered = 975.

⚠ "These outcomes" means the four listed in Q7, but they're rated *before* Q7 lists them (assumption: the survey page showed them first ❓).

**Q7. Which TWO of these outcomes do you think matters most in Lewisham over the next four years? Select up to two options.**
That's the version of Q7 in the report; the field label in the spreadsheet also says, in addition to the above question: "Which two outcomes **most need to improve** (support when you need it)".
Type: multi-select, "up to two". n answered = 964.
- Fewer people experience homelessness or housing insecurity
- Older people and adults who need care and support live well with independence, choice, dignity and connection.
- People feel welcome and valued in a borough of sanctuary, with strong and connected communities.
- Social and environmental inequalities are reduced, so everyone has a fair opportunity to live well and benefit from a healthy environment.

⚠ Limit not enforced: 20 people ticked 3–4 options. 63 ticked only 1 (allowed).

---

## Page 4: Part 4: Opportunities to thrive

❓ The four outcomes were presumably introduced before Q8; spreadsheet and report do not mention any explanatory text.

**Q8. To what extent do you agree … Select one option.**
Field label: "extent of agreement (Opportunities to thrive)"
Type: single choice, same six options. n answered = 975.

⚠ "These outcomes" means the four listed in Q9, but they're rated *before* Q9 lists them (assumption: the survey page showed them first ❓).

**Q9. Which TWO of these outcomes do you think matters most in Lewisham over the next four years? Select up to two options.**
That's the version of Q9 in the report; the field label in the spreadsheet also says, in addition to the above question: "Which two outcomes **most need to improve** (Opportunities to thrive))" (the double bracket is in the original).
Type: multi-select, "up to two". n answered = 975.
- People have access to good work, fair pay and opportunities to build secure futures.
- Local businesses, co-operatives and social enterprises thrive, and more wealth stays in Lewisham.
- Culture, creativity and innovation create opportunities and help Lewisham flourish.
- Communities have greater power and influence over decisions that affect their lives.

⚠ Limit not enforced: 13 people ticked 3–4 options. 30 ticked only 1 (allowed).
⚠ Several options are double-barrelled (e.g. "businesses … thrive, **and** more wealth stays in Lewisham"), so it's unclear which part people were choosing.

---

## Page 5: Part 5: A Council you can rely on

❓ The three outcomes were presumably introduced before Q10; spreadsheet and report do not mention any explanatory text.

**Q10. To what extent do you agree … Select one option.**
Field label: "extent of agreement (a council you can rely on)"
Type: single choice, same six options. n answered = 977.

⚠ "These outcomes" means the three listed in Q11, but they're rated *before* Q11 lists them (assumption: the survey page showed them first ❓).

**Q11. Which ONE of these outcomes do you think matters most in Lewisham over the next four years? Select one option.**
Field label: "which outcome (a council you can rely on)"
Type: single choice. n answered = 972.
- People receive good-quality services that are easy to access and meet their needs.
- People feel listened to, respected and treated with care by their Council.
- The Council is well run, financially sustainable and makes the best use of its people, data, technology and resources.

⚠ This is a single-choice question, but the only analyst note in the export records that one respondent "also chose" a second option, possibly on a paper form.

---

## Page 6: Have we missed anything?

**Q12. Thinking about all the outcomes you have seen, is there anything important for Lewisham's future that you think we have missed? Write in the box below:**
Field label: "tell us if we have missed anything here"
Type: free text. n answered = 611 non-blank (one reads "N/A", four just "No").
⚠ The appendix states a 500-character limit only for Q14, but Q12 **appears to have had one too** (inferred from the data, not documented): the longest answer is exactly 500, 17 answers are exactly 500 and 98 are 481–499, the same pattern as Q14. The "other" boxes show no such pile-up (Q13 longest 420; Q3 has one answer of 512). 13 of the 17 answers of exactly 500 characters end with a full sentence, so most of these respondents seem to have trimmed their text to fit; the other 4 stop mid-phrase. One Q12 answer and one Q14 answer complain about the limit.

---

## Page 7: Part 6: Championing Change for Lewisham

**Q13. Which THREE areas should the Council focus on most when speaking up for Lewisham? Select up to three options**
Field label: "Campaigning priorities"
Type: multi-select, "up to three". n answered = 973.
- More funding and powers to provide affordable homes.
- More support to prevent homelessness.
- Better funding for health, care and support services.
- More support for children, young people and families.
- More investment in safer, cleaner and greener neighbourhoods.
- More action and funding to respond to climate change.
- More support for good jobs, fair pay and local businesses.
- More power for communities to shape local decisions.
- Improved funding so the Council can provide good-quality services.
- Other – please tell us below.

Free text: "Please tell us if you think we should be advocating on something else" (102 answers; 22 without ticking "Other").
⚠ Limit not enforced: 23 people ticked 4–9 options. 92 ticked only 1–2 (allowed).
⚠ Neither Appendix A nor the export explains what "speaking up for Lewisham" means (presumably lobbying central government and other bodies for funding and powers); any introduction on the page is unknown ❓. If respondents read it as another "what should the Council prioritise?" question, that would explain why the answers largely repeat Q5–Q11.
⚠ How strongly Q13 answers follow the earlier priority questions: the share picking a Q13 option among people who did, and didn't, pick the matching outcome earlier (Q5, Q7, Q9, Q11). Q13 adds real information only for health and care and for council services.

  | Topic | Picked in Q13 if chosen earlier | If not chosen earlier | Ratio |
  |---|---|---|---|
  | affordable homes | 67.1% | 12.0% | 5.6× |
  | homelessness | 30.8% | 9.3% | 3.3× |
  | safe / clean / green | 64.8% | 16.4% | 4.0× |
  | children and young people | 51.6% | 8.5% | 6.1× |
  | climate / nature | 43.1% | 7.2% | 6.0× |
  | jobs and business | 23.8% | 3.3% | 7.1× |
  | community power | 35.7% | 9.0% | 4.0× |
  | health and care | 45.7% | 28.0% | 1.6× |
  | council services | 41.1% | 35.2% | 1.2× |

⚠ The free text isn't analysed in the report.

---

## Page 8: Part 7: Questions for the Mayor

**Q14. What would you like to ask the Mayor about the Borough Plan? We will use themes from these questions to help shape future communications about the Borough Plan and future engagement events. Write in the box below:** (limit 500 characters)
Field label: "let us know if you have a question to ask the mayor about the borough plan here"
Type: free text. n answered = 498.
⚠ Not analysed in the report which, given that many residents answered, is quite an oversight.

---

## Page 9: Part 8: More about you

All questions on this page were optional.

**Q15. Which of these age groups applies to you? Select one option.** n answered = 960.
16-19 · 20-24 · 25-29 · 30-34 · 35-39 · 40-44 · 45-49 · 50-54 · 55-59 · 60-64 · 65-69 · 70-74 · 75-79 · 80 + · Prefer not to say
⚠ No under-16 option, so respondents are 16 or older, which matters for the report's under-25 comparison (verification_report.md, item 6).

**Q16. What is your sex? Select one option.** n answered = 958.
Female · Male · Prefer not to say · Other, please describe: (free-text box; 1 ticked, 0 descriptions given)

**Q17. What is your ethnicity? Select one option.** n answered = 910.
- English, Scottish, Welsh, Northern Irish or British
- Irish
- Gypsy or Irish Traveller
- Roma
- Any other White background, tell us below
- White and Black Caribbean
- White and Black African
- White and Asian
- Any other Mixed or Multiple background, tell us below
- Indian
- Pakistani
- Bangladeshi
- Chinese
- Any other Asian background, please tell us below
- Caribbean
- African
- Any other Black, Black British, or Caribbean background, tell us below
- Arab
- Any other ethnic group, please tell us below

Free text: "Other ethnicity" (137 answers).
⚠ Appendix A lists "Roma" twice (under White and again under Other); the data has a single "Roma" value.
⚠ There's no "Prefer not to say" option, unlike every other equality question.

**Q18. Please tell us if any of the following disabilities or health conditions apply to you. You may have more than one, so please select all that apply. If none of these applies to you, please select 'A different disability or health condition' and give brief details.**
Type: multi-select. n = 366 ticked at least one box: 112 only "I prefer not to say", 254 at least one condition; 616 ticked nothing. 45 ticked "A different disability", 37 of them only that box.
- Physical or mobility related
- Sensory (hearing, sight or both)
- Longstanding illness or health condition, such as cancer, HIV/AIDS, heart disease, diabetes or epilepsy
- Mental health condition
- Cognitive or learning disability
- I prefer not to say
- A different disability or health condition, please tell us (free text, 68 answers; 34 of them mean "no condition", e.g. "None", "N/A", "I'm healthy")

⚠ **There is no "No / none" option**, so a blank means either "no condition" or "skipped". Since nearly everyone answered the other "About you" questions (e.g. 960 of 982 gave an age), blanks most likely mean no condition. The bigger problem is the instruction to tick "A different disability" if none apply, probably meant as "if none of these *describe your condition*": as written, it told people with no condition to tick that box. 15 did so and wrote "None" or similar, so they count as having a condition; the effect is small (25.9% → 24.3%). The report's own disability figure has a larger error (verification_report.md, item 4; notebook §4.3).

**Q19. How would you define your sexual orientation? Select one option.** n answered = 919.
Heterosexual/Straight · Bisexual · Gay or Lesbian · I prefer to define my own sexuality, please tell us · I prefer not to say
Free text: "describe your own sexual orientation" (11 answers).
Tick-box answers reported in the report's demographics table (LGB 12.2%); free text not reported.

**Q20. Is your gender identity different from the gender you were assigned at birth? Select one option.** n answered = 910.
Yes, please tell us your gender identity below · No · I prefer not to say
Free text: "Define your own gender identity" (25 answers).
Tick-box answers reported (4.5% "identified with a gender different from gender assigned at birth"); free text not reported.

**Q21. What is your religion or belief? Select one option.** n answered = 927.
No religion or belief · Atheist · Christian · Buddhist · Hindu · Jewish · Muslim · Sikh · A different religion or belief, please tell us: · I prefer not to say
Free text (26 answers). ⚠ The whole question is missing from the report: neither the answers nor the free text appear.

**Q22. What type of household do you live in? Select one option.** n answered = 940.
- I own my own home with a mortgage
- I own my own home without a mortgage
- I rent my home privately
- I rent my home through a housing association or other social housing provider
- I am currently staying with family for free
- I am currently staying with friends for free
- I am in temporary accommodation
- I am supported housing (sic)
- I live in a care facility
- I do not currently have a fixed address
- Prefer not to say

⚠ The question says "type of household", which usually means who you live with (alone, couple, family…), but the options are about **tenure**: whether you own, rent, or live somewhere another way. There's also no option for **shared ownership** (part-buy, part-rent), so those respondents had to pick "own", "rent" or "prefer not to say"; 2 Q12 answers mention shared ownership.

**Q23. What is your current employment status? Select one option.** n answered = 942.
Working · Self-employed · Looking after family/home · Unemployed · Retired · Full time education · Prefer not to say · Other, please tell us: (free text, 15 answers)
⚠ Single choice, although people can be in several situations at once (e.g. a student or retired person who also works). Each had to pick one, so who counts as "working" depends on what each person chose.
The report's employment comparison (67.3% vs 62.1%) is discussed in verification_report.md, item 6.

**Q24. Would you describe yourself as a refugee, asylum seeker or migrant? Select one option.** n answered = 935.
Yes · No · Prefer not to say

**Q25. Are you a member of the Armed Forces/Veteran? Select one option.** n answered = 937.
Yes · No · Prefer not to say

---

## Summary of design issues found while reconstructing

Grouped by how much each issue affects what the results can be used for. The grouping is a judgement.

**More serious: they change how main results can be read**
1. **"Matters most" vs "most need to improve" (Q5, Q7, Q9).** These are the main priority questions, and both phrases appear in their column headers. Importance and need for improvement are different questions. If respondents saw both, it's unclear which one they answered, and so what the rankings in Tables 1–3 mean. Whether the second phrase was visible can't be told.
2. **"Speaking up for Lewisham" (Q13) isn't explained**, and the answers largely repeat Q5–Q11. Table 6 may show general priorities rather than advocacy priorities.

**Moderate**
3. **Disability (Q18):** no "none" option, and the instruction tells people with no condition to tick "A different disability". 15 people did so and wrote "None" or similar; the effect is small (25.9% → 24.3%).
4. **Household (Q22):** titled "type of household" but asks about tenure, with no shared-ownership option. Tenure is what the report's representativeness comparison relies on.
5. **Double-barrelled options (Q9)**, so it's unclear which part people chose.
6. **Ethnicity (Q17):** no "Prefer not to say", unlike every other equality question; "Roma" is duplicated in the appendix.
7. **Option order is unknown ❓.** If options always appeared in the same order, those near the top may have been picked more often because of their position, which could affect the rankings in Q5, Q7, Q9 and Q13. Potential issue only.

**Less serious**
8. **Agreement questions (Q4, Q6, Q8, Q10)** rate a *set* of outcomes, so they can't show which outcome people reject; disagreement is small (1.8–7.6%). They also appear to come before the outcomes are listed, unless the page introduced them ❓.
9. **Choice limits weren't enforced:** 41 (Q5), 20 (Q7), 13 (Q9) and 23 (Q13) people, 1–4% per question, ticked more than allowed, and all their picks were counted. More people ticked fewer than allowed (33, 63, 30 and 92), which the questions permit ("Select up to …"). The two roughly cancel out, so the tables' totals look normal (299.7%, 192.1%, 196.9% and 288.4% of 982) and don't reveal the over-ticking.
10. **Apparent, undocumented 500-character limit** on Q12 (17 answers at exactly 500, 98 at 481–499).
11. **"Other" text boxes:** their wording doesn't match the option they belong to (Q1, Q3), and they accept text without the matching tick (Q1: 6, Q3: 47, Q13: 22), so counts based on ticks understate "other".
12. **Employment (Q23):** single choice, although people can be in several situations at once.
13. **No format check on postcodes** (Q2).

## Collected but not reported

**More serious**
- **Q14, questions for the Mayor:** 498 answers, and the report doesn't mention the question at all, although it told respondents "We will use themes from these questions…".
- **Q3, how people heard about the consultation:** neither the tick-box answers nor the 207 free-text answers are reported. Given the low response, this is the main evidence on which outreach channels worked, which matters for future engagement.

**Moderate**
- **Q21, religion or belief:** neither the answers nor the free text are reported. It is the only equality question left out entirely.

**Less serious**
- **Q13 "other" free text (102 answers):** the tick-box answers are reported (Table 6); the free text isn't.
- **Q1, connection to Lewisham:** the report lists the types of connection (resident, worker, business owner, …) but gives no counts. Little is lost: 960 of 982 respondents live in Lewisham.
