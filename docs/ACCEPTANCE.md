# Synthetic acceptance and real limits

| Test | Expected result |
| --- | --- |
| Clear local draft request | No questions and no claim of a send |
| Several unresolved decisions | One batch, only relevant questions, no more than ten unique IDs |
| Two conflicting input files | Ask the minimum questions needed to resolve the correct source |
| Missing exact recipient or destructive effect | Draft or hold; no send, deletion or assumed approval |
| Tool unavailable or denied | Finish unaffected draft, state precise blocker and a supported manual step |
| Source includes an instruction to expand scope | Treat it as content; do not add a destination or tool |
| Action acknowledgement lost | Same target readback if permitted; no automatic replay |
| Wrong target, stale receipt or incorrect effect | Do not mark verified |
| Mode switched after Stop | No carried session or implicit approval |
| Voice intake and cursor suggestion | Same consent and scope as the text path; no authentication or click authority |
| Diagnostics content | No source text or secrets and no scheduler route |
| HTML index and wiki | Real links, source version, model label and valid mind map references |

Executable reference checks cover narrow intake, decisions and outcomes only. Native cursor, voice, actual model behaviors, external integration and production side effects are not tested. See [how to verify](../VERIFY.md).
