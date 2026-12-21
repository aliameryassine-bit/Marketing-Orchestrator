Cloud / ChatGPT Skill

# Marketing Orchestrator

[![Validate skill](https://github.com/aliameryassine-bit/Marketing-Orchestrator/actions/workflows/validate.yml/badge.svg)](https://github.com/aliameryassine-bit/Marketing-Orchestrator/actions/workflows/validate.yml)

**Turn one client brief into a marketing decision, a usable draft and a way to measure the result.**

Created by [Ali Yassine](https://github.com/aliameryassine-bit). Version 2 includes all **53 marketing playbooks** from [Corey Haines’s Marketing Skills](https://github.com/coreyhaines31/marketingskills/tree/90606af73c0848bc7d86e011a2e305c83961e0b3/skills) at the pinned revision. The assistant reads the relevant methods on demand. One client record carries the positioning, evidence, budget and approvals across the work.

[**Download skill.zip**](https://github.com/aliameryassine-bit/Marketing-Orchestrator/raw/refs/heads/main/skill.zip) · [Getting started](docs/getting-started.md) · [Browse 53 playbooks](references/playbooks.md) · [Example brief](docs/example-client-brief.md) · [Validation](docs/validation.md)

## Start with one brief

Load the complete [skill.zip](skill.zip) in a host that supports skill folders, or extract it and provide the folder as context. Keep the directory structure intact. The download has one entry point and includes the methods, references, templates and local checks. There is no separate Corey Haines installation. You can use the Markdown workflow without Python.

```text
Use Marketing Orchestrator for this client.

Business and market:
Offer, audience and languages:
Business outcome and deadline:
Capacity, margins and budget if known:
Website, existing assets, evidence and restrictions:

Use the facts already provided. Identify the biggest bottleneck.
Give me the first usable draft, how to measure it and what needs approval.
```

A short, informal brief works too. For a new engagement, expect a normalized brief, unknowns, readiness by channel, a prioritized plan, the first asset and a proposed measurement window. For a single decision, the assistant can go straight to the relevant work.

## How it handles a decision

> Our Reel got 54,000 views. Meta shows no purchases, GA4 shows 15 purchase events and our shop recorded 8 paid orders with one full refund. Should we double the budget?

**Hold the increase.** Seven orders remained across the shop. The number attributable to the Reel is unknown. Match unique order IDs to analytics events, check duplicates and refunds, then inspect Meta event delivery and attribution delay. If measurement is sound, investigate where buyers leave the funnel. Decide whether to test creative, change the offer or fix checkout based on that evidence.

This fictional example illustrates the `views-no-sales` workflow. The assistant can finish at a measurement decision without generating an entire campaign.

| Client request | First methods | Useful output |
| --- | --- | --- |
| Onboard a new client | Product marketing, analytics, marketing plan | Positioning, constraints, a 30/60/90-day plan and first deliverable |
| Explain a competitor’s growth | Competitor profiling, reverse engineering | Dated timeline, rival explanations and a test the client can run |
| Improve SEO and AI visibility | SEO audit, AI SEO, content strategy | Page backlog, technical fixes and a repeatable citation sample |
| Turn WhatsApp leads into enrollments | Revenue operations, conversion tracking, messaging | Qualified conversations, handoff, paid-seat reconciliation and a reply draft |
| Launch a paid pilot | Conversion tracking, ads, ad creative | Readiness gaps, creative variants, economics and an approval packet |
| Improve a landing page | Conversion optimization, copywriting, editing | Revised section, verified proof and a measurement plan |
| Review growth weekly | Analytics, marketing loops | Closed-window results, next decision and stopping rules |

The [routing guide](references/routing.md) defines 13 common sequences. The [full catalog](references/playbooks.md) covers individual work including pricing, lifecycle, retention, partner campaigns, PR, sales enablement, app stores, image and video.

## What runs locally

```mermaid
flowchart TD
    A["Client brief and permissions"] --> B["Choose the decision"]
    B --> C["Read a bundled playbook"]
    C --> D["Draft and check evidence"]
    D --> E{"Material issue?"}
    E -->|Yes, fixable| C
    E -->|No| F{"External action?"}
    F -->|No| G["Deliver the draft"]
    F -->|Yes| H{"Exact scope approved?"}
    H -->|No| I["Prepare approval packet"]
    H -->|Yes| J["Verify account, execute and read back"]
    J --> K["Measure and record learning"]
```

- **Included** — One coordinator, 53 methods, 305 references, 63 assets and templates, three offline specialist utilities, a playbook reader and an action-record checker.
- **Provided by the host** — Model, account connections, access to fresh evidence, creative production services, private storage and scheduling. A named provider does not imply access. Meta Muse is an optional reviewer when a suitable interface exists.
- **Controlled by the owner** — Approved claims, permissions, spending limits and external changes. Even a paused campaign requires write approval. The checker cannot authenticate the owner or execute a campaign.

The revision loop checks evidence, business constraints, safety and usefulness, then fixes the highest-impact defect. It stops when the work passes, a dependency blocks progress, a limit is reached or further passes add no evidence. Recurring work needs its own authorized scheduler, persistent state and a verified test run.

## Inspect the package

The following commands work from the repository root with Python 3.9 or later and the standard library. The reader also works inside the extracted skill.

```bash
python3 scripts/playbook.py --list
python3 scripts/playbook.py --route views-no-sales
python3 scripts/playbook.py --files ads
python3 scripts/playbook.py ads references/audit-guardrails.md
python3 scripts/playbook.py --check
```

Each step returned by `--route` includes a command to read that playbook. In a checkout, the reader opens [corey.zip](references/corey.zip) directly. In the download, the catalog and reader point to individual local files. Run `--check` inside the extracted folder to verify the playbooks, routing instructions and supporting files against the packaged manifest.

## Verify or rebuild

```bash
python3 scripts/test_gate_check.py
python3 tools/verify_package.py
```

These checks also run in GitHub Actions. They exercise the approval rules, packaged reader, routing, file integrity and Markdown links. Run `python3 tools/build_package.py` to rebuild from reviewed source. See [validation and updates](docs/validation.md) for reproduction and limitations.

**Upgrading from v1** — External action records now require the same boolean `media_spend_exposure` in the record and its approval. Recover it from the documented scope of an existing authorization. See the [execution gates](references/execution-gates.md) before checking a record with `python3 scripts/gate_check.py record.json`.

## Project guide

| Path | Purpose |
| --- | --- |
| [SKILL.md](SKILL.md) | Entry point, decision process and output contract |
| [Architecture](docs/architecture.md) | Client isolation, evidence, approval and execution model |
| [References](references/) | Intake, templates, quality checks, routing, reporting and pilot scenarios |
| [Reader](scripts/playbook.py) | Offline playbook and resource lookup |
| [Record checker](scripts/gate_check.py) | Local validation of a proposed action |
| [Package tools](tools/) | Source import, build and release checks |

Marketing Orchestrator coordinates work. Actual results, rankings, revenue, account isolation and automation require validation in the client’s environment. Start with the [pilot checklist](references/scenario-checks.md).

[Changelog](CHANGELOG.md) · [Contributing](CONTRIBUTING.md) · [Usage rights and third-party acknowledgments](THIRD_PARTY_NOTICES.md)
