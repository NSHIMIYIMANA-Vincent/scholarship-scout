from pathlib import Path
import json
import pandas as pd
import matplotlib.pyplot as plt

OUTPUT = Path("outputs")
OUTPUT.mkdir(exist_ok=True)

def save_outputs(raw_records, cleaned, filtered):
    with open(OUTPUT / "raw_opportunities.json", "w", encoding="utf-8") as f:
        json.dump(raw_records, f, ensure_ascii=False, indent=2)
    cleaned.to_csv(OUTPUT / "cleaned_opportunities.csv", index=False)
    filtered.to_csv(OUTPUT / "scholarships_open.csv", index=False)
    return OUTPUT / "scholarships_open.csv"

def create_report(raw_records, cleaned, filtered):
    summary = {
        "total_collected": len(raw_records),
        "after_cleaning": len(cleaned),
        "open_and_relevant": len(filtered),
        "generated_at_utc": pd.Timestamp.now(tz="UTC").isoformat()
    }
    with open(OUTPUT / "report.json", "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2)
    if not filtered.empty:
        counts = filtered["level"].replace("", "Not classified").value_counts()
        ax = counts.plot(kind="bar", title="Open opportunities by level")
        ax.set_xlabel("Level")
        ax.set_ylabel("Number of opportunities")
        plt.tight_layout()
        plt.savefig(OUTPUT / "opportunities_by_level.png", dpi=150)
        plt.close()
    return summary
