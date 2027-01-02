import re
import pandas as pd
import dateparser

FIELDS = ["data science", "artificial intelligence", " ai ", "statistics",
          "mathematics", "machine learning", "computer science", "analytics",
          "computational"]
AFRICA_TERMS = ["africa", "african", "rwanda", "all nationalities",
                "international students", "developing countries", "global"]
LEVEL_TERMS = {
    "Masters": ["master", "msc", "m.sc", "graduate"],
    "PhD": ["phd", "doctoral", "doctorate"],
    "Postdoc": ["postdoc", "post-doctoral"],
    "Early career": ["early career", "young researcher"]
}
TYPE_TERMS = {
    "Scholarship": ["scholarship", "studentship", "tuition"],
    "Fellowship": ["fellowship"],
    "Internship": ["internship", "intern"],
    "Conference": ["conference", "travel grant"],
    "Grant": ["grant", "funding"],
    "Competition": ["competition", "challenge", "prize"]
}

def first_match(text, mapping):
    low = text.lower()
    for label, terms in mapping.items():
        if any(term in low for term in terms):
            return label
    return ""

def clean_and_enrich(records):
    df = pd.DataFrame(records)
    if df.empty:
        return df
    for col in ["title", "description", "link", "posted_date", "source"]:
        if col not in df:
            df[col] = ""
        df[col] = df[col].fillna("").astype(str).str.strip()
    df = df.drop_duplicates(subset=["link"], keep="first")
    combined = (df["title"] + " " + df["description"]).str.lower()

    # Heuristic extraction: these values must be checked against the original call.
    df["opportunity_type"] = df.apply(
        lambda r: r["opportunity_type"] or first_match(
            r["title"] + " " + r["description"], TYPE_TERMS), axis=1)
    df["level"] = df.apply(
        lambda r: r["level"] or first_match(
            r["title"] + " " + r["description"], LEVEL_TERMS), axis=1)
    df["field"] = df.apply(
        lambda r: r["field"] or (
            "Data science / AI / quantitative fields"
            if any(term in (r["title"] + " " + r["description"]).lower()
                   for term in FIELDS) else ""), axis=1)
    df["eligibility"] = df.apply(
        lambda r: r["eligibility"] or (
            "Possible Africa eligibility - verify"
            if any(term in (r["title"] + " " + r["description"]).lower()
                   for term in AFRICA_TERMS) else "Not stated / verify"), axis=1)

    def get_deadline(row):
        if row.get("deadline_text"):
            parsed = dateparser.parse(str(row["deadline_text"]))
            if parsed:
                return parsed.date().isoformat()
        text = row["title"] + " " + row["description"]
        # Search near common deadline words to reduce false positives.
        match = re.search(
            r"(?:deadline|apply by|application closes|closing date)\D{0,35}"
            r"([A-Za-z]+\s+\d{1,2}(?:st|nd|rd|th)?[,]?\s+\d{4}|"
            r"\d{1,2}\s+[A-Za-z]+\s+\d{4})", text, re.I)
        if match:
            parsed = dateparser.parse(match.group(1))
            if parsed:
                return parsed.date().isoformat()
        return ""

    df["deadline"] = df.apply(get_deadline, axis=1)
    df["posted_date"] = pd.to_datetime(df["posted_date"], errors="coerce", utc=True)
    df["posted_date"] = df["posted_date"].dt.strftime("%Y-%m-%d").fillna("")
    df["provider"] = df["provider"].fillna("")
    df["funding"] = df["funding"].fillna("")
    return df

def filter_open_relevant(df):
    if df.empty:
        return df.copy()
    today = pd.Timestamp.now(tz="UTC").date()
    deadlines = pd.to_datetime(df["deadline"], errors="coerce").dt.date
    field_match = df["field"].fillna("").str.len() > 0
    # Unknown/rolling deadlines are excluded from the confirmed-open list.
    open_match = deadlines.notna() & (deadlines >= today)
    africa_match = df["eligibility"].str.contains(
        "africa|rwanda|possible", case=False, na=False)
    result = df[field_match & open_match & africa_match].copy()
    result["days_remaining"] = (
        pd.to_datetime(result["deadline"]).dt.date - today
    ).apply(lambda x: x.days)
    return result.sort_values("deadline").reset_index(drop=True)
