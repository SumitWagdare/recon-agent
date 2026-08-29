"""
reconciliation_agent.py
------------------------
The core agent. Matches bank_statement rows against internal_ledger rows
in three tiers, each catching a class of mismatch a naive equality-check
would miss:

  Tier 1 - Exact match          : same reference, same amount, same date
  Tier 2 - Tolerant match       : same reference, amount within ₹50 OR
                                   date within 3 days (fees / posting lag)
  Tier 3 - Fuzzy match          : no shared reference; matched instead on
                                   (amount within ₹50 AND date within 3 days
                                   AND description similarity > 0.6)

Anything left over becomes an EXCEPTION, classified into a reason so a
human (or a downstream agent) knows exactly what to look at:
  - missing_in_ledger      (bank has it, ledger doesn't)
  - missing_in_bank        (ledger has it, bank doesn't)
  - duplicate_in_ledger    (ledger has two entries for one bank txn)
  - unresolved             (couldn't confidently classify - handed to LLM tier)

This mirrors the "usage monitor -> rule engine -> risk gate" style
pipeline used in the multi-agent orchestration work this is adapted from:
deterministic tiers run first and are cheap/explainable; the LLM tier is
only invoked for what's left, keeping cost and hallucination risk down.
"""

from dataclasses import dataclass, field
from datetime import datetime
from difflib import SequenceMatcher
from typing import Optional

AMOUNT_TOLERANCE = 50.0
DATE_TOLERANCE_DAYS = 3
DESC_SIMILARITY_THRESHOLD = 0.6


@dataclass
class MatchResult:
    bank_txn_id: Optional[str]
    ledger_entry_id: Optional[str]
    tier: str                 # exact | tolerant | fuzzy | exception
    reason: Optional[str] = None
    detail: str = ""


def _parse_date(d):
    return datetime.strptime(d, "%Y-%m-%d")


def _amount_close(a, b, tol=AMOUNT_TOLERANCE):
    return abs(float(a) - float(b)) <= tol


def _date_close(d1, d2, tol_days=DATE_TOLERANCE_DAYS):
    return abs((_parse_date(d1) - _parse_date(d2)).days) <= tol_days


def _desc_similarity(a, b):
    return SequenceMatcher(None, a, b).ratio()


class ReconciliationAgent:
    def __init__(self, bank_rows: list[dict], ledger_rows: list[dict]):
        self.bank_rows = {r["txn_id"]: r for r in bank_rows}
        # ledger can have duplicate entry_ids logically (LED00045 / LED00045D)
        self.ledger_rows = {r["entry_id"]: r for r in ledger_rows}
        self.results: list[MatchResult] = []

    def run(self) -> list[MatchResult]:
        matched_ledger_ids = set()
        unmatched_bank = dict(self.bank_rows)

        # --- Tier 1 & 2: reference-based matching ---
        for entry_id, ledger_row in self.ledger_rows.items():
            ref = ledger_row.get("bank_ref")
            if ref not in unmatched_bank:
                continue
            bank_row = unmatched_bank[ref]

            same_amount = float(bank_row["amount"]) == float(ledger_row["amount"])
            same_date = bank_row["date"] == ledger_row["date"]

            if same_amount and same_date:
                self.results.append(MatchResult(ref, entry_id, "exact",
                                                  detail="Reference, amount and date all match."))
                matched_ledger_ids.add(entry_id)
                del unmatched_bank[ref]

            elif _amount_close(bank_row["amount"], ledger_row["amount"]) and _date_close(bank_row["date"], ledger_row["date"]):
                delta_amt = round(float(bank_row["amount"]) - float(ledger_row["amount"]), 2)
                delta_days = (_parse_date(bank_row["date"]) - _parse_date(ledger_row["date"])).days
                self.results.append(MatchResult(
                    ref, entry_id, "tolerant",
                    detail=f"Same reference; amount delta ₹{delta_amt}, date delta {delta_days}d (within tolerance)."
                ))
                matched_ledger_ids.add(entry_id)
                del unmatched_bank[ref]
            
            else:
                delta_amt = round(float(bank_row["amount"]) - float(ledger_row["amount"]), 2)
                delta_days = (_parse_date(bank_row["date"]) - _parse_date(ledger_row["date"])).days
                self.results.append(MatchResult(
                    ref, entry_id, "exception", reason="mismatch",
                    detail=f"Same reference; amount delta ₹{delta_amt}, date delta {delta_days}d (outside tolerance)."
                ))
                matched_ledger_ids.add(entry_id)
                del unmatched_bank[ref]

        # --- Tier 3: fuzzy match for whatever has no reference hit ---
        remaining_ledger = {eid: r for eid, r in self.ledger_rows.items() if eid not in matched_ledger_ids}
        for eid, ledger_row in list(remaining_ledger.items()):
            best_txn, best_score = None, 0.0
            for txn_id, bank_row in unmatched_bank.items():
                if not (_amount_close(bank_row["amount"], ledger_row["amount"]) and
                        _date_close(bank_row["date"], ledger_row["date"])):
                    continue
                score = _desc_similarity(bank_row["description"], ledger_row["description"])
                if score > best_score:
                    best_txn, best_score = txn_id, score

            if best_txn and best_score >= DESC_SIMILARITY_THRESHOLD:
                self.results.append(MatchResult(
                    best_txn, eid, "fuzzy",
                    detail=f"No shared reference; matched on amount+date+description (similarity {best_score:.2f})."
                ))
                matched_ledger_ids.add(eid)
                del unmatched_bank[best_txn]
                del remaining_ledger[eid]

        # --- Classify what's left as exceptions ---
        # ledger entries whose bank_ref points at an already-matched bank txn -> duplicates
        for eid, ledger_row in self.ledger_rows.items():
            if eid in matched_ledger_ids:
                continue
            ref = ledger_row.get("bank_ref")
            is_duplicate = any(
                r.ledger_entry_id != eid and r.bank_txn_id == ref and r.tier in ("exact", "tolerant")
                for r in self.results
            )
            if is_duplicate:
                self.results.append(MatchResult(
                    ref, eid, "exception", reason="duplicate_in_ledger",
                    detail=f"Ledger already has a matched entry for bank ref {ref}; this looks like a duplicate posting."
                ))
            else:
                self.results.append(MatchResult(
                    ref, eid, "exception", reason="missing_in_bank",
                    detail="Ledger entry has no corresponding bank statement record."
                ))

        for txn_id in unmatched_bank:
            self.results.append(MatchResult(
                txn_id, None, "exception", reason="missing_in_ledger",
                detail="Bank statement record has no corresponding ledger entry."
            ))

        return self.results

    def summary(self) -> dict:
        total = len(self.bank_rows) + len(self.ledger_rows)
        matched = sum(1 for r in self.results if r.tier in ("exact", "tolerant", "fuzzy"))
        matched_records = matched * 2  # each match resolves one bank + one ledger row
        exceptions = [r for r in self.results if r.tier == "exception"]

        reason_counts = {}
        for r in exceptions:
            reason_counts[r.reason] = reason_counts.get(r.reason, 0) + 1

        return {
            "total_bank_records": len(self.bank_rows),
            "total_ledger_records": len(self.ledger_rows),
            "matched_pairs": matched,
            "match_rate_pct": round(100 * matched_records / total, 2) if total else 0.0,
            "exception_count": len(exceptions),
            "exceptions_by_reason": reason_counts,
            "tier_breakdown": {
                tier: sum(1 for r in self.results if r.tier == tier)
                for tier in ("exact", "tolerant", "fuzzy", "exception")
            },
        }
