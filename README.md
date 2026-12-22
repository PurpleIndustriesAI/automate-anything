<p align="center"><img src="assets/Automate_Anything_Lockup.svg" alt="Automate Anything by Purple Industries" width="680"></p>
<p align="center"><img src="assets/Proof_Badges.svg" alt="MIT license, 25 offline tests, source preview" width="380"></p>

# Finish the task, not the questionnaire

Give a model the whole task once. **Automate Anything** helps it ask only the questions that change the outcome, do the authorized work, and show what was actually verified. Start with a document, a set of supplied files, or a software review. It works as a pasteable guide in an existing chat and needs no installation.

## Contents

[Start in one minute](#start-in-one-minute) · [See a real example](#see-a-real-example) · [How it works](#how-it-works) · [Model choice](#model-choice) · [DeskDive roadmap](#deskdive-roadmap) · [Verify the project](#verify-the-project) · [Help improve it](#help-improve-it)

## Start in one minute

1. Open [START_HERE.md](START_HERE.md) and copy the prompt into your existing chat.
2. Append the task, the inputs the model may use, and what a successful result looks like.
3. If the task is clear, the model should start. Otherwise it asks one batch of only the questions it needs, up to ten distinct questions.

## See a real example

> Turn the two fictional workshop notes I attached into a one page brief. Separate decisions from proposals, keep the originals unchanged, and give me the result here. If two entries disagree, flag the disagreement.

Expected response: the model writes the brief without asking about fonts or filenames. It identifies conflicting entries rather than filling them in. If one attachment is missing, it describes what it can finish and names the missing input. It does not report that it saw the missing attachment.

[Follow the tutorial](docs/TUTORIAL.md) for a clear request, a scoped clarification, and an uncertain result.

## How it works

![Workflow: describe the task, clarify essentials, work within scope, verify the result](assets/Workflow_Map.svg)

- **Gather:** Capture the goal, exact inputs, permitted changes, destination, and proof of success.
- **Ask once:** Group unresolved decisions. Skip defaults that do not matter or can be changed easily.
- **Work within scope:** Continue routine authorized steps. A review step stays attached to the exact action that needs it.
- **Verify:** Report the result from observed evidence, not a tool acknowledgment. If an action may have happened and the result is unclear, check safely before deciding what comes next.

Best for draft documents, organizing approved copies, source comparisons, and synthetic software tests. The guide grants no access, runs no jobs, and makes no decisions on behalf of the owner. [Execution contract](docs/EXECUTION_CONTRACT.md) · [Question bank](docs/QUESTION_BANK.md) · [Privacy and diagnostics](docs/DIAGNOSTICS.md)

## Model choice

**Qwen 4 35B and other small models:** use the compact checklist, fixed question IDs, and one step at a time. **Frontier models:** adapt the wording or parallelize independent safe reads, but keep the same authorization and outcome checks. [Profiles and examples](docs/MODEL_PROFILES.md)

## DeskDive roadmap

DeskDive **Guide mode** is the preferred future presentation for a local outline, visible cursor suggestions, and owner control. The standalone prompt is usable today. The source preview does not package DeskDive, control a desktop, or bind chat or voice to any device. [Interface plan and release gates](docs/CURSOR_CHAT_VOICE.md)

## Verify the project

The source preview includes 25 deterministic offline tests, five neutral example cases, and a portable optional skill. The tests check decisions and documentation, not real model behavior or a native app. No GitHub Actions are required or configured. [Run checks locally](VERIFY.md) · [HTML index](INDEX.html) · [Wiki](wiki/Automate_Anything.md) · [Mind map](wiki/Automate_Anything.canvas) · [Version notes](CHANGELOG.md)

## Help improve it

See [contribution guidelines](CONTRIBUTING.md), [security reporting](SECURITY.md), and [troubleshooting](docs/FAQ.md). Report examples with fictional or scrubbed data only.

[MIT license](LICENSE) · [Notices](NOTICE) · [Brand and migration](docs/BRANDING.md)

Source preview authored by Astra 6.2. No installable release or independent runtime benchmark is claimed.
