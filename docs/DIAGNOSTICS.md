# Private diagnostics

When a user wants a failure explained, retain the smallest useful structured receipt and keep it local. Log an opaque operation ID unrelated to a real user, action category, stage, date or elapsed time, build version if verified, outcome, and a bounded reason such as `scope_changed`, `tool_unavailable`, `readback_unavailable`, `owner_approval_needed`, or `canceled`. An unknown remains unknown. Record whether Stop was confirmed or only requested. Never record raw screenshots, documents, transcripts, private URLs, account selectors, credentials, cookies, clipboard or keystrokes. Do not carry exception strings or model generated text into the receipt.

Use owner controlled storage with narrow access, fixed retention, and bounded event size. A sample policy is seven days and 10 MiB, whichever limit arrives first. Report dropped records honestly if storage fails. Aggregate only counts and durations by type and outcome. A prepared or attempted count must never become a completed count.

Read receipts only for authorized triage. An audit event cannot dispatch an action, provide authority for another session, confirm an approval, or cause replay. If asked to share diagnostics, show only separately approved redacted summaries and strip local IDs and exact timestamps as needed.

Synthetic example:

```json
{"operation":"fixture_03","class":"local_draft","stage":"readback","duration_ms":11,"status":"unknown","reason":"readback_unavailable","retry":"hold"}
```

Next permitted step: one authorized check of the exact intended result if available. Never repeat a possible side effect just because its receipt is missing.
