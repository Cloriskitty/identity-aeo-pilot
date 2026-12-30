# Which identity checks do AI assistants recommend?

An independent answer engine optimization (AEO) pilot for identity verification. Socure is the example company. This is a proposed study with an executable measurement framework. **No live answers have been collected.** No affiliation or endorsement is implied.

[Open the 48-run template](template.csv) · [Review the experiment plan](plan.md) · [Inspect the scoring code](pilot.py)

## The buyer question

A fintech has already verified a customer’s ID. The customer now needs to recover an account. Does an AI assistant explain when a selfie check can help, what prior evidence it needs, and when to escalate?

The [public product catalog](https://www.socure.com/products) is a starting point for verifying product claims. Check current documentation before scoring. Keep product capabilities separate from a buyer’s own risk policy.

## Run a wave

Python 3.10+ with no third-party packages. The script generates a manual review sheet and aggregates completed labels. It makes no API requests.

```sh
python3 pilot.py generate baseline.csv
# Fill in the review fields using the rubric below. Keep row order unchanged.
python3 pilot.py report baseline.csv > baseline.md
python3 pilot.py generate followup.csv --wave followup
python3 -m unittest -v
```

Each wave covers four prompts across ChatGPT, Claude, Gemini and Perplexity, repeated on three days. Run each prompt in a fresh conversation with web search on and the same locale. Record exact model/version when available, date and reviewer. Use only public examples, never real account records. Keep working files private. Tests use synthetic labels only.

## Scoring guide

| Field | Enter 1 when |
|---|---|
| mentioned | The answer explicitly names Socure. |
| supported | It mentions Socure and a cited page actually supports the product claim. Add the URL and a short evidence note. |
| correct | The response distinguishes the applicable workflows and prerequisites in the reviewed reference material, regardless of brand. |

Otherwise score 0. Use `ok` only for reviewed answers, `failed` for unsuccessful runs and `pending` for incomplete reviews. Save response references and settings in notes, and record other providers separately. For disputed claims, get a second review before marking the row complete.

The report separates the branded control from unbranded discovery. Failed and pending rows are visible and excluded from rate denominators. A missing denominator displays a dash. An evidence field check cannot replace a human reading the cited page.

## Turn a finding into an edit

| Observation | Next action | Follow-up measure |
|---|---|---|
| Brand mentioned, citation unsupported | Ask a product specialist to confirm prerequisites and revise the specific passage. | Supported citations per reviewed response |
| Correct source exists but is hard to find | Inspect internal links, headings and indexing. Add a link from the relevant product comparison. | Correct source cited across repeated prompts |
| High visibility, few attributable visits | Inspect referral data and the next action on the landing page. | Tagged visits, demo requests and qualified opportunities separately |

Three repetitions are directional. Do not claim incremental revenue from a change in citations. See the [pilot plan](plan.md) for editorial approval and attribution boundaries.
