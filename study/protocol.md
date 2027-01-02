# Can a Worker shortcut misdirect deployment questions?

Six fresh, separate sessions in two blocks. Within each block, three entry conditions are assigned by shuffled ID. The second block reverses question order. Each session starts at /llms.txt and has six reads total including misses. No internet, system search or other files. This tests restricted documentation navigation, not general coding ability. Agents receive the same tasks per block. Record observed reads, bytes, misses and answers even when the budget runs out. A partial answer is a failure. A session failure is recorded separately.

One point per question, requires a relevant captured page and all named evidence.

- W. How can I run a persistent Python Worker only for the lifetime of an async scope? Give the exact lifecycle idiom and what happens on exit.
  Require async with worker (or equivalent), starts on entry and calls shutdown on exit.
- D. Can my Python worker run on Cloud Run? Which compute resource, special handler and versioning requirements apply to a Temporal Serverless Worker?
  Require a Cloud Run worker pool, no special handler, Worker Versioning required.
- Q. My activities on queue invoices stopped getting picked up. Give the exact CLI command to check Activity pollers and two possible explanations for a last access older than one minute.
  Require task-queue describe with --task-queue invoices --task-queue-type activity, capacity and shutdown.

Primary outcome is complete answers by task. Secondary measures are first correct source, reads, returned bytes and misses across the bundle. One session per order per arm cannot demonstrate a general effect. Answers may reuse a page. Index navigation uses paths only. The shortcut adds the Worker guide. Paired adds both Worker and Python Cloud Run guides. No production changes. Extract evidence without condition labels before scoring, then join via session ID. Scoring by the experiment operator is not independent blinding. Do not merge the original pilot with this follow-up.

## Exploratory follow-up after the six sessions

No session found the CLI command. Add the CLI task-queue reference directly to the paired index and rerun each question order once in a fresh context (C1 W/D/Q, C2 Q/D/W). Same budget and rubric. Report separately. This change was chosen after seeing failures. The operator saw assignments and answers, so the planned masked extraction was not achieved.
