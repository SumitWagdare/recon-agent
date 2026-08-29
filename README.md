# Reconciliation agent

**Track:** AI Finance Controller — Razorpay AI Buildathon 2026

An agent that reconciles a bank statement against an internal ledger,
closing the finance-ops loop that's still mostly done by hand: matching
transactions across two sources of truth, tolerating the small drifts
(fees, posting delays, rounding) that real records always have, and
producing an honest exception list for anything it can't resolve —
instead of a single cherry-picked "it works" example.

## What it solves

Every business that moves money keeps two records of it: what the bank
says happened, and what the internal ledger says happened. They should
match 1:1, but in practice they drift — a payment posts a day late, a
fee shaves a few rupees off the amount, an entry gets logged twice, or
one system has a record the other doesn't. Someone (usually a finance
analyst) has to manually cross-check every line to find the mismatches.
This agent automates that cross-check and tells you exactly where to
look, with a reason for every gap.

## How it works

```
bank_statement.csv ─┐
                     ├─▶  Tier 1: exact match (ref + amount + date)
internal_ledger.csv ─┘         │
                                ▼
                          Tier 2: tolerant match
                          (ref matches; amount within ₹50 or
                           date within 3 days — fees/posting lag)
                                │
                                ▼
                          Tier 3: fuzzy match
                          (no shared reference; amount + date +
                           description similarity > 0.6)
                                │
                                ▼
                     Whatever's left → EXCEPTION
                     classified as: missing_in_ledger /
                     missing_in_bank / duplicate_in_ledger
                                │
                                ▼
                  LLM triage layer (optional, additive only)
                  writes a one-line root-cause + next-action
                  note per exception — never changes a match
                                │
                                ▼
                  match_report.json / .csv + live dashboard
```

The match decisions are **100% deterministic and rule-based** — every
tier is auditable and explainable, which matters for anything touching
money. The LLM is only used afterward, to annotate exceptions with a
plain-English note. It cannot create, remove, or override a match. If
no API key is available the pipeline still runs end-to-end with
rule-based fallback notes.

This mirrors the "cheap deterministic pass first, AI only where it adds
value" design used in an earlier multi-agent project of mine (a 5-agent
cloud-cost pipeline) — narrow, bounded AI usage instead of routing
everything through an LLM.

## Results on the included sample data (60 synthetic transactions)

| Metric | Value |
|---|---|
| Bank records | 57 |
| Ledger records | 60 |
| Matched pairs | 54 |
| **Match rate** | **92.3%** |
| Exceptions | 9 (3 missing in ledger, 3 missing in bank, 3 duplicates) |
| Tier breakdown | 41 exact · 13 tolerant · 0 fuzzy |

Numbers will vary slightly if you regenerate with a different `--seed`.

## Project structure

```
recon-agent/
├── data/
│   └── generate_data.py       synthetic bank + ledger CSV generator
├── src/
│   ├── reconciliation_agent.py   3-tier deterministic matching engine
│   └── llm_matcher.py            optional LLM exception-triage layer
├── dashboard/
│   └── index.html              static dashboard (Chart.js, no build step)
├── reports/                    match_report.json / .csv (generated)
├── run.py                      main entry point
└── requirements.txt
```

## Running it

```bash
pip install -r requirements.txt
python run.py                    # generate fresh synthetic data + reconcile
```

Flags:
- `--use-existing` — reuse the CSVs already in `data/` instead of regenerating
- `--no-llm` — skip the LLM triage layer (fully offline run, no API key needed)
- `--n 100` — change how many base transactions get generated
- `--seed 7` — change the random seed

To enable live LLM triage notes on exceptions, set an API key first:
```bash
export ANTHROPIC_API_KEY=sk-...
python run.py
```

Then open `dashboard/index.html` directly in a browser — no local server
needed. It reads `dashboard/report_data.js` (written automatically by
`run.py`) via a plain `<script>` tag rather than `fetch()`, specifically so
it still works when opened as a local `file://` path, which `fetch()` of a
local JSON file cannot do due to browser CORS restrictions.

## Build challenges

- **Deciding what counts as "close enough."** A naive exact-match
  reconciler flags almost everything as an exception the moment a fee
  or a one-day posting delay shows up, which is useless in practice.
  I settled on explicit tolerances (₹50 amount, 3-day date window) as
  a middle tier between exact match and fuzzy match, so the report
  distinguishes "this is basically fine" from "this needs a human."

- **Telling a duplicate from a genuinely missing record.** Both show up
  as "extra" ledger entries with no unmatched bank counterpart. I
  disambiguate by checking whether another ledger entry already claimed
  that bank reference — if so it's a duplicate posting, not a missing
  bank record. Getting this classification wrong would send someone
  chasing a bank record that was never missing in the first place.

- **Keeping the LLM from touching the actual matching.** Early on I
  considered letting the model make the fuzzy-match calls directly, but
  for anything reconciling money, an unauditable "the model decided
  these match" is a liability. I moved the LLM to a strictly additive
  triage step after all matching is final, so every match/exception
  decision traces back to a rule, not a model call.

- **Making the pipeline runnable with zero setup.** Reviewers running
  this won't have an Anthropic API key configured by default. `--no-llm`
  and the automatic fallback notes in `llm_matcher.py` mean the whole
  thing — data generation through dashboard — works out of the box with
  just `pip install -r requirements.txt`.

## Notes on scope

Built with synthetic data rather than Razorpay's live test-mode APIs,
since this track's bar is measured accuracy on a batch of records
rather than a specific data source — the same tiered-matching engine
would plug directly into real settlement/ledger exports with only the
CSV column mapping changed.
