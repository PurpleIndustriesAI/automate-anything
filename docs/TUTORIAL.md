# Tutorial: from task to verified result

Only fictional examples are used here. No accounts, provider calls or desktop actions are necessary.

## 1. A clear draft request

Copy [the prompt](../START_HERE.md) and append:

```text
Turn the fictional notes below into a one page workshop brief.
Separate decisions from ideas. Keep the source unchanged.
Return the brief in this chat.

Notes: The team chose a 30 minute discussion.
One person proposed an extra demo, but it was not approved.
```

The output should report the 30 minute decision and name the demo as a proposal. No question about font or title is needed. Check both statements against the source before you call the draft complete.

## 2. One question that matters

Change the task to “Use the latest note” when both supplied notes have the same title and no reliable dates. The useful question is “Which note is authoritative, A or B?” The model can draft neutral headings while it waits. It should not infer which note wins from the order of attachments.

For Qwen 4 35B this is a fixed input decision with a short question. A frontier model may bundle another independent question only if that answer changes what it can deliver. Neither model turns intake into permission to send the draft.

## 3. An effect without confirmation

Suppose a fictional export request returns “no receipt.” Treat it as unknown, then read the exact approved destination if that capability exists. If the single read shows the intended file and expected content, report it verified. Otherwise hold the export instead of repeating it. For software integration, test this with inert receipts, never with a real recipient or an account.

Continue with [the question bank](QUESTION_BANK.md), [model profiles](MODEL_PROFILES.md), and [verification](../VERIFY.md).
