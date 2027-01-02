from src.collect import collect_opportunities
from src.process import clean_and_enrich, filter_open_relevant
from src.save_report import save_outputs, create_report
from src.emailer import send_results

def main():
    print("1/5 Collecting...")
    raw = collect_opportunities()
    print(f"Collected {len(raw)} posts")

    print("2/5 Cleaning and enriching...")
    cleaned = clean_and_enrich(raw)

    print("3/5 Filtering open and relevant opportunities...")
    filtered = filter_open_relevant(cleaned)

    print("4/5 Saving CSV and report...")
    csv_path = save_outputs(raw, cleaned, filtered)
    summary = create_report(raw, cleaned, filtered)
    print(summary)

    print("5/5 Email delivery...")
    send_results(csv_path, filtered)
    print("Pipeline completed.")

if __name__ == "__main__":
    main()
