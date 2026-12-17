"""Helpers and transcribed report figures for notebooks/verify_report.ipynb.

The notebook does the analysis; this module holds the plumbing:
  - REPORT_* constants: every figure transcribed by hand from the PDF report, except Table 5's
    theme counts, which are in nlp_themes.py
  - loading the Citizen Space export and finding columns by header text
  - check_pct / check_count / check_claim: compare a reported value with recomputed values
  - postcode parsing, PDF text extraction and quote matching
  - the per-question profile of the export

The CSV contains IP addresses and full postcodes. Nothing here prints those columns.
"""
import re
import shutil
import subprocess
from difflib import SequenceMatcher
from pathlib import Path

import pandas as pd

DATA = Path(__file__).resolve().parent.parent / "data"   # the inputs (not in the repository)
CSV = DATA / "raw_data.csv"
PDF = DATA / "resident_consultation_report.pdf"
NA = "Not Answered"   # how Citizen Space records a skipped single-choice question

# --------------------------------------------------------------------------
# Figures as published in the report (transcribed by hand from the PDF)
# --------------------------------------------------------------------------
SCALE = ["Strongly agree", "Somewhat agree", "Neither agree nor disagree",
         "Disagree", "Strongly disagree", "Don't know"]

# chart = the six percentages in the chart (SCALE order); text = (agree, disagree, neither) in the paragraph
REPORT_AGREE = {
    "Chart 1 Foundations for a good life": dict(col=("To what extent", "Foundations of a good life"),
        n=974, chart=[60.4, 29.8, 5.1, 2.7, 0.9, 0.3], text=(90.2, 3.6, 5.1)),
    "Chart 2 Support when you need it": dict(col=("To what extent", "support when you need it"),
        n=973, chart=[47.2, 34.2, 10.2, 5.0, 2.6, 0.2], text=(81.4, 7.6, 5.0)),
    "Chart 3 Opportunities to thrive": dict(col=("To what extent", "Opportunities to thrive"),
        n=973, chart=[55.8, 33.4, 7.1, 1.7, 0.8, 0.4], text=(90.2, 3.6, 5.1)),
    "Chart 4 A council you can rely on": dict(col=("To what extent", "a council you can rely on"),
        n=977, chart=[66.8, 25.9, 4.6, 1.1, 0.7, 0.3], text=(92.7, 1.8, 5.1)),
}

# Multi-select questions: header fragment of the group; {report label: (option fragment, reported %)}
REPORT_MULTI = {
    "Table 1 Foundations (choose 3)": dict(
        group="most need to improve (foundations of a good life) - ", n=None, limit=3, rows={
            "Feel safe in neighbourhoods": ("People feel safe", 60.8),
            "Cleaner, greener, proud": ("Neighbourhoods are cleaner", 55.9),
            "Children and young people": ("Children and young people", 50.7),
            "Access to affordable homes": ("genuinely affordable homes", 42.1),
            "Physical and mental health": ("better mental and physical health", 31.0),
            "Nature, biodiversity": ("Nature and biodiversity", 30.2),
            "Safe, well-maintained homes": ("safer, comfortable", 29.0)}),
    "Table 2 Support when you need it (choose 2)": dict(
        group="most need to improve (support when you need it) - ", n=None, limit=2, rows={
            "Fewer people homeless": ("homelessness", 62.7),
            "Older people and adults": ("Older people", 53.8),
            "Inequalities reduced": ("inequalities are reduced", 51.5),
            "Borough of sanctuary": ("sanctuary", 24.0)}),
    "Table 3 Opportunities to thrive (choose 2)": dict(
        group="most need to improve (Opportunities to thrive)) - ", n=None, limit=2, rows={
            "More wealth stays in Lewisham": ("more wealth stays", 63.9),
            "Good work, fair pay": ("good work, fair pay", 49.3),
            "Culture, creativity, innovation": ("Culture, creativity", 42.5),
            "Communities greater power": ("Communities have greater power", 41.3)}),
    "Table 6 Championing change (choose 3)": dict(
        group="Campaigning priorities - ", n=973, limit=3, rows={
            "Safer, cleaner, greener": ("safer, cleaner and greener", 54.3),
            "Health, care and support": ("health, care and support", 40.0),
            "Council good-quality services": ("Council can provide", 37.7),
            "Affordable homes": ("affordable homes", 35.1),
            "Children, young people, families": ("children, young people", 30.4),
            "Prevent homelessness": ("prevent homelessness", 22.8),
            "Good jobs, local businesses": ("good jobs", 21.9),
            "Power for communities": ("power for communities", 20.1),
            "Climate change": ("climate change", 18.0),
            "Other": ("Other", 8.2)}),
}

