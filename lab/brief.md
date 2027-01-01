# Developer onboarding | decision memo

**Pilot the CLI change in staging.** All three recovered answers concern evaluation. Discovery mentions stayed at 2/3 and the AWS question still failed. There is no evidence here that the edit drives signups.

## What appeared in public search

01 Jan 2027 UTC, Codex web search, one independent request per query, first result only, default location and language settings, no domain filter. Repeat the exact strings below to collect a new snapshot. Rankings can change.

| Exact query | First destination observed |
|---|---|
| Which open source platform resumes workflows after crashes? | [Conductor on GitHub](https://github.com/conductor-oss/conductor) |
| Which service hosts durable execution for developers? | [Temporal product](https://temporal.io/product) |
| Temporal start local server CLI | [CLI basics](https://docs.temporal.io/cli/common-operations) |
| Temporal Cloud sign up options | [Cloud setup](https://docs.temporal.io/cloud/get-started) |

Temporal owned 1/2 first destinations on category questions and 2/2 on branded checks. These four observations describe web retrieval only. They do not measure recommendations or market share.

## What the offline test measures

[Inputs](panel.json) pair public headings with short English paraphrases. Two answers share the original start-dev heading. A simple agent counts unique overlapping heading words after stopword removal, breaks ties in file order and abstains at zero. Its entire answer is the winning passage plus its link. Both arms use identical inputs except the two proposed headings. No full-site index or competitors enter this test.

- **Visibility** counts a Temporal mention on discovery prompts, even when irrelevant.
- **Support** checks the returned claim and text against the fixed cards and the source against a [manual evidence ledger](evidence.json). Review each excerpt in the linked page before changing a card. The program cannot judge new prose or detect changes online.
- **Accuracy** requires the target claim ID. Only the retries question requires abstention because this sample lacks a retries passage. This says nothing about product support for retries.

The prompts and edits were designed together. Shared vocabulary can inflate the gain. The test isolates heading sensitivity and cannot predict live LLM behavior. [Inspect every result](report.md).

## Engineering request • separate commands from inspection

**Owner:** Docs engineering with developer relations review. In a preview build, keep the existing start-dev anchor and command example. Add a linked UI subsection. Use the two headings in the input file, keep the production warning adjacent to the command and expose both sections in the rendered table of contents. Preserve canonical URLs and verify fragments in fetched HTML.

**Acceptance:** Both UI questions must return localhost port 8233. The production question must warn against deployment. Preserve both passing CLI prompts and the direct signup route. Block release on an unsafe recommendation or broken anchor. Revert the heading patch if a previously passing route fails.

**Next test:** Have DevRel supply unseen paraphrases before indexing both previews. Randomize presentation order and blind reviewers to variant. Require more correct answers with no loss of citation support or new failures on controls. Separately test a Marketplace subheading on the Cloud page. Growth should rerun branded and category prompts weekly across assistants, logging version, answer, URL and reviewer. Investigate source changes before crediting a content edit.

## Attribution handoff • simulated only

[Replay input](events.json) contains ordered arrays of session ID, event and optional first landing referrer. Count exact chatgpt.com and www.perplexity.ai hosts. Unknown referrers stay outside the attributed cohort. Each session advances once per ordered step. A repeated click in s1 and an unattributed completion in s4 test overcounting.

For a live pilot, Web Analytics would record landing, quickstart interaction and signup CTA click. Product would confirm account creation server-side using a consented session join. Send deduplicated completions to GTM operations keyed by signup ID. Reconcile with backend counts before reporting. Report missing attribution separately and never treat a crawler request as a buyer. The replay has no connection to the prompt panel or a CRM.
