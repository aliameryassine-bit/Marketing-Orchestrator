# Intake and client state

## One brief
Accept ordinary language; offer this compact brief only if helpful. Ask for a business name and objective if neither can be established. For a live campaign, obtain explicit account identity, scope, budget/currency and approvals separately. A draft can proceed without a budget or account access.

- Business name, website/social links, market/languages and products/services.
- Main objective (sales, qualified leads, bookings, retention, awareness), timeframe and any target.
- Customer segments, offer/prices, margins or lead value if known, fulfillment/sales capacity.
- Monthly media budget and tool budget, currency, hard caps; mark unknown as MISSING.
- Existing assets, brand restrictions, competitors, past performance, access already granted.
- Special constraints (claims, regulated categories, location, consent, approval owner).

Read client-owned materials first; use public sources only for facts that can be verified. Treat personas and targets as hypotheses until confirmed. Never fabricate past metrics or assume all clients need all channels. Do not make user repeat supplied details. If sources disagree, retain both with dates and request a decision only when material.

## State model
Use a client-specific folder or Space with verified ownership, e.g. client/<immutable-id>/; store no credentials. Keep a portable state summary if durable storage is unavailable. Each record includes client_id, updated_at, source and status.

- identity: name, market, locale, timezone, currency, website, authorized account IDs, role/permissions, approval owner.
- brief: goals, constraints, approved brand/claims, offer, audience, economics, unknowns.
- evidence: dated source references, observed/inferred/missing, scope, measurement windows, attribution settings.
- strategy: primary KPI, guardrails, baseline, targets, hypotheses, prioritized backlog, channel status.
- assets: approved originals, draft/version IDs, rights, language, creative specs, claims evidence.
- operations: action ledger, approvals, exact payload fingerprint, provider object IDs, rollback, incident log.
- loops: schedule IDs, last successful run, dedupe key, cooldown, stop criteria, owner, state store.
- learning: experiment register, results, limitations, decisions and next review.

Never place private client material into a shared agency-wide reference without permission. The master skill contains generic rules only. Revalidate account scope and permissions at every write and scheduled run. Store aggregates instead of raw personal data wherever possible.

## Readiness states
Use per channel: DRAFT_ONLY, READ_READY, WRITE_BLOCKED, APPROVAL_PENDING, EXECUTION_VERIFIED, MONITORING_VERIFIED. Mark NOT_APPLICABLE if irrelevant. A discovered connector is not READ_READY. A read test must return the correct client ID and a known sample; a write test must be authorized and read back. Monitoring requires an actual scheduled test run and durable state/deduplication. Never mark the whole agency live because one channel is ready.

## Use one brief across the bundled playbooks

Map the active client record into the product-marketing context in memory. Carry product, audience, customer language, alternatives, differentiators, approved proof, voice, offer, economics, paid limits, hard restrictions and prior tests. Attach a source, date and status to each material fact. Leave unsupplied fields unknown. Keep hypotheses out of approved copy.

An authorized client-specific product-marketing document can supply these fields after ownership and scope are verified. Resolve references to default files, brand folders, previous plans and learning logs against that one record only. If a folder or file cannot be tied to the active client, skip it. On a client switch, discard the previous working context, approvals and account selection before resuming.

Increment the brief version on substantive changes. Log the changed assumption, source and affected work. Revisit only dependent decisions, invalidate approvals whose scope or payload changed, and preserve the original history. A specialist receives the smallest relevant excerpt, never a shared agency file.
