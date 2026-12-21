# Architecture and operating model

## One coordinator, several specialist workstreams

The orchestrator owns the sequence of work and the shared decision record. Specialist skills contribute methods. Connectors expose specific data and actions. The account owner provides business objectives and action authorization.

| Layer | Responsibility | Boundary |
| --- | --- | --- |
| Client context | Approved brief, brand rules, goals, economics and account identity | Private and client-specific |
| Orchestrator | Priorities, task routing, dependencies, readiness and verification | One coordinator for the current engagement |
| Specialist methods | Research, SEO/GEO, paid media, creative, CRO, lifecycle and measurement | Load only what the task needs |
| Execution tools | Supported reads and authorized writes | Capability and destination verified before use |
| Durable state | Evidence, assets, actions, approvals, experiments and loop history | Supplied by an authorized external store |
| Recurring execution | Triggering, retries, deduplication and delivery | Supplied by a tested scheduler |

The repository defines the contracts between these layers. It does not implement a hosted multi-agent service or a platform-independent permissions system.

## One entry point and 53 methods

The [catalog](../references/playbooks.md) maps each decision to a playbook and a concrete deliverable. The [routing table](../references/routing.md) is also the source for the local reader's conditional sequences. The model chooses the decision from the brief. The reader resolves explicit identifiers and checks the files it reads. It neither sends the brief elsewhere nor dispatches agents.

The repository keeps the pinned methods in [corey.zip](../references/corey.zip) with a separate [manifest](../references/corey-manifest.json). The release builder expands them into `references/corey/<id>/`, rewrites the catalog to use local links and ships a single SKILL.md. Supporting references stay next to their method. The installation can be used without a network or a separate method registry. Research requiring fresh facts still needs a suitable source.

Default paths mentioned in the original playbooks map to the active client record. A single client brief replaces repeated specialist intake. Each handoff carries an output, evidence, uncertainty and next decision. Authorization remains with the account owner. A playbook cannot activate a connection, publish work, schedule a task or grant a budget.

## Separate client state

The [intake and state reference](../references/intake-state.md) defines identity, brief, evidence, strategy, assets, operations, loops and learning records. Every record should carry the client ID, update time, source and status.

A shared agency process can be reused across engagements. Client assets, accounts, audience data, commercial information and permissions remain scoped to that client. The skill describes the required isolation; the selected storage and execution tools must enforce it in practice.

When persistent storage is unavailable, the assistant provides a portable state snapshot and reports that persistence is unverified. It does not claim that chat history is a complete audit trail.

## Evidence moves between workstreams

Competitive intelligence can identify an offer pattern worth testing. Customer research can explain which objections the test should address. SEO and GEO can use the same content backlog. Paid-media results can influence creative priorities, while CRM outcomes help determine whether apparently cheap leads are valuable.

Shared evidence should include its source, date, scope and confidence. The workflow keeps observations separate from interpretations and proposed actions. It avoids turning a competitor's visible ad into a claim about their private sales or profitability.

## Readiness is evaluated per channel

A verified read from an advertising account establishes only that read capability for that account. It does not establish access to a website, prove conversion accuracy, authorize a campaign launch or activate a recurring review.

The [quality and rollout reference](../references/quality-rollout.md) distinguishes design readiness, client readiness, execution readiness, verified live actions and verified monitoring. The assistant should retain those distinctions in its report.

## One writer for each external account

The workflow assigns one authorized writer to each account or surface. Other assistants or reviewers can provide evidence and recommendations. Before writing, the coordinator re-reads current state to detect intervening changes.

Meta Muse is an optional reviewer if the account and interface support that role. This repository does not verify its availability or provide a direct connection to it. When no automated interface is verified, a sanitized review packet can be exchanged manually or the review step can be omitted.

## Approval records and the checker

The assistant prepares the exact action or batch, destination, version, cost envelope and verification plan. A valid approval can be reused for that unchanged scope. Changed payloads or spend exposure require a new decision.

`scripts/gate_check.py` checks whether a JSON record is internally consistent with those expectations. Its inputs are supplied by the caller. It cannot prove that the claimed verification happened, that a human approved the action or that the provider will accept it. Authorization and provider permissions must be checked independently.

## Bounded improvement

Continue while a concrete improvement can be verified within scope. End when checks pass, evidence runs out, an agreed limit is reached, the same failure repeats without new evidence, or access or approval blocks the affected action. The result records unresolved gaps and the next useful action.

Recurring reviews use a separate loop contract: cadence, action condition, purpose, skills, body, self-check, persistent state, stop behavior and output. A scheduler and successful test run are prerequisites for claiming that the loop is active.
