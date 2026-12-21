Cloud / ChatGPT Skill

# Marketing Orchestrator

[![Validate skill](https://github.com/aliameryassine-bit/Marketing-Orchestrator/actions/workflows/validate.yml/badge.svg)](https://github.com/aliameryassine-bit/Marketing-Orchestrator/actions/workflows/validate.yml)

**One client brief. A coordinated marketing workflow. Decisions grounded in evidence.**

Created by [Ali Yassine](https://github.com/aliameryassine-bit).

Marketing Orchestrator is a reusable skill for coordinating marketing work across research, strategy, SEO, generative search visibility, competitor analysis, creative production, paid acquisition, website conversion, customer retention and reporting.

It gives an AI assistant a shared operating process: understand the client, select relevant specialist skills, prepare concrete work, use authorized tools, verify results and carry the learning into the next cycle. Each client keeps a separate brief, evidence record, asset library and action history.

**Current scope:** a documented agent workflow with a Python action-record consistency checker. External accounts, production services and scheduled jobs must be connected and verified in the environment where the skill runs. The repository does not include an advertising API client, a scheduler, a database or preconfigured account access.

[Download skill.zip](https://github.com/aliameryassine-bit/Marketing-Orchestrator/raw/refs/heads/main/skill.zip) · [Get started](docs/getting-started.md) · [Architecture](docs/architecture.md) · [Example brief](docs/example-client-brief.md) · [Validation](docs/validation.md)

## What it coordinates

| Workstream | Intended output | Evidence or access used when available |
| --- | --- | --- |
| Client onboarding and positioning | Normalized brief, audience hypotheses, offer and brand context | Approved client materials and business constraints |
| Competitor reverse engineering | Dated competitor profiles, observable strategy timeline and testable opportunities | Public websites, visible ads, reviews and authorized research data |
| SEO | Technical findings, page priorities, content opportunities and implementation backlog | Search Console, analytics, site inspection and optional research tools |
| GEO / AI search visibility | Page improvements and repeatable samples of brand mentions and citations | Recorded queries, engines, dates, regions and cited URLs |
| Paid acquisition | Campaign plan, creative tests, proposed budgets and reviewable changes | Verified platform data, conversion tracking and sales or CRM records |
| Creative and organic social | Briefs, scripts, copy, content calendars and quality-reviewed media | Approved assets, specialist skills and available production tools |
| Websites and conversion | Landing-page improvements, funnel diagnosis and experiments | Authorized website access, analytics and staging |
| CRM, retention and sales | Lifecycle plans, consent-aware sequence drafts and lead-quality analysis | Authorized CRM data and customer permissions |
| PR and authority | Research, positioning, outreach drafts and coverage analysis | Verified sources and approved claims |
| Measurement and operations | Reconciled reports, experiment records and bounded review loops | Comparable reporting windows, durable state and a verified scheduler |

The assistant chooses workstreams according to the client's bottleneck and resources. A small local business and a large ecommerce business should receive different plans.

## Start with a brief

Download [skill.zip](https://github.com/aliameryassine-bit/Marketing-Orchestrator/raw/refs/heads/main/skill.zip), then load its complete skill folder into a host that supports skills, or provide the files as context using that host's documented mechanism. Keep `SKILL.md`, `references/`, `scripts/` and `agents/` together. Host support and installation interfaces vary.

Then use a prompt like this:

```text
Use Marketing Orchestrator for this client.

Business: [name and website or social links]
Offer and market: [what they sell, where, and to whom]
Objective: [business result and timeframe]
Budget: [amount, currency, and separate media/tool limits if known]
Existing material: [brand assets, results, access and constraints]

Begin with onboarding, research and a prioritized plan.
Use the information already supplied. Mark unknowns clearly.
Prepare concrete drafts and approval packets for external actions.
```

A brief can be incomplete. Research and drafting can begin while account access or commercial details are resolved. See the [complete getting-started guide](docs/getting-started.md) and [fictional client example](docs/example-client-brief.md).

### Expected first output

1. A clear brief separating confirmed facts, hypotheses and missing inputs.
2. Readiness for each relevant channel, with specific access or data gaps.
3. Findings supported by dated evidence.
4. A prioritized 30/60/90-day roadmap and the first concrete drafts.
5. A measurement plan, required approvals and the next useful action.

## How the workflow runs

```mermaid
flowchart TD
    A["Client brief and approved context"] --> B["Research, baseline and strategy"]
    B --> C["Relevant specialist skills"]
    C --> D["Drafts and quality review"]
    D --> E{"External action authorized?"}
    E -->|No| F["Reviewable proposal and specific blocker"]
    F --> E
    E -->|Yes| G["Execute through a verified connector"]
    G --> H["Read back, measure and record"]
    H --> B
```

The loop represents a repeatable operating process. A written schedule does not create a background service. Recurring work needs a real scheduler, persistent state, suitable permissions and a successful test run.

Each active revision cycle has explicit stopping conditions: acceptance checks pass, evidence is exhausted, no material improvement remains, an access or approval requirement blocks progress, or three revision passes have been used. See [loops and reporting](references/loops-reporting.md).

## Skills, connectors and responsibilities

| Component | Responsibility | Included here? |
| --- | --- | --- |
| Marketing Orchestrator | Sequence work, maintain context, route tasks and verify outcomes | Yes |
| Client workspace | Store approved brand guidance, evidence and work history | Structure defined; storage supplied by the host |
| Specialist marketing skills | Supply methods for the current marketing problem | Referenced; discovered separately |
| Data and execution connectors | Read authorized data and carry out supported actions | No |
| Creative production tools | Generate or edit assets where available and authorized | No |
| Scheduler and state store | Run recurring reviews and preserve deduplication state | No |

The [routing guide](references/routing.md) contains optional examples such as Search Console, GA4, research providers, advertising connectors and creative tools. These names do not imply that a connection is installed, that an account is accessible or that every provider supports every workflow.

Corey Haines' marketing skills can serve as external specialist playbooks. They are separate from this orchestrator and are not bundled in the package. Meta Muse, if available for the relevant account, can contribute a review. Direct communication between Muse and this skill has not been verified. A single authorized writer remains responsible for each advertising account.

## Execution and measurement principles

- **Carry valid authorization forward.** Reuse an explicit approval for the unchanged action or exact batch within its scope and validity. A revised payload, destination or spending exposure needs a new review. A strategy approval alone does not authorize an unspecified launch.
- **Verify the client and account.** Keep client data separate and recheck the destination before writes and scheduled runs.
- **Prepare before asking.** Present the actual proposed change, cost, destination, verification and rollback plan so the owner can make a concrete decision.
- **Measure business outcomes.** Define the primary result, reconcile sources, use matching reporting windows and distinguish attributed revenue from profit.
- **Keep uncertainty visible.** Competitor traffic estimates, inferred strategies and sampled AI answers remain labeled as such. Missing metrics remain missing.
- **Verify completion.** A prepared plan, successful draft or connector listing does not prove that a live action occurred.

These are instructions for an assistant and operator to follow. The included checker assists with record consistency; it does not enforce provider permissions or independently authenticate an approval.

## Run the local checks

The checker and tests use the Python standard library. Run from the repository root:

```bash
python3 scripts/test_gate_check.py
python3 tools/verify_package.py
```

The second command verifies that all 12 files in the download match the repository source and checks local documentation links. It requires Python 3.9 or later. These checks also run in GitHub Actions on changes to `main` and on pull requests.

To inspect an action record that you have prepared:

```bash
python3 scripts/gate_check.py path/to/action-record.json
```

The command returns `PASS` or `BLOCK` with specific consistency errors. `PASS` is not a permission grant and does not execute the action. Record fields and their meaning are documented in [execution gates](references/execution-gates.md).

The supplied suite contains 13 test methods, including 21 failure-condition subcases in its grouped test. Those checks cover the helper's behavior. SEO audits, campaign launches, account isolation at a provider and recurring delivery still need their own real-world validation. See [validation and test scope](docs/validation.md).

## Repository guide

| Path | Purpose |
| --- | --- |
| [SKILL.md](SKILL.md) | Agent entry point and operating workflow |
| [skill.zip](skill.zip) | Complete original skill package |
| [agents/openai.yaml](agents/openai.yaml) | Skill display metadata |
| [references/](references/) | Intake, routing, measurement, execution, quality, templates and recurring work |
| [scripts/gate_check.py](scripts/gate_check.py) | Local consistency check for proposed action records |
| [scripts/test_gate_check.py](scripts/test_gate_check.py) | Automated checks for the helper |
| [tools/verify_package.py](tools/verify_package.py) | Release/source consistency and local documentation link checks |
| [docs/](docs/) | Human-facing setup, design, example and validation guides |

## Readiness and limitations

The operating design is ready to adapt to a client. Live execution readiness is assessed separately for each channel.

The first pilot should verify correct account access, reconcile a known reporting period, test tracking where applicable, review one bounded change and confirm the result. Add scheduled reviews after confirming state persistence and error handling. The [pilot checklist](references/scenario-checks.md) defines those checks.

Campaign results, rankings and AI citations are not guaranteed. Paid services and media generation may require separate subscriptions or credits. Provider capabilities, geography, account permissions and host support must be checked when used.

## Project information

- [Contributing](CONTRIBUTING.md)
- [Changelog](CHANGELOG.md)
- [Third-party references and usage rights](THIRD_PARTY_NOTICES.md)

Maintained by **Ali Yassine**. See [usage rights and third-party acknowledgments](THIRD_PARTY_NOTICES.md) before reuse. This project is not affiliated with or endorsed by the named providers.
