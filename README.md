# AI Agent Developer Experience Lab

**Can a coding agent diagnose a stalled Temporal task queue from the documentation alone?**

**[Try the live demo →](https://cloriskitty.github.io/agent-dx-lab/)** · [Inspect the read logs](study/logs) · [Review the scoring rules](study/protocol.md)

Six agents missed the same CLI command. After I added a direct link to the command reference, two fresh agents found it. Replay their paths side by side to see where they diverged. This independent study uses a limited snapshot of Temporal’s documentation.

## Explore the demo

1. **Agent replays** — select a question to inspect what the agent established. Select a read to see its size and source. Switch the question order to see the incomplete deployment answer.
2. **CLI follow-up** — compare the same order before and after surfacing the [task queue command reference](https://docs.temporal.io/cli/command-reference/task-queue).
3. **Try a question** — compare “Can my Python worker run on Cloud Run?” with “Python Cloud Run”. The first gives the Worker and Python Cloud Run guides three matching words each. The shorter Worker URL wins. The second selects the deployment guide in the paired index. This is an offline URL heuristic, separate from the recorded AI sessions.

## Temporal study

Eight fresh Codex sessions, three questions per session, six reads total per session. A pass requires a complete answer supported by a retrieved page. Each row combines two opposite question orders. Counts are complete answers.

| Entry links added to the snapshot | Worker | Cloud Run | Pollers | Reads |
|---|---:|---:|---:|---:|
| None | 2/2 | 2/2 | 0/2 | 6 + 6 |
| Worker | 2/2 | 1/2 | 0/2 | 6 + 6 |
| Worker and Python Cloud Run | 2/2 | 2/2 | 0/2 | 6 + 6 |
| Exploratory follow-up adding CLI to both links | 2/2 | 2/2 | 2/2 | 6 + 4 |

The CLI page was already reachable via `/cli/llms.txt`. No original session opened that index. Four suggested plausible causes but lacked the exact command. In B3 the agent reached a general Cloud Run guide yet left Python handler support unconfirmed. Finding a related page alone would overstate success.

The follow-up was designed after observing failures. The bounded reader exposes path lists and eight document bodies. Several agents tried unavailable troubleshooting pages. Misses reflect this snapshot and cannot establish defects in live Temporal docs. One session per order per condition, operator scoring and shared model behavior limit generalization. Next test a larger troubleshooting capture with repeated runs and unseen queue names before recommending an index change.

[Protocol](study/protocol.md) · [Assignments and document hashes](study/plan.json) · [Read logs](study/logs) · [Grades in Worker, deployment, poller order](study/grades.json) · [Runtime evidence](study/runtime.json)

## Run locally

Open `docs/index.html` in a browser or run the following command and visit [localhost](http://127.0.0.1:8784). No API key or build required.

```sh
python3 -m http.server 8784 --bind 127.0.0.1 --directory docs
```

## Reproduction

- Run `python3 -m unittest` and `python3 -m study.build` from the repository root to check and rebuild the static evidence. The viewer presents answer summaries, not verbatim transcripts.
- For new sessions, export `LAB_CACHE=$(mktemp -d)` and run `python3 -m study.prepare`. A changed public document stops the download on hash mismatch. Keep the same cache for all reader calls. In fresh contexts give each agent only the questions and reader instructions from the protocol. Start with `python3 study/reader.py A1 /llms.txt`, then request one observed path per call. Review answers manually and preserve new logs separately.
- For a separate runtime check, follow the [local setup](field/README.md) and run `python3 -m study.runtime`. Three local workflows resumed after Worker replacement. The poller command exited successfully against a dev server. This checks command acceptance only. No production incident or Cloud Run deployment was reproduced.

## Earlier work

**[Independent agent pilot](field/agents/README.md)** · Three fresh agents each completed all three tasks. They used 9, 8 and 7 reads respectively. The same generated Worker passed nine local workflow executions. One session per condition limits conclusions about speed or success.

[Read the experiment](field/README.md) · [Inspect run histories](field/control.json) · [Earlier attribution demo](field/demo.html)

The Markdown index took **77.9% fewer bytes** across three selected paths. Yet a URL-based navigator looking for a Python Worker ended up on a Cloud Run page. Promoting one existing link locally recovered that query. In a separate live test, **3/3 local workflows** completed after a replacement Worker picked up a pending approval.

| Study | What ran | Evidence |
|---|---|---|
| 01 · Discovery | Six public web searches | [First destinations](field/discovery.md) |
| 02 · Developer onboarding | Official pages, 18 deterministic navigation traces and a real Temporal server | [Findings and engineering brief](field/README.md) |
| 03 · Referral to activation | Interactive mock signup and synthetic session replay | [Local demo](field/demo.html) · [Attribution rules](lab/brief.md) |

No paid API calls, real signups or production conversion data. The demo runs locally in a browser and sends no data.

## Earlier studies

[Heading retrieval test](lab/report.md) · [Claim evidence](lab/evidence.json) · [Socure research design](plan.md)

The ten-question heading test is exploratory. Ties follow card order and the citation check uses pre-reviewed cards. In all 120 card permutations, 60 scored 4→7 and 60 scored 2→6. These permutations measure sensitivity to ordering.



Python 3.10+ standard library. Run from the repository root. The first command refreshes only the generated Markdown report. No credentials or network required.

```sh
python3 experiment.py
cat lab/report.md
python3 -m unittest -v
```

Change the candidate headings in [panel.json](lab/panel.json) and rerun to challenge the result. The public search observations are a separate manual snapshot. No vendor affiliation, production deployment, live AI answer measurement or growth claim.

---

## Which identity checks do AI assistants recommend?

An independent answer engine optimization (AEO) pilot for identity verification. Socure is the example company. This is a proposed study with an executable measurement framework. **No live answers have been collected.** No affiliation or endorsement is implied.

[Open the 48-run template](template.csv) · [Review the experiment plan](plan.md) · [Inspect the scoring code](pilot.py)

### The buyer question

A fintech has already verified a customer’s ID. The customer now needs to recover an account. Does an AI assistant explain when a selfie check can help, what prior evidence it needs, and when to escalate?

The [public product catalog](https://www.socure.com/products) is a starting point for verifying product claims. Check current documentation before scoring. Keep product capabilities separate from a buyer’s own risk policy.

### Run a wave

Python 3.10+ with no third-party packages. The script generates a manual review sheet and aggregates completed labels. It makes no API requests.

```sh
python3 pilot.py generate baseline.csv
# Fill in the review fields using the rubric below. Keep row order unchanged.
python3 pilot.py report baseline.csv > baseline.md
python3 pilot.py generate followup.csv --wave followup
python3 -m unittest -v
```

Each wave covers four prompts across ChatGPT, Claude, Gemini and Perplexity, repeated on three days. Run each prompt in a fresh conversation with web search on and the same locale. Record exact model/version when available, date and reviewer. Use only public examples, never real account records. Keep working files private. Tests use synthetic labels only.

### Scoring guide

| Field | Enter 1 when |
|---|---|
| mentioned | The answer explicitly names Socure. |
| supported | It mentions Socure and a cited page actually supports the product claim. Add the URL and a short evidence note. |
| correct | The response distinguishes the applicable workflows and prerequisites in the reviewed reference material, regardless of brand. |

Otherwise score 0. Use `ok` only for reviewed answers, `failed` for unsuccessful runs and `pending` for incomplete reviews. Save response references and settings in notes, and record other providers separately. For disputed claims, get a second review before marking the row complete.

The report separates the branded control from unbranded discovery. Failed and pending rows are visible and excluded from rate denominators. A missing denominator displays a dash. An evidence field check cannot replace a human reading the cited page.

### Turn a finding into an edit

| Observation | Next action | Follow-up measure |
|---|---|---|
| Brand mentioned, citation unsupported | Ask a product specialist to confirm prerequisites and revise the specific passage. | Supported citations per reviewed response |
| Correct source exists but is hard to find | Inspect internal links, headings and indexing. Add a link from the relevant product comparison. | Correct source cited across repeated prompts |
| High visibility, few attributable visits | Inspect referral data and the next action on the landing page. | Tagged visits, demo requests and qualified opportunities separately |

Three repetitions are directional. Do not claim incremental revenue from a change in citations. See the [pilot plan](plan.md) for editorial approval and attribution boundaries.
