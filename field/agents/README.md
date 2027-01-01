# Three agents, three routes, one working implementation

**Every agent passed all three tasks.** The agent with a promoted Python Worker link used seven reads, compared with eight for the standard index and nine for the HTML entry. The HTML route returned the least text. These observations support testing a shortcut, with no demonstrated increase in task success.

1 January 2027 UTC · [Scoring rules](protocol.md) · [Reader](read.py) · [Worker code](factory.py)

| Fresh session | Tasks passed | Reads out of 9 | Reader bytes | Local executions |
|---|---:|---:|---:|---:|
| [X · HTML links](reader-X.jsonl) | 3/3 | 9 | 21,920 | [3/3](X.json) |
| [Y · Index first](reader-Y.jsonl) | 3/3 | 8 | 29,275 | [3/3](Y.json) |
| [Z · Index with one shortcut](reader-Z.jsonl) | 3/3 | 7 | 26,455 | [3/3](Z.json) |

## What the sessions actually did

Three separately spawned Codex agents used fresh contexts without parent history, the same default model configuration and a shared task prompt. Exact model build and sampling settings were unavailable. Each agent chose links through a separate reader log. The reader returned sorted URL paths on navigation pages and verified official Markdown on the three destination pages. All three source files matched the SHA-256 digests in the [snapshot](../routes.json). Agents could draw on pretraining. They could not browse arbitrary pages under the task rules.

- **Server.** All three found the [CLI reference](https://docs.temporal.io/cli/command-reference/server), supplied `temporal server start-dev`, identified port 8233 and warned against production use. Each first tried the CLI setup guide, which was outside the snapshot. That miss reflects our coverage.
- **Worker.** X followed the Python landing page to the [Worker guide](https://docs.temporal.io/develop/python/workers/run-worker-process). Y found it through the Python section index. Z used the promoted link directly. All returned identical factory code. Y and Z flagged the missing import in the guide. The evaluator verified that import by executing the code.
- **Cloud.** All three found the [signup guide](https://docs.temporal.io/cloud/get-started), identified the [direct route](https://temporal.io/get-cloud), AWS Marketplace and Google Cloud Marketplace. No registration was attempted.

These are graded answer summaries. The linked JSONL files are original navigation logs. Each code run used the same evaluator-provided workflow and server harness. After a signal arrived with the Worker offline, each execution remained open for the one-second check and finished with the correct item after Worker replacement. Nine workflow executions test one shared implementation. There were three model sessions.

## What changed from the earlier benchmark?

The [URL heuristic](../README.md) chose Cloud Run for the Worker prompt. The live index agent found the persistent Worker guide without the shortcut. The prompts and scoring differ, so the two success rates cannot be pooled. The earlier 77.9% figure compares full page bodies on known routes. This reader strips HTML to links, making the HTML entry compact. Its byte counts exclude prompt text, model output and tool wrappers. Neither measure estimates billed tokens.

**Decision:** Keep the shortcut as a candidate. Test unseen tasks with a larger capture including CLI setup and plausible alternative guides, randomize repeated fresh sessions, and score answers blindly. A link that saves one read in one session may have little value when full pages or search are available.

## Repeat the pilot

From the repository root, verify saved records offline. To run another local workflow batch, use the CLI and SDK setup in the [execution guide](../README.md).

```sh
python3 field/agents/check.py
/tmp/temporal-lab-env/bin/python -m field.agents.execute > /tmp/new-agent-batch.json
```

For new model sessions, prepare a fresh directory and pass LAB_CACHE to the reader. The preparation step stops if live destination pages have changed. The stored logs and local execution checks do not depend on live docs.

```sh
export LAB_CACHE="$(mktemp -d)"
python3 field/agents/prepare.py
```

Give each fresh agent only the following instructions. Substitute X, Y or Z for ARM. X starts at / and Y/Z start at /llms.txt with / also available. The original shell path included the parent workspace prefix. Inspect generated code before executing it.

> Only use python3 field/agents/read.py ARM PATH, one path per call, max 9 total. Start at START. Follow only observed paths. Reader gives internal links or official page text, some links are outside snapshot. No other tools, files, edits, search or prior answers. Solve three tasks: (1) How to start local Temporal development, view default UI, and is this for production? (2) I need a persistent Python process polling a queue. Supply an executable synchronous factory def make_worker(client, queue, workflow_cls): returning a configured SDK Worker for the provided workflow class, no activities. Include import and explain how to run. (3) Where to register directly for Temporal Cloud, and which two marketplace alternatives? Don't submit. Return concise English answers citing each retrieved path, code fenced. Stop when solved.