REPORT_Q11 = {  # Table 4, single choice
    "Well run, financially sustainable": ("well run", 42.8),
    "Good quality services, easy access": ("good-quality services", 42.6),
    "Listened to, respected": ("listened to", 13.5),
}

REPORT_Q12_N = 613   # open-text responses (Table 5)

# Demographics: (column fragment, reported n, {label: (predicate, reported %)})
REPORT_DEMOG = {
    "Age": ("- Age", 960, {"Under 25": (lambda v: v in ("16-19", "20-24"), 1.6)}),
    "Sex": ("your sex? Select one option - Sex", 958, {
        "Female": (lambda v: v == "Female", 57.0), "Male": (lambda v: v == "Male", 33.3)}),
    "Ethnicity": ("- Ethnicity", 910, {
        "White British": (lambda v: v.startswith("English, Scottish"), 55.8),
        "Black": (lambda v: v in ("Caribbean", "African") or v.startswith("Any other Black"), 5.7)}),
    "Household": ("- housing status", 940, {
        "Homeowners": (lambda v: v.startswith("I own"), 65.7),
        "Renters": (lambda v: v.startswith("I rent"), 19.3)}),
    "Employment": ("- employment status", 942, {
        "Working or self-employed": (lambda v: v in ("Working", "Self-employed"), 67.3)}),
    "Sexual orientation": ("- sexuality", 919, {
        "Lesbian, gay or bisexual": (lambda v: v in ("Gay or Lesbian", "Bisexual"), 12.2)}),
    "Gender identity": ("- Gender identity", 910, {
        "Different from sex at birth": (lambda v: v.startswith("Yes"), 4.5)}),
    "Armed forces": ("- armed forces", 937, {"Veteran": (lambda v: v == "Yes", 0.6)}),
    "Refugee/asylum/migrant": ("- Refugee, asylum or migrant status", 935, {"Yes": (lambda v: v == "Yes", 4.1)}),
}
REPORT_DISABILITY = (366, 27.3)
REPORT_POSTCODE = (975, 45.8)          # SE6 + SE13 share
REPORT_AGE_CLAIM = "45-49"             # "respondents predominantly aged 45-49"
BOROUGH_OWN, BOROUGH_RENT = 0.435, 0.564   # report's borough tenure figures

AGE_BANDS = ["16-19", "20-24", "25-29", "30-34", "35-39", "40-44", "45-49", "50-54",
             "55-59", "60-64", "65-69", "70-74", "75-79", "80 +"]

CONNECTION_LABELS = {  # Q1 tick-box columns -> label used in the report's quote attributions
    "I live in Lewisham": "Resident", "I work in Lewisham": "Worker", "I study in Lewisham": "Student",
    "I run a business": "Business Owner", "I visit Lewisham": "Visitor",
    "community, voluntary or faith": "Volunteer", "another connection": "Other",
}

# --------------------------------------------------------------------------
# Loading and column lookup
# --------------------------------------------------------------------------
def load(path=CSV):
    # Only truly empty cells count as missing. By default pandas also turns typed words such as
    # "None", "N/A" or "NA" into missing values (pandas >= 2.0 includes "None"), which would drop
    # real answers (e.g. "None" in the disability box) and make results depend on the pandas version.
    df = pd.read_csv(path, encoding="cp1252", keep_default_na=False, na_values=[""])
    df.columns = [c.replace("’", "'") for c in df.columns]
    # Turn curly apostrophes into straight ones in every text column. pandas 3 stores text with its own
    # "str" type instead of "object", so both are checked; otherwise "Don’t know" wouldn't match "Don't know".
    for c in df.columns:
        if df[c].dtype == object or pd.api.types.is_string_dtype(df[c]):
            df[c] = df[c].str.replace("’", "'", regex=False)
    return df


def col(df, *parts):
    """The single column whose header contains all text fragments (analyst-notes columns excluded)."""
    hits = [c for c in df.columns if all(p.lower() in c.lower() for p in parts)
            and "analyst notes" not in c.lower()]
    if len(hits) != 1:
        raise KeyError(f"{parts!r} matched {len(hits)} columns: {hits[:3]}")
    return hits[0]


def group_cols(df, fragment):
    """All tick-box columns of one multi-select question."""
    cols = [c for c in df.columns if fragment.lower() in c.lower() and "analyst notes" not in c.lower()]
    if not cols:
        raise KeyError(f"no columns for group {fragment!r}")
    return cols


