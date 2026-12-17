#!/usr/bin/env python3
"""Check the report's Table 5 theme counts for Q12 ("anything we have missed?").

Methods
  1. Keyword rules       a fixed list of keywords per theme (KEYWORDS below); an answer counts
                         towards every theme with at least one keyword in it. Gives a count
                         per theme that can be compared with Table 5.
  2. Topic model (NMF)   unsupervised: groups answers by shared vocabulary *without* being
                         told the themes. Shows whether the report's themes emerge from the
                         data on their own, and whether there are topics the report misses.

Output (printed; shown with explanations in notebooks/verify_report.ipynb, section 8)
  - report vs keyword counts, ranks and shares per theme
  - NMF topics with top words and best-matching keyword themes

Usage (from the repository's top folder)
  python src/nlp_themes.py
"""
import re
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.decomposition import NMF
from sklearn.feature_extraction.text import ENGLISH_STOP_WORDS, TfidfVectorizer

warnings.filterwarnings("ignore", message="This pattern is interpreted as a regular expression")
RAW = Path(__file__).resolve().parent.parent / "data" / "raw_data.csv"
Q12_FRAGMENT = "tell us if we have missed anything here"
SEED = 2026

# Table 5 of the report (number of times each theme occurred; 591 responses analysed)
REPORT = {
    "CLEAN": 141, "COUNCIL": 121, "HOUSING": 80, "ECONOMY": 71, "CRIME": 64, "REGEN": 62,
    "CLIMATE": 54, "COMMUNITY": 52, "TRANSPORT": 47, "ACTIVE": 47, "YOUTH": 47,
    "MENTAL": 23, "SURVEY": 22, "INCLUSION": 21, "ISRAEL": 5,
}
REPORT_N = 591
THEMES = list(REPORT)
THEME_NAMES = {   # the report's theme titles (Table 5)
    "CLEAN": "Cleaner, Safer and Better Maintained Neighbourhoods",
    "COUNCIL": "Council Trust, Communication and Delivery",
    "HOUSING": "Housing, Affordability and Gentrification",
    "ECONOMY": "Business Investment and a Thriving Economy",
    "CRIME": "Crime, Antisocial Behaviour and Safety",
    "REGEN": "Regeneration, Town Centres and the Future of Catford",
    "CLIMATE": "Climate, Environment and Green Infrastructure",
    "COMMUNITY": "Community Spaces, Culture and Social Infrastructure",
    "TRANSPORT": "Transport and Connectivity",
    "ACTIVE": "Streets Designed for Walking, Cycling and Active Travel",
    "YOUTH": "Young People, Youth Services and Opportunities",
    "MENTAL": "Mental Health, Addiction and Community Support",
    "SURVEY": "Survey and Outcome Design",
    "INCLUSION": "No Community Left Behind",
    "ISRAEL": "Israel/Palestine conflict",
}

# Keyword rules. Every keyword is a word or phrase from its own theme's description in the report's Section 6
# (the theme's title and bullet points, not the quoted answers); generic words ("respondents", "concerns",
# "support") are left out. theme_descriptions() and keywords_not_in_descriptions() check this against the PDF.
# Each pattern lists the keywords separated by "|". Matching ignores capitals, and a keyword counts anywhere
# in the answer, also inside a longer word ("hous" matches "housing"); "\b" marks a word boundary.
KEYWORDS = {
    "CLEAN": r"clean|maintain|fly.?tip|litter|graffiti|waste collection|council tax|neglect|run.?down|lime bike|clutter|pride|speed limit|road safety",
    "COUNCIL": r"council services|appointment|face.to.face|digital|controlled parking|councillor|complain|enquir|\btrust|delivery plan|accountab|transparen|communicat|consult|\bfois?\b|licensing|council spending|\bgps?\b|model market|cinema|willow way|\btrees?\b|joined.up|coordinat",
    "HOUSING": r"hous|displac|grow old|affordab|gentrif|new development|housing development|property development|landlord|tenant|repair|shopping centre|landsec|\bhmos?\b|downsiz|empty homes|\bhomes?\b|homeless",
    "ECONOMY": r"business|independent|parking|\brents?\b|\bshops?\b|caf[eé]|restaurant|vape|betting|barber|vacant|commercial|high ?streets?|town cent|econom|shopfront|shopping centre|invest|night.?time|\bbars?\b|entertainment|visitor",
    "CRIME": r"crime|anti.?social|\basb\b|polic(e|ing)|cctv|lighting|unsafe|\bsafety\b|drug use|prostitut|aggressive|street drinking|noise|begging|theft|burglar|speeding|speed camera|dangerous driving|violence|\bwomen\b|insecurity",
    "REGEN": r"regenerat|catford|town cent|high ?streets?|cinema|bromley",
    "CLIMATE": r"climate|environment|green infrastructure|recycl|sustainab|\bltns?\b|low traffic|pollution|extreme heat|flood|resilien|emergenc|waste disposal|\btrees?\b|greening|low.?carbon|electric vehicle|heat pump|solar",
    "COMMUNITY": r"cultur|creativ|community spaces?|isolation|cohesion|community facilit|librar|leisure|(?<!tran)sport|\bparks?\b|community cent|play ?tower|volunteer|heritage|historic|music|\barts?\b|artist|performance spaces?|diversit",
    "TRANSPORT": r"transport|\bbus(es)?\b|bakerloo|connectivity|traffic|congest|parking|\bcars?\b",
    "ACTIVE": r"walk|(?<!re)cycl|active travel|pedestrian|crossing|e.?bikes?|pavement|wheelchair|pushchair|speeding",
    "YOUTH": r"young people|youth|children|apprentic|mentor|childcare|nurser|education|school|(?-i:\bSEND\b)|special educational",
    "MENTAL": r"mental|addict|substance|wellbeing|veteran",
    "SURVEY": r"survey|outcome|too broad|disagree|buzzword|realistic|achievable|interconnected|consultation|\bquestions?\b",
    "INCLUSION": r"inclus|disadvantage|white working|carer|disab|workers.? rights|accessib|cohesion|belonging|asylum|refugee|left behind",
    "ISRAEL": r"israel|palestin|antisemit|jewish|ethical investment|human rights",
}

