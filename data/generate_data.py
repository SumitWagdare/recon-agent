"""
generate_data.py
-----------------
Generates two synthetic CSV files that simulate a real reconciliation
problem: a bank statement export and an internal ledger export that
SHOULD line up 1:1 but, like real life, don't.

Mismatch types intentionally injected (so the agent has real work to do):
  1. Exact matches            - same ref, amount, date            (majority)
  2. Date drift                - same ref/amount, date off by 1-3 days
  3. Amount mismatch           - same ref, amount off by a small delta (fees/rounding)
  4. Missing in ledger         - present in bank statement only
  5. Missing in bank statement - present in internal ledger only
  6. Duplicate entry           - same transaction posted twice in the ledger

Run: python generate_data.py [--n 60] [--seed 42]
Outputs: bank_statement.csv, internal_ledger.csv (in this folder)
"""

import argparse
import csv
import random
from datetime import datetime, timedelta

try:
    from faker import Faker
except ImportError:
    raise SystemExit("Run: pip install faker --break-system-packages")

DESCRIPTIONS = [
    "NEFT-Settlement", "UPI-Collect", "Vendor-Payout", "Refund-Reversal",
    "Card-Settlement", "Subscription-Charge", "Payout-Batch", "IMPS-Transfer",
]


def make_records(n: int, seed: int):
    random.seed(seed)
    fake = Faker()
    Faker.seed(seed)

    base_date = datetime(2026, 8, 1)
    bank_rows = []
    ledger_rows = []

    for i in range(1, n + 1):
        txn_id = f"TXN{i:05d}"
        date = base_date + timedelta(days=random.randint(0, 27))
        amount = round(random.uniform(500, 85000), 2)
        desc = random.choice(DESCRIPTIONS)

        bank_row = {
            "txn_id": txn_id,
            "date": date.strftime("%Y-%m-%d"),
            "amount": amount,
            "description": desc,
            "counterparty": fake.company(),
        }
        ledger_row = {
            "entry_id": f"LED{i:05d}",
            "bank_ref": txn_id,
            "date": date.strftime("%Y-%m-%d"),
            "amount": amount,
            "description": desc,
            "counterparty": bank_row["counterparty"],
        }

        # Decide what kind of case this record becomes
        roll = random.random()
        if roll < 0.65:
            # 1. Clean exact match — leave as is
            bank_rows.append(bank_row)
            ledger_rows.append(ledger_row)

        elif roll < 0.72:
            # 2. Date drift (1-3 days off in the ledger)
            drift = random.choice([-3, -2, -1, 1, 2, 3])
            drifted = (date + timedelta(days=drift)).strftime("%Y-%m-%d")
            ledger_row["date"] = drifted
            bank_rows.append(bank_row)
            ledger_rows.append(ledger_row)

        elif roll < 0.80:
            # 3. Amount mismatch (small delta, e.g. bank fee shaved off)
            delta = round(random.uniform(1, 45), 2)
            ledger_row["amount"] = round(amount - delta, 2)
            bank_rows.append(bank_row)
            ledger_rows.append(ledger_row)

        elif roll < 0.86:
            # 4. Missing in ledger — only bank has it
            bank_rows.append(bank_row)

        elif roll < 0.92:
            # 5. Missing in bank statement — only ledger has it
            ledger_rows.append(ledger_row)

        elif roll < 0.96:
            # 6. Duplicate posting in the ledger
            bank_rows.append(bank_row)
            ledger_rows.append(ledger_row)
            dup = dict(ledger_row)
            dup["entry_id"] = f"LED{i:05d}D"
            ledger_rows.append(dup)

        elif roll < 0.98:
            # 6b. Mismatch (amount drift > 50, which is outside tolerance)
            delta = round(random.uniform(55, 100), 2)
            ledger_row["amount"] = round(amount - delta, 2)
            bank_rows.append(bank_row)
            ledger_rows.append(ledger_row)

        else:
            # 7. Corrupted/missing reference — ledger import dropped the
            #    bank_ref field, so tier 1/2 (reference-based) can't match it.
            #    Only tier 3 (fuzzy: amount + date + description) can recover it.
            ledger_row["bank_ref"] = ""
            bank_rows.append(bank_row)
            ledger_rows.append(ledger_row)

    random.shuffle(bank_rows)
    random.shuffle(ledger_rows)
    return bank_rows, ledger_rows


def write_csv(path, rows, fieldnames):
    with open(path, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--n", type=int, default=60, help="number of base transactions")
    parser.add_argument("--seed", type=int, default=42)
    args = parser.parse_args()

    bank_rows, ledger_rows = make_records(args.n, args.seed)

    write_csv(
        "bank_statement.csv", bank_rows,
        ["txn_id", "date", "amount", "description", "counterparty"],
    )
    write_csv(
        "internal_ledger.csv", ledger_rows,
        ["entry_id", "bank_ref", "date", "amount", "description", "counterparty"],
    )

    print(f"Generated {len(bank_rows)} bank rows -> bank_statement.csv")
    print(f"Generated {len(ledger_rows)} ledger rows -> internal_ledger.csv")