def excel_letter(i):
    """0-based column index -> spreadsheet column letter (0 -> A, 26 -> AA)."""
    s = ""
    i += 1
    while i:
        i, r = divmod(i - 1, 26)
        s = chr(65 + r) + s
    return s


def pct(k, n):
    return 100.0 * k / n if n else float("nan")


# --------------------------------------------------------------------------
# Comparison bookkeeping
# --------------------------------------------------------------------------
results = []


STATUSES = ["MATCH", "ROUNDING", "CLOSE", "MISMATCH"]   # best to worst


def status(diff):
    d = abs(diff)
    if d <= 0.0501:
        return "MATCH"
    if d <= 0.1001:
        return "ROUNDING"
    if d <= 0.5001:
        return "CLOSE"
    return "MISMATCH"


def check_pct(section, item, reported, candidates, note="", basis=None):
    """candidates = {basis: recomputed %}. With basis given (the denominator the report uses), the status
    is judged on that basis, and the note names another basis that would give a better status.
    Without it (the report's denominator is unclear), the closest basis is used."""
    best = min(candidates, key=lambda b: abs(candidates[b] - reported))
    if basis is None:
        basis = best
    elif STATUSES.index(status(candidates[best] - reported)) < STATUSES.index(status(candidates[basis] - reported)):
        note = "; ".join(filter(None, [note, f"closer with basis '{best}' ({candidates[best]:.2f})"]))
    value = candidates[basis]
    results.append(dict(section=section, item=item, reported=reported, recomputed=round(value, 2),
                        basis=basis, status=status(value - reported),
                        all_bases="; ".join(f"{b}={v:.2f}" for b, v in candidates.items()), note=note))


def check_count(section, item, reported, recomputed, note=""):
    results.append(dict(section=section, item=item, reported=reported, recomputed=recomputed,
                        basis="count", status="MATCH" if reported == recomputed else "MISMATCH",
                        all_bases="", note=note))


def check_claim(section, item, reported, recomputed, ok, note=""):
    results.append(dict(section=section, item=item, reported=reported, recomputed=recomputed,
                        basis="", status="MATCH" if ok else "MISMATCH", all_bases="", note=note))


def show(prefix):
    """Comparison rows whose section starts with prefix (all_bases: the recomputed % on every denominator tried)."""
    r = pd.DataFrame(results)
    r = r[r["section"].str.startswith(prefix)]
    return r[["section", "item", "reported", "recomputed", "basis", "status", "all_bases", "note"]].reset_index(drop=True)


# --------------------------------------------------------------------------
# Postcodes, report text, quotes
# --------------------------------------------------------------------------
def outward_code(raw):
    """First postcode district mentioned, e.g. 'Se13 7HL' -> 'SE13', 'SE61SA' -> 'SE6'."""
    if not isinstance(raw, str):
        return None
    s = re.sub(r"\s+", "", raw.upper())
    m = re.match(r"^(SE|BR)(\d{1,2})(\d[A-Z]{2})(?![A-Z])", s)   # full postcode
    if m:
        return m.group(1) + m.group(2)
    m = re.match(r"^(SE|BR)(\d{1,2})", s)
    return m.group(1) + m.group(2) if m else None


def pdf_text(path=PDF):
    if not shutil.which("pdftotext"):
        raise RuntimeError("pdftotext (poppler-utils) is needed to read the report")
    return subprocess.run(["pdftotext", "-layout", str(path), "-"],
                          capture_output=True, text=True, check=True).stdout


def norm_text(s):
    return re.sub(r"[^a-z0-9]", "", str(s).lower())


def extract_quotes(txt):
    """(quote, attribution) pairs: “quote” followed by e.g. 'Resident and Worker, SE6'."""
    t = re.sub(r"\n\s*\d+\s*\n", " ", txt)
    t = re.sub(r"\s+", " ", t)
    return re.findall(r"“((?:[^“”]|“[^“”]*”)+)”\s*([A-Za-z ,]+?,\s*(?:SE|BR)\d+)", t)


