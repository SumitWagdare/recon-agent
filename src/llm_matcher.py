"""
llm_matcher.py
--------------
This is the "AI" layer on top of the deterministic tiers in
reconciliation_agent.py. It does NOT decide matches — the rule engine
already did the cheap, explainable, auditable work. What the LLM adds is
triage: for every exception, it writes a short human-readable note
suggesting the likely root cause and a recommended next action, the way
a finance analyst's assistant would annotate a reconciliation report.

Kept deliberately separate from the matching logic so:
  - the match decisions stay 100% rule-based, deterministic and auditable
    (a requirement for anything touching money)
  - the LLM's job is narrow (summarize + suggest), which limits blast
    radius if it ever says something wrong
  - it degrades gracefully to a rule-based note if no API key is set,
    so the pipeline is fully runnable without any credentials

Set ANTHROPIC_API_KEY in the environment to enable live LLM notes.
"""

import os
import json

FALLBACK_NOTES = {
    "missing_in_ledger": "Bank shows this payment but it was never posted to the ledger. "
                          "Check for a missed journal entry or a delayed batch import.",
    "missing_in_bank": "Ledger has this entry but no matching bank movement exists. "
                        "Could be a manual entry made in error, or the payment hasn't settled yet.",
    "duplicate_in_ledger": "This ledger entry duplicates one already matched to a bank record. "
                            "Likely a double-posting from a retried import job.",
    "mismatch": "Same reference found in both, but amount or date differs beyond allowed tolerances. Needs review.",
}


def _fallback_note(reason: str) -> str:
    return FALLBACK_NOTES.get(reason, "Needs manual review — could not classify automatically.")


def annotate_exceptions(exceptions: list, use_llm: bool = True) -> list:
    """
    exceptions: list of MatchResult-like dicts with keys
        bank_txn_id, ledger_entry_id, reason, detail
    Returns the same list with an added 'ai_note' field per exception.
    """
    api_key = os.environ.get("ANTHROPIC_API_KEY")

    if not use_llm or not api_key:
        for exc in exceptions:
            exc["ai_note"] = _fallback_note(exc.get("reason")) + " (rule-based note — no LLM key set)"
        return exceptions

    try:
        import anthropic
        client = anthropic.Anthropic(api_key=api_key)
    except Exception as e:
        for exc in exceptions:
            exc["ai_note"] = _fallback_note(exc.get("reason")) + f" (LLM unavailable: {e})"
        return exceptions

    for exc in exceptions:
        prompt = (
            "You are a finance-ops triage assistant. In ONE short sentence, "
            "state the most likely root cause and the recommended next action "
            "for this reconciliation exception. Be concrete, no hedging.\n\n"
            f"Reason code: {exc.get('reason')}\n"
            f"Detail: {exc.get('detail')}\n"
            f"Bank txn: {exc.get('bank_txn_id')}, Ledger entry: {exc.get('ledger_entry_id')}\n"
        )
        try:
            resp = client.messages.create(
                model="claude-3-5-sonnet-latest",
                max_tokens=120,
                messages=[{"role": "user", "content": prompt}],
            )
            exc["ai_note"] = "".join(
                block.text for block in resp.content if getattr(block, "type", "") == "text"
            ).strip()
        except Exception as e:
            exc["ai_note"] = _fallback_note(exc.get("reason")) + f" (LLM call failed: {e})"

    return exceptions


if __name__ == "__main__":
    # quick manual test
    demo = [{"bank_txn_id": "TXN00001", "ledger_entry_id": None,
              "reason": "missing_in_ledger", "detail": "test"}]
    print(json.dumps(annotate_exceptions(demo), indent=2))
