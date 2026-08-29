const REPORT_DATA = {
  "summary": {
    "total_bank_records": 57,
    "total_ledger_records": 62,
    "matched_pairs": 56,
    "match_rate_pct": 94.12,
    "exception_count": 7,
    "exceptions_by_reason": {
      "missing_in_bank": 3,
      "duplicate_in_ledger": 3,
      "missing_in_ledger": 1
    },
    "tier_breakdown": {
      "exact": 42,
      "tolerant": 12,
      "fuzzy": 2,
      "exception": 7
    }
  },
  "matches": [
    {
      "bank_txn_id": "TXN00050",
      "ledger_entry_id": "LED00050",
      "tier": "exact",
      "reason": null,
      "detail": "Reference, amount and date all match."
    },
    {
      "bank_txn_id": "TXN00004",
      "ledger_entry_id": "LED00004",
      "tier": "tolerant",
      "reason": null,
      "detail": "Same reference; amount delta \u20b90.0, date delta -3d (within tolerance)."
    },
    {
      "bank_txn_id": "TXN00016",
      "ledger_entry_id": "LED00016",
      "tier": "exact",
      "reason": null,
      "detail": "Reference, amount and date all match."
    },
    {
      "bank_txn_id": "TXN00051",
      "ledger_entry_id": "LED00051",
      "tier": "exact",
      "reason": null,
      "detail": "Reference, amount and date all match."
    },
    {
      "bank_txn_id": "TXN00006",
      "ledger_entry_id": "LED00006",
      "tier": "tolerant",
      "reason": null,
      "detail": "Same reference; amount delta \u20b90.0, date delta 1d (within tolerance)."
    },
    {
      "bank_txn_id": "TXN00026",
      "ledger_entry_id": "LED00026",
      "tier": "exact",
      "reason": null,
      "detail": "Reference, amount and date all match."
    },
    {
      "bank_txn_id": "TXN00013",
      "ledger_entry_id": "LED00013",
      "tier": "exact",
      "reason": null,
      "detail": "Reference, amount and date all match."
    },
    {
      "bank_txn_id": "TXN00052",
      "ledger_entry_id": "LED00052",
      "tier": "exact",
      "reason": null,
      "detail": "Reference, amount and date all match."
    },
    {
      "bank_txn_id": "TXN00060",
      "ledger_entry_id": "LED00060",
      "tier": "exact",
      "reason": null,
      "detail": "Reference, amount and date all match."
    },
    {
      "bank_txn_id": "TXN00039",
      "ledger_entry_id": "LED00039",
      "tier": "exact",
      "reason": null,
      "detail": "Reference, amount and date all match."
    },
    {
      "bank_txn_id": "TXN00047",
      "ledger_entry_id": "LED00047",
      "tier": "exact",
      "reason": null,
      "detail": "Reference, amount and date all match."
    },
    {
      "bank_txn_id": "TXN00057",
      "ledger_entry_id": "LED00057",
      "tier": "exact",
      "reason": null,
      "detail": "Reference, amount and date all match."
    },
    {
      "bank_txn_id": "TXN00055",
      "ledger_entry_id": "LED00055",
      "tier": "exact",
      "reason": null,
      "detail": "Reference, amount and date all match."
    },
    {
      "bank_txn_id": "TXN00028",
      "ledger_entry_id": "LED00028",
      "tier": "tolerant",
      "reason": null,
      "detail": "Same reference; amount delta \u20b915.97, date delta 0d (within tolerance)."
    },
    {
      "bank_txn_id": "TXN00014",
      "ledger_entry_id": "LED00014",
      "tier": "exact",
      "reason": null,
      "detail": "Reference, amount and date all match."
    },
    {
      "bank_txn_id": "TXN00045",
      "ledger_entry_id": "LED00045",
      "tier": "exact",
      "reason": null,
      "detail": "Reference, amount and date all match."
    },
    {
      "bank_txn_id": "TXN00029",
      "ledger_entry_id": "LED00029",
      "tier": "exact",
      "reason": null,
      "detail": "Reference, amount and date all match."
    },
    {
      "bank_txn_id": "TXN00032",
      "ledger_entry_id": "LED00032",
      "tier": "exact",
      "reason": null,
      "detail": "Reference, amount and date all match."
    },
    {
      "bank_txn_id": "TXN00033",
      "ledger_entry_id": "LED00033",
      "tier": "exact",
      "reason": null,
      "detail": "Reference, amount and date all match."
    },
    {
      "bank_txn_id": "TXN00003",
      "ledger_entry_id": "LED00003",
      "tier": "exact",
      "reason": null,
      "detail": "Reference, amount and date all match."
    },
    {
      "bank_txn_id": "TXN00002",
      "ledger_entry_id": "LED00002",
      "tier": "exact",
      "reason": null,
      "detail": "Reference, amount and date all match."
    },
    {
      "bank_txn_id": "TXN00027",
      "ledger_entry_id": "LED00027",
      "tier": "tolerant",
      "reason": null,
      "detail": "Same reference; amount delta \u20b90.0, date delta 3d (within tolerance)."
    },
    {
      "bank_txn_id": "TXN00048",
      "ledger_entry_id": "LED00048",
      "tier": "exact",
      "reason": null,
      "detail": "Reference, amount and date all match."
    },
    {
      "bank_txn_id": "TXN00022",
      "ledger_entry_id": "LED00022",
      "tier": "tolerant",
      "reason": null,
      "detail": "Same reference; amount delta \u20b919.85, date delta 0d (within tolerance)."
    },
    {
      "bank_txn_id": "TXN00038",
      "ledger_entry_id": "LED00038",
      "tier": "exact",
      "reason": null,
      "detail": "Reference, amount and date all match."
    },
    {
      "bank_txn_id": "TXN00053",
      "ledger_entry_id": "LED00053",
      "tier": "exact",
      "reason": null,
      "detail": "Reference, amount and date all match."
    },
    {
      "bank_txn_id": "TXN00058",
      "ledger_entry_id": "LED00058",
      "tier": "exact",
      "reason": null,
      "detail": "Reference, amount and date all match."
    },
    {
      "bank_txn_id": "TXN00015",
      "ledger_entry_id": "LED00015",
      "tier": "tolerant",
      "reason": null,
      "detail": "Same reference; amount delta \u20b90.0, date delta -3d (within tolerance)."
    },
    {
      "bank_txn_id": "TXN00054",
      "ledger_entry_id": "LED00054",
      "tier": "exact",
      "reason": null,
      "detail": "Reference, amount and date all match."
    },
    {
      "bank_txn_id": "TXN00019",
      "ledger_entry_id": "LED00019",
      "tier": "exact",
      "reason": null,
      "detail": "Reference, amount and date all match."
    },
    {
      "bank_txn_id": "TXN00011",
      "ledger_entry_id": "LED00011",
      "tier": "exact",
      "reason": null,
      "detail": "Reference, amount and date all match."
    },
    {
      "bank_txn_id": "TXN00044",
      "ledger_entry_id": "LED00044",
      "tier": "exact",
      "reason": null,
      "detail": "Reference, amount and date all match."
    },
    {
      "bank_txn_id": "TXN00008",
      "ledger_entry_id": "LED00008",
      "tier": "exact",
      "reason": null,
      "detail": "Reference, amount and date all match."
    },
    {
      "bank_txn_id": "TXN00059",
      "ledger_entry_id": "LED00059",
      "tier": "tolerant",
      "reason": null,
      "detail": "Same reference; amount delta \u20b90.0, date delta -3d (within tolerance)."
    },
    {
      "bank_txn_id": "TXN00007",
      "ledger_entry_id": "LED00007",
      "tier": "exact",
      "reason": null,
      "detail": "Reference, amount and date all match."
    },
    {
      "bank_txn_id": "TXN00049",
      "ledger_entry_id": "LED00049",
      "tier": "exact",
      "reason": null,
      "detail": "Reference, amount and date all match."
    },
    {
      "bank_txn_id": "TXN00037",
      "ledger_entry_id": "LED00037",
      "tier": "exact",
      "reason": null,
      "detail": "Reference, amount and date all match."
    },
    {
      "bank_txn_id": "TXN00043",
      "ledger_entry_id": "LED00043",
      "tier": "exact",
      "reason": null,
      "detail": "Reference, amount and date all match."
    },
    {
      "bank_txn_id": "TXN00001",
      "ledger_entry_id": "LED00001",
      "tier": "exact",
      "reason": null,
      "detail": "Reference, amount and date all match."
    },
    {
      "bank_txn_id": "TXN00035",
      "ledger_entry_id": "LED00035",
      "tier": "exact",
      "reason": null,
      "detail": "Reference, amount and date all match."
    },
    {
      "bank_txn_id": "TXN00042",
      "ledger_entry_id": "LED00042",
      "tier": "exact",
      "reason": null,
      "detail": "Reference, amount and date all match."
    },
    {
      "bank_txn_id": "TXN00040",
      "ledger_entry_id": "LED00040",
      "tier": "tolerant",
      "reason": null,
      "detail": "Same reference; amount delta \u20b90.0, date delta -1d (within tolerance)."
    },
    {
      "bank_txn_id": "TXN00021",
      "ledger_entry_id": "LED00021",
      "tier": "exact",
      "reason": null,
      "detail": "Reference, amount and date all match."
    },
    {
      "bank_txn_id": "TXN00046",
      "ledger_entry_id": "LED00046",
      "tier": "exact",
      "reason": null,
      "detail": "Reference, amount and date all match."
    },
    {
      "bank_txn_id": "TXN00036",
      "ledger_entry_id": "LED00036",
      "tier": "tolerant",
      "reason": null,
      "detail": "Same reference; amount delta \u20b936.91, date delta 0d (within tolerance)."
    },
    {
      "bank_txn_id": "TXN00012",
      "ledger_entry_id": "LED00012",
      "tier": "tolerant",
      "reason": null,
      "detail": "Same reference; amount delta \u20b944.35, date delta 0d (within tolerance)."
    },
    {
      "bank_txn_id": "TXN00020",
      "ledger_entry_id": "LED00020",
      "tier": "exact",
      "reason": null,
      "detail": "Reference, amount and date all match."
    },
    {
      "bank_txn_id": "TXN00025",
      "ledger_entry_id": "LED00025",
      "tier": "exact",
      "reason": null,
      "detail": "Reference, amount and date all match."
    },
    {
      "bank_txn_id": "TXN00017",
      "ledger_entry_id": "LED00017",
      "tier": "exact",
      "reason": null,
      "detail": "Reference, amount and date all match."
    },
    {
      "bank_txn_id": "TXN00005",
      "ledger_entry_id": "LED00005",
      "tier": "exact",
      "reason": null,
      "detail": "Reference, amount and date all match."
    },
    {
      "bank_txn_id": "TXN00056",
      "ledger_entry_id": "LED00056",
      "tier": "exact",
      "reason": null,
      "detail": "Reference, amount and date all match."
    },
    {
      "bank_txn_id": "TXN00024",
      "ledger_entry_id": "LED00024",
      "tier": "tolerant",
      "reason": null,
      "detail": "Same reference; amount delta \u20b938.89, date delta 0d (within tolerance)."
    },
    {
      "bank_txn_id": "TXN00009",
      "ledger_entry_id": "LED00009",
      "tier": "exact",
      "reason": null,
      "detail": "Reference, amount and date all match."
    },
    {
      "bank_txn_id": "TXN00018",
      "ledger_entry_id": "LED00018",
      "tier": "tolerant",
      "reason": null,
      "detail": "Same reference; amount delta \u20b90.0, date delta 3d (within tolerance)."
    },
    {
      "bank_txn_id": "TXN00023",
      "ledger_entry_id": "LED00023",
      "tier": "fuzzy",
      "reason": null,
      "detail": "No shared reference; matched on amount+date+description (similarity 1.00)."
    },
    {
      "bank_txn_id": "TXN00030",
      "ledger_entry_id": "LED00030",
      "tier": "fuzzy",
      "reason": null,
      "detail": "No shared reference; matched on amount+date+description (similarity 1.00)."
    }
  ],
  "exceptions": [
    {
      "bank_txn_id": "TXN00031",
      "ledger_entry_id": "LED00031",
      "tier": "exception",
      "reason": "missing_in_bank",
      "detail": "Ledger entry has no corresponding bank statement record.",
      "ai_note": "Ledger has this entry but no matching bank movement exists. Could be a manual entry made in error, or the payment hasn't settled yet. (rule-based note \u2014 no LLM key set)"
    },
    {
      "bank_txn_id": "TXN00055",
      "ledger_entry_id": "LED00055D",
      "tier": "exception",
      "reason": "duplicate_in_ledger",
      "detail": "Ledger already has a matched entry for bank ref TXN00055; this looks like a duplicate posting.",
      "ai_note": "This ledger entry duplicates one already matched to a bank record. Likely a double-posting from a retried import job. (rule-based note \u2014 no LLM key set)"
    },
    {
      "bank_txn_id": "TXN00039",
      "ledger_entry_id": "LED00039D",
      "tier": "exception",
      "reason": "duplicate_in_ledger",
      "detail": "Ledger already has a matched entry for bank ref TXN00039; this looks like a duplicate posting.",
      "ai_note": "This ledger entry duplicates one already matched to a bank record. Likely a double-posting from a retried import job. (rule-based note \u2014 no LLM key set)"
    },
    {
      "bank_txn_id": "TXN00041",
      "ledger_entry_id": "LED00041",
      "tier": "exception",
      "reason": "missing_in_bank",
      "detail": "Ledger entry has no corresponding bank statement record.",
      "ai_note": "Ledger has this entry but no matching bank movement exists. Could be a manual entry made in error, or the payment hasn't settled yet. (rule-based note \u2014 no LLM key set)"
    },
    {
      "bank_txn_id": "TXN00058",
      "ledger_entry_id": "LED00058D",
      "tier": "exception",
      "reason": "duplicate_in_ledger",
      "detail": "Ledger already has a matched entry for bank ref TXN00058; this looks like a duplicate posting.",
      "ai_note": "This ledger entry duplicates one already matched to a bank record. Likely a double-posting from a retried import job. (rule-based note \u2014 no LLM key set)"
    },
    {
      "bank_txn_id": "TXN00034",
      "ledger_entry_id": "LED00034",
      "tier": "exception",
      "reason": "missing_in_bank",
      "detail": "Ledger entry has no corresponding bank statement record.",
      "ai_note": "Ledger has this entry but no matching bank movement exists. Could be a manual entry made in error, or the payment hasn't settled yet. (rule-based note \u2014 no LLM key set)"
    },
    {
      "bank_txn_id": "TXN00010",
      "ledger_entry_id": null,
      "tier": "exception",
      "reason": "missing_in_ledger",
      "detail": "Bank statement record has no corresponding ledger entry.",
      "ai_note": "Bank shows this payment but it was never posted to the ledger. Check for a missed journal entry or a delayed batch import. (rule-based note \u2014 no LLM key set)"
    }
  ]
};