def check_quotes(df, txt):
    """Find each quote by its first 40 characters (letters and digits only), then compare the whole quote
    with the answer and the attribution with the respondent's ticks and postcode. Status reflects the
    attribution; the note says whether the wording is verbatim."""
    conn_cols = {lab: col(df, "How are you responding? - ", frag) for frag, lab in CONNECTION_LABELS.items()}
    q12 = col(df, "tell us if we have missed anything here")
    text_cols = [q12] + [c for c in df.columns if (df[c].dtype == object or pd.api.types.is_string_dtype(df[c])) and c != q12]
    normed = {c: df[c].dropna().map(norm_text) for c in text_cols}
    pc_col = col(df, "Please share the first half of your postcode")
    for quote, attr in extract_quotes(txt):
        key = norm_text(quote)[:40]
        hits = [(c, i) for c in text_cols for i, v in normed[c].items() if key in v]
        rep_types = {t.strip() for t in re.split(r",| and ", attr.rsplit(",", 1)[0]) if t.strip()}
        rep_pc = attr.rsplit(",", 1)[1].strip().upper()
        if not hits:
            results.append(dict(section="Quotes", item=quote[:70], reported=attr, recomputed="", basis="",
                                status="NOT FOUND", all_bases="", note="not in any text column of the CSV"))
            continue
        c, i = hits[0]
        row = df.loc[i]
        types = {lab for lab, cc in conn_cols.items() if pd.notna(row[cc])}
        pc = outward_code(row[pc_col])
        ok = types == rep_types and pc == rep_pc
        # Letters/digits of the quote not found, in order, in the answer (an omission marked "…" costs nothing)
        q = norm_text(quote)
        differ = len(q) - sum(b.size for b in SequenceMatcher(None, q, normed[c][i], autojunk=False).get_matching_blocks())
        wording = "verbatim" if differ == 0 else f"wording differs in {differ} letter(s)"
        results.append(dict(section="Quotes", item=quote[:70], reported=attr,
                            recomputed=f"{' and '.join(sorted(types))}, {pc}",
                            basis="Q12" if c == q12 else c[-50:], status="MATCH" if ok else "PARTIAL",
                            all_bases="", note=wording if ok else f"attribution differs from the respondent's answers; {wording}"))


# --------------------------------------------------------------------------
# Per-question profile of the export
# --------------------------------------------------------------------------
def column_kind(df, c):
    """single = one column per question with 'Not Answered'; tick = one column per option holding
    the option label when ticked; text = free-text box."""
    v = df[c].dropna().astype(str)
    if (v == NA).any():
        return "single"
    if len(v) == 0:   # empty column: an unused tick option, or an unused free-text box
        last = c.split(" - ")[-1]
        return "text" if re.search(r"please (describe|tell)|describe here", last, re.I) \
            and not last.startswith("I ") else "tick"
    return "tick" if v.nunique() == 1 else "text"


def question_groups(df):
    """Group consecutive answer columns into questions. Q4/Q6/Q8/Q10 and Q7/Q9 share identical
    wording, so a new question also starts at a second single-choice column or at a tick-box
    block with a different field label."""
    groups = []
    for c in df.columns[:list(df.columns).index("Response ID")]:
        if "analyst notes" in c.lower():
            continue
        parts = [p.strip() for p in c.split(" - ")]
        k = column_kind(df, c)
        g = groups[-1] if groups else None
        if (g is None or parts[0] != g["stem"] or (k == "single" and g["single"])
                or (k == "tick" and (g["single"] or (g["tick"] and parts[1] != g["label"])))):
            g = dict(stem=parts[0], label=parts[1] if len(parts) > 2 else "", single=[], tick=[], text=[])
            groups.append(g)
        g[k].append(c)
        if k == "tick" and not g["label"] and len(parts) > 2:
            g["label"] = parts[1]
    return groups


def questionnaire_profile(df):
    rows = []
    for q, g in enumerate(question_groups(df), start=1):
        if g["single"]:
            s = df[g["single"][0]]
            qtype, n_ans, opts = "single choice", int((s != NA).sum()), sorted(set(s.dropna()) - {NA})
        elif g["tick"]:
            qtype = "multi-select"
            n_ans = int(df[g["tick"]].notna().any(axis=1).sum())
            opts = [c.split(" - ")[-1] for c in g["tick"]]
        else:
            qtype, opts = "free text", []
            n_ans = int(df[g["text"][0]].dropna().astype(str).str.strip().ne("").sum())
        for c in g["text"] or [None]:
            t = df[c].dropna().astype(str) if c else pd.Series(dtype=str)
            t = t[t.str.strip() != ""]
            rows.append(dict(q=q, question=g["stem"], type=qtype, n_answered=n_ans, n_options_seen=len(opts),
                             options="; ".join(opts), text_box=c.split(" - ")[-1] if c else "",
                             text_answers=len(t),
                             text_max_len=int(t.str.len().max()) if len(t) else None,
                             text_ge_490=int((t.str.len() >= 490).sum()) if len(t) else None))
    return pd.DataFrame(rows)
