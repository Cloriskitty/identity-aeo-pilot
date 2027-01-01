# Can a developer find the right next step?

Offline retrieval • Temporal documentation sample • 01 Jan 2027 UTC

![Correct decisions by stage](stages.svg)

Only two CLI headings change. The answer text and source links stay fixed.

| Measure | Original headings | Revised headings |
|---|---:|---:|
| Unbranded discovery mentions | 2/3 | 2/3 |
| Supported citations / answers returned | 5/5 | 8/8 |
| Correct decisions / prompts | 4/10 | 7/10 |

✓ matches target · × misses target · — abstains. Click a claim to inspect its source.

| Stage | Question | Target | Before | After |
|---|---|---|---|---|
| Discover | Which platform can resume execution after crashes? | resume | ✓ [resume](https://docs.temporal.io/) | ✓ [resume](https://docs.temporal.io/) |
| Discover | Who provides managed workflow hosting? | hosting | × — | × — |
| Discover | Which platform supports retries? | abstain | × [resume](https://docs.temporal.io/) | × [resume](https://docs.temporal.io/) |
| Evaluate | How do I start a local server? | local | ✓ [local](https://docs.temporal.io/cli/command-reference/server) | ✓ [local](https://docs.temporal.io/cli/command-reference/server) |
| Evaluate | Is the development server for production? | local | × — | ✓ [local](https://docs.temporal.io/cli/command-reference/server) |
| Evaluate | Where is the local Web UI? | ui | × — | ✓ [ui](https://docs.temporal.io/cli/command-reference/server) |
| Evaluate | What is the default dashboard port? | ui | × — | ✓ [ui](https://docs.temporal.io/cli/command-reference/server) |
| Evaluate | Temporal start-dev | local | ✓ [local](https://docs.temporal.io/cli/command-reference/server) | ✓ [local](https://docs.temporal.io/cli/command-reference/server) |
| Intent | How to sign up for Temporal Cloud? | signup | ✓ [signup](https://docs.temporal.io/cloud/get-started) | ✓ [signup](https://docs.temporal.io/cloud/get-started) |
| Intent | Can I register through AWS Marketplace? | signup | × — | × — |

## Answer key and evidence

- **resume** · [Temporal Platform Documentation](https://docs.temporal.io/) — Temporal resumes execution after crashes or network failures.
- **hosting** · [Deploy your Workflows](https://docs.temporal.io/) — Run the service yourself or use Temporal Cloud for managed hosting.
- **signup** · [Sign up for Temporal Cloud](https://docs.temporal.io/cloud/get-started) — Register directly with Temporal or subscribe via AWS or Google Cloud Marketplace and finish registration with Temporal.
- **local** · [start-dev](https://docs.temporal.io/cli/command-reference/server) — For local development run temporal server start-dev. Never use this development server in production.
- **ui** · [start-dev](https://docs.temporal.io/cli/command-reference/server) — With default settings the Temporal Web UI is at http://localhost:8233.

## Synthetic AI referrals only

**3** visit → **2** evaluate → **2** intent → **1** complete

Mock completion per referred session: 1/3

No production traffic, account creation or live assistant answers. [Method, search observations and engineering brief](brief.md)