EXTRA_STOP = {"lewisham", "council", "borough", "need", "needs", "people", "think", "make", "like",
              "really", "area", "areas", "local", "just", "want", "would", "also", "better", "lot",
              "get", "much", "many", "things", "thing", "feel", "ensure", "support", "important",
              "residents", "years", "way", "able", "don", "doesn", "isn", "ve", "ll", "re"}


def load_texts():
    """Non-blank Q12 answers. Only empty cells count as missing, as in verify_lib.load()
    (so an answer such as "N/A" is kept, and results don't depend on the pandas version)."""
    df = pd.read_csv(RAW, encoding="cp1252", keep_default_na=False, na_values=[""])
    col = [c for c in df.columns if Q12_FRAGMENT in c][0]
    s = df[col].dropna().astype(str)
    s = s[s.str.strip() != ""]
    return s.str.replace("’", "'", regex=False).str.replace(r"\s+", " ", regex=True).str.strip()


def keywords(pattern):
    """The keywords of one pattern: split at the "|" signs that aren't inside brackets."""
    out, depth, cur = [], 0, ""
    for ch in pattern:
        depth += ch == "("
        depth -= ch == ")"
        if ch == "|" and depth == 0:
            out.append(cur)
            cur = ""
        else:
            cur += ch
    return out + [cur]


def theme_descriptions(report_text):
    """Each theme's description in the report's Section 6: its title plus its bullet points (quoted answers,
    which aren't indented as bullets, are left out). report_text: `pdftotext -layout` output of the report."""
    lines = report_text.split("\n")
    start = [i for i, l in enumerate(lines) if l.strip() == "6. What are we missing?"][0]
    titles = {name.lower(): code for code, name in THEME_NAMES.items()}
    desc, cur, in_bullet = {}, None, False
    for line in lines[start + 1:]:
        text = re.sub(r"\s+", " ", line.strip())
        if re.match(r"\d+\.\s+[A-Z]", line):               # next numbered section heading
            break
        if text.lower() in titles:                           # a theme's heading
            cur = titles[text.lower()]
            desc[cur], in_bullet = [THEME_NAMES[cur]], False
        elif cur and re.match(r"\s{1,4}•", line):           # a bullet point
            desc[cur].append(text.lstrip("• "))
            in_bullet = True
        elif cur and in_bullet and re.match(r"\s{5,10}\S", line) and not text.isdigit():
            desc[cur][-1] += " " + text                      # continuation of the bullet
        else:
            in_bullet = False
    return {code: " ".join(parts) for code, parts in desc.items()}


def keywords_not_in_descriptions(descriptions):
    """(theme, keyword) pairs whose keyword doesn't occur in that theme's description; should be empty."""
    return [(t, k) for t in THEMES for k in keywords(KEYWORDS[t]) if not re.search(k, descriptions[t], re.I)]


def keyword_table():
    """One row per theme: its code, the report's title, and its keywords."""
    return pd.DataFrame([(t, THEME_NAMES[t], ", ".join(keywords(KEYWORDS[t]))) for t in THEMES],
                        columns=["code", "report theme", "keywords"])


