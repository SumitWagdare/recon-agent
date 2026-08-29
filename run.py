"""
run.py — main entry point.

Usage:
    python run.py                 # generate fresh data + run reconciliation
    python run.py --use-existing  # reuse existing CSVs in data/
    python run.py --no-llm        # skip LLM annotation (fully offline run)

Writes:
    reports/match_report.json  — full structured report (used by the dashboard)
    reports/match_report.csv   — flat exception list for spreadsheet review
"""

import argparse
import csv
import json
import os
import subprocess
import sys
from dataclasses import asdict

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "src"))

from reconciliation_agent import ReconciliationAgent  # noqa: E402
from llm_matcher import annotate_exceptions            # noqa: E402

BASE = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE, "data")
REPORT_DIR = os.path.join(BASE, "reports")


def load_csv(path):
    with open(path, newline="") as f:
        return list(csv.DictReader(f))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--use-existing", action="store_true", help="reuse existing CSVs instead of regenerating")
    parser.add_argument("--no-llm", action="store_true", help="skip LLM triage notes on exceptions")
    parser.add_argument("--n", type=int, default=60, help="number of synthetic base transactions")
    parser.add_argument("--seed", type=int, default=42)
    args = parser.parse_args()

    bank_csv = os.path.join(DATA_DIR, "bank_statement.csv")
    ledger_csv = os.path.join(DATA_DIR, "internal_ledger.csv")

    if not args.use_existing or not (os.path.exists(bank_csv) and os.path.exists(ledger_csv)):
        subprocess.run(
            [sys.executable, "generate_data.py", "--n", str(args.n), "--seed", str(args.seed)],
            cwd=DATA_DIR, check=True,
        )

    bank_rows = load_csv(bank_csv)
    ledger_rows = load_csv(ledger_csv)

    agent = ReconciliationAgent(bank_rows, ledger_rows)
    results = agent.run()
    summary = agent.summary()

    matches = [asdict(r) for r in results if r.tier != "exception"]
    exceptions = [asdict(r) for r in results if r.tier == "exception"]
    exceptions = annotate_exceptions(exceptions, use_llm=not args.no_llm)

    os.makedirs(REPORT_DIR, exist_ok=True)

    report = {
        "summary": summary,
        "matches": matches,
        "exceptions": exceptions,
    }
    with open(os.path.join(REPORT_DIR, "match_report.json"), "w") as f:
        json.dump(report, f, indent=2)

    with open(os.path.join(REPORT_DIR, "match_report.csv"), "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["bank_txn_id", "ledger_entry_id", "tier", "reason", "detail", "ai_note"])
        writer.writeheader()
        writer.writerows(exceptions)

    # Also write the report as an inline-embeddable JS file. Dashboard reads
    # this via a plain <script> tag instead of fetch() — fetch() of a local
    # JSON file is blocked by CORS when index.html is opened directly as
    # file:// (no server), which is exactly how most reviewers will open it.
    dash_copy = os.path.join(BASE, "dashboard", "report_data.js")
    with open(dash_copy, "w") as f:
        f.write("const REPORT_DATA = ")
        json.dump(report, f, indent=2)
        f.write(";\n")

    print("=" * 50)
    print("RECONCILIATION SUMMARY")
    print("=" * 50)
    for k, v in summary.items():
        print(f"{k:22s}: {v}")
    print("=" * 50)
    print(f"Full report  -> reports/match_report.json")
    print(f"Exceptions   -> reports/match_report.csv")
    print(f"Dashboard    -> open dashboard/index.html in a browser")


if __name__ == "__main__":
    main()
