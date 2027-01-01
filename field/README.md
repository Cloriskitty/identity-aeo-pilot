# 02 / Can a developer get from a question to a running Worker?

[Follow-up: three independent agents tested these routes](agents/README.md)

**Decision:** Test a direct Python Worker link in a preview of the documentation index. A small index reduced reading volume, yet a simple navigator took a wrong turn. Promoting one existing link fixed that turn locally. Three plain-language questions still missed their designated pages.

[Official AI entry points](https://docs.temporal.io/with-ai) · [Link snapshot](routes.json) · [All 18 navigation traces](walk.json) · [Controlled workflow runs](control.json)

## A. Measure the cost of a known route

On 1 January 2027 UTC, I fetched the [HTML homepage](https://docs.temporal.io/) and the [Markdown index](https://docs.temporal.io/llms.txt) plus their selected section pages. The audit verifies each link, then reads the same Markdown destination in both arms and checks for commands or signup URLs. The Python landing page already links directly to the Worker guide. Counting an unnecessary intermediate page would overstate the index advantage.

| Destination | HTML reads | Index reads | HTML path bytes | Index path bytes |
|---|---:|---:|---:|---:|
| [Local server and UI](https://docs.temporal.io/cli/command-reference/server) | 4 | 3 | 164,256 | 28,364 |
| [Run a Python Worker](https://docs.temporal.io/develop/python/workers/run-worker-process) | 3 | 3 | 136,923 | 32,591 |
| [Cloud signup options](https://docs.temporal.io/cloud/get-started) | 3 | 3 | 121,498 | 32,639 |
| **Cold-path sum** | **10** | **9** | **422,677** | **93,594** |

The three selected routes used 77.9% fewer body bytes in aggregate. Shared pages count once per task. These are uncompressed content sizes, excluding assets. They cannot establish token savings, user speed or signup lift. The Cloud check stops at the outbound links.

## B. Let the navigator choose

[Navigator](walk.py) sees the current page's internal URLs and the question. It picks the most query words matched beyond the current path, breaking ties by shorter path then alphabetical order. It stops on zero overlap, outside the captured graph or after four pages. The grader alone checks the target. This tests a deterministic routing heuristic on a partial graph. A different page could also answer the question.

| Prompt | HTML | Index | Index + local edit |
|---|:---:|:---:|:---:|
| CLI server command reference | ✓ | ✓ | ✓ |
| Start local server and open web UI | — | — | — |
| Python workers run worker process | ✓ | — | ✓ |
| How can Python poll a task queue? | — | — | — |
| Cloud get started | ✓ | ✓ | ✓ |
| Register a hosted account | — | — | — |
| **Exact guide reached** | **3/6** | **2/6** | **3/6** |

The index exposed `/serverless-workers/cloud-run.md` at the top level. Matching “workers” and “run” beat the single “python” token in the Python section URL. The local patch surfaced the existing Worker guide at the same level. It recovered one prompt, with no losses on this set. The patch was designed after seeing the failure. No production site changed.

## C. Verify that the workflow actually completes

A separate [Python integration test](run_local.py) starts a fresh local Temporal server, checks gRPC health and verifies HTTP 200 plus the default namespace through the UI API. It starts an approval workflow, queries its pending item, stops the Worker, sends an approval signal, waits one second and reads server history. A replacement Worker on the same queue must return the original item with an approved status.

| Trial | After one second without Worker | After replacement | Time to result |
|---|---|---|---:|
| 1 | Signal recorded, running | Completed | 17.7 ms |
| 2 | Signal recorded, running | Completed | 16.9 ms |
| 3 | Signal recorded, running | Completed | 20.7 ms |

Each trial used a unique queue and execution. Time starts immediately before replacement Worker construction. One server stayed up across the trials. This checks a graceful Worker handoff on an in-memory server. It does not test server loss, a process crash or model autonomy. [Three earlier smoke runs](trials.json) omitted the pause and are excluded from the table.

**Failure log.** An initial UI assertion searched static HTML for a brand string and timed out despite a healthy endpoint. The revised check verifies content type and queries the namespace API. Another attempt hit a recently closed port. The preflight now permits socket reuse and the server must start successfully.

## Engineering handoff

Docs engineering can preview one top-level link to the existing Python Worker guide. Keep the section index and canonical guide intact. Verify that the new link resolves, preserves both baseline hits and routes the Worker query to Python. DevRel should collect unseen questions before further edits, especially “poll a queue” and hosted signup phrasing.

For a follow-up with independent coding agents, freeze the model, tools, timeout and machine image. Randomize fresh sessions between homepage alone and homepage plus index. Compare task completion, operations, timeouts and incorrect Cloud redirects. Require the same service checks and workflow result. For Cloud, stop before submission. Reject the change if it introduces unsafe commands, wrong-runtime guidance or a loss on controls. The subsequent pilot used a constrained reader and separate code execution.

## Reproduce

From the repository root, Python 3.10+ for offline replay. The snapshot stores links, body sizes and SHA-256 digests. Live pages may change.

```sh
python3 field/walk.py > /tmp/temporal-walk.json
diff -u field/walk.json /tmp/temporal-walk.json
python3 -m unittest -v
# Optional live refresh, reads public docs only
python3 field/routes.py > /tmp/temporal-routes.json
```

For the execution test, install the [official CLI 1.11.0](https://github.com/temporalio/cli/releases/tag/v1.11.0) and leave loopback ports 7233 and 8233 available. Tested on macOS arm64, Python 3.14.3, Server 1.33.0 and UI 2.61.0. The test stops its own server on exit. Set TEMPORAL_BIN if the binary is outside PATH.

```sh
python3 -m venv /tmp/temporal-lab-env
/tmp/temporal-lab-env/bin/python -m pip install temporalio==1.38.0
/tmp/temporal-lab-env/bin/python field/run_local.py > /tmp/temporal-new-run.json
```