def keyword_coding(texts):
    """One 0/1 column per theme: 1 if the answer matches the theme's keyword rule."""
    return pd.DataFrame({t: texts.str.contains(p, case=False, regex=True).astype(int)
                         for t, p in KEYWORDS.items()}, index=texts.index)


def comparison_table(K):
    """Report vs keyword counts, % of answers, ranks and shares of all mentions, per theme."""
    comp = pd.DataFrame({"report_count": pd.Series(REPORT), "keyword_count": K[THEMES].sum()})
    comp["report_%_of_591"] = (100 * comp["report_count"] / REPORT_N).round(1)
    comp["keyword_%_of_answers"] = (100 * comp["keyword_count"] / len(K)).round(1)
    comp["report_rank"] = comp["report_count"].rank(ascending=False, method="min")
    comp["keyword_rank"] = comp.loc[list(REPORT), "keyword_count"].rank(ascending=False, method="min")
    comp["report_share_of_mentions_%"] = (100 * comp["report_count"] / comp["report_count"].sum()).round(1)
    comp["keyword_share_of_mentions_%"] = (
        100 * comp["keyword_count"] / comp.loc[list(REPORT), "keyword_count"].sum()).round(1)
    whole = ["report_count", "report_rank", "keyword_rank"]          # counts and ranks as whole numbers
    comp[whole] = comp[whole].astype("Int64")
    return comp.sort_values("report_count", ascending=False)


def rank_correlation(comp):
    """Spearman rank correlation between report and keyword counts over the report's 15 themes."""
    r = comp.loc[list(REPORT), ["report_count", "keyword_count"]]
    return r.rank().corr().iloc[0, 1]


def topic_model(texts, K, k=15, min_answers=3):
    """NMF topics, each with its top words and the keyword themes most over-represented in it
    (share of the topic's answers matching the theme vs share of all answers). A theme is listed only
    if at least min_answers of the topic's answers match it: for a rare theme (e.g. ISRAEL, 5 answers)
    a single match would otherwise give a large ratio."""
    stop = list(ENGLISH_STOP_WORDS | EXTRA_STOP)
    vec = TfidfVectorizer(min_df=3, max_df=0.4, stop_words=stop, sublinear_tf=True,
                          token_pattern=r"(?u)\b[a-zA-Z][a-zA-Z]+\b")
    X = vec.fit_transform(texts)
    nmf = NMF(n_components=k, random_state=SEED, init="nndsvda", max_iter=1000)
    W = nmf.fit_transform(X)
    words = np.array(vec.get_feature_names_out())
    dominant = W.argmax(axis=1)
    base = K[THEMES].mean()
    lines = [f"NMF topic model, k={k}, on {len(texts)} residents' answers (TF-IDF, English + custom stop words)\n",
             "For each topic: n = answers in the topic; its 12 most typical words; and up to 3 themes whose",
             "keywords are more common in the topic's answers than in all answers, e.g. 'CLEAN 36 of 42 (86%)",
             "vs 163 of 611 (27%), x3.2'. Themes found in fewer than",
             f"{min_answers} of the topic's answers are skipped.\n"]
    for j in range(k):
        top = words[np.argsort(nmf.components_[j])[::-1][:12]]
        members = dominant == j
        if members.sum() == 0:
            continue
        hits = K.loc[members, THEMES]
        share = hits.mean()
        lift = (share / base)[(hits.sum() >= min_answers) & (share > base)].sort_values(ascending=False).head(3)
        n = int(members.sum())
        best = "; ".join(f"{t} {int(hits[t].sum())} of {n} ({100 * share[t]:.0f}%) vs {int(K[t].sum())} of {len(K)} "
                         f"({100 * base[t]:.0f}%), x{l:.1f}" for t, l in lift.items())
        lines.append(f"Topic {j + 1:2d}  n={int(members.sum()):3d}  words: {' '.join(top)}")
        lines.append(f"           keyword themes over-represented: {best}\n")
    return "\n".join(lines)


def main():
    texts = load_texts()
    K = keyword_coding(texts)
    comp = comparison_table(K)

    pd.set_option("display.width", 200)
    print(f"Answers: {len(texts)} non-blank; {int((K.sum(axis=1) == 0).sum())} match no keyword rule "
          f"(report analysed {REPORT_N})")
    print(f"Themes per answer: keyword rules {K[THEMES].sum(axis=1).mean():.2f}; "
          f"report {sum(REPORT.values()) / REPORT_N:.2f}\n")
    print(comp.to_string())
    print(f"\nRank correlation report vs keyword rules (Spearman, 15 report themes): {rank_correlation(comp):.2f}")

    print("\n" + topic_model(texts, K))


if __name__ == "__main__":
    main()
