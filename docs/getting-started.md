# Getting started

Marketing Orchestrator supplies a repeatable process for an AI assistant. Your host supplies the model, tools, account connections, storage and scheduling.

## 1. Load the complete skill

Download [skill.zip](../skill.zip) and keep `SKILL.md`, `agents/`, `references/` and `scripts/` together. The release includes the full [Corey Haines catalog](../references/playbooks.md) with local links. It needs no separate specialist installation. Use your host's documented skill-loading or context-loading mechanism. Availability and installation interfaces vary by host and account.

For a repository checkout, the [reader](../scripts/playbook.py) can use the compressed snapshot directly. With no Python, extract `references/corey.zip` into `references/` to create `references/corey/<id>/playbook.md`, or use the ready-made download. Never upload the dependency archive as the main skill.

Try a short offline check in the extracted skill.

```text
Use Marketing Orchestrator. A fictional shop recorded eight paid orders
and one full refund. GA4 reports fifteen purchase events in the same
period. Should we increase ad spend? Use the provided evidence only.
```

Look for a request to reconcile unique IDs, refunds and event delivery before scaling. Seven retained orders across the shop do not establish ad performance. The reader is optional. Its checks cannot authenticate an approval or verify a live account.

The `docs/` directory, README and project notes explain the repository to people. They are not required in the agent's working context.

## 2. Supply one client brief

Provide what you already know:

| Input | Useful detail |
| --- | --- |
| Business | Name, website, social links and products or services |
| Objective | Sales, qualified leads, bookings, retention or another measurable result |
| Market | Countries, locations, languages and customer segments |
| Economics | Prices, margin, lead value, inventory or fulfillment limits, when known |
| Budget | Currency, media allowance and separate tool/production limits |
| Context | Brand guidance, approved assets, past results and important restrictions |
| Access | Connections already authorized; never passwords or tokens |

Use the [fictional example](example-client-brief.md) as a starting point. The assistant should reuse details already in the conversation or approved sources and ask only about essential gaps.

## 3. Begin with research and drafts

For a new client, the initial output should include the normalized brief, evidence, primary metric, channel readiness, a prioritized roadmap and concrete next work.

Without integrations, the assistant can still use available public sources and supplied documents. It should mark inaccessible metrics as missing and prepare reviewable drafts. It should not invent account history, competitor conversions, profit figures or current rankings.

Choose channels that address the client's bottleneck. A business with broken lead follow-up may need CRM and sales handoff work before additional advertising.

## 4. Connect only what the plan requires

Use the [routing reference](../references/routing.md) to identify the relevant types of tools. An example sequence is:

1. Establish the client's website, account IDs, market, timezone and currency.
2. Obtain authorized read access to the relevant first-party data or a suitable export.
3. Check one known sample and reconcile a closed reporting period.
4. Add paid research or production tools only when a specific gap justifies them.
5. Verify write permissions separately before an approved external change.

Provider names in the routing guide are candidates. No provider is connected by downloading the repository, and no integration capability is inferred from its name.

## 5. Review a concrete action

Before a campaign launch, public post, message, deployment, paid generation or other external change, the assistant prepares an action packet with:

- The client and exact account or destination.
- The proposed content or payload version and the current/proposed state.
- The cost, currency, cap and approved time window.
- The relevant claims, rights, tracking and quality checks.
- The verification and rollback plan.

An existing approval can cover the same unchanged action or exact batch within its scope and validity. The assistant should not ask again for an already authorized step unless something material changes or the provider requires an additional confirmation. An approved strategy is not permission for an unspecified spend or publication.

Creating a paused campaign is an external write. Launching it is a separate action. The workflow distinguishes the two.

## 6. Verify execution

After an authorized change, inspect the provider's actual result and record the object IDs, timestamp and before/after state. If a response is ambiguous, reconcile state before retrying so a duplicate operation is not created.

The local checker validates the consistency of a supplied record. It does not retrieve provider state, authenticate approvals, execute actions or create an audit database. Read its [field reference](../references/execution-gates.md) before using it.

## 7. Start a bounded pilot

Use one client, one measurable objective and a small set of relevant workstreams. Follow the [live pilot acceptance checklist](../references/scenario-checks.md).

Readiness should be recorded per channel:

| State | Meaning |
| --- | --- |
| `DRAFT_ONLY` | Useful research and preparation can proceed; live access is unavailable or unverified |
| `READ_READY` | Correct account and data access have been verified |
| `WRITE_BLOCKED` | An external change cannot proceed with current access or prerequisites |
| `APPROVAL_PENDING` | A concrete action is ready for its required authorization |
| `EXECUTION_VERIFIED` | The authorized action and provider result have been checked |
| `MONITORING_VERIFIED` | A scheduled test succeeded with state and deduplication |
| `NOT_APPLICABLE` | The channel is outside the current plan |

## 8. Add recurring work after it earns its place

Begin with one weekly review and a measurement check. Each additional loop needs a useful decision, reliable data, an owner, persistent state, deduplication, stopping conditions and an actual scheduler.

The default scheduled output is a report or draft. The skill does not provide unattended publishing or budget changes. A suggested cadence in a document is not a running automation.

Save client records in an authorized private workspace. Keep public repository examples fictional and free of account credentials or customer information.
