# Execution gates and incident response

## Authorization

Use scoped reads and local drafts by default. Require specific approval for each external write or exact batch, including a paused campaign, paid research, content generation using credits, uploads, new schedules, tracking changes, deployments and messages. A general strategy approval grants no publishing or spending authority. Respect provider confirmation requirements. Separate staging and launch.

Present client and account, exact action and payload version, purpose, current and proposed state, cost, currency, total cap, time window, risk, verification and rollback. Reconcile committed funds against total approved exposure. Daily limits alone cannot establish a lifetime cap. Confirm rights, claims, tracking and consent where relevant. Recheck permissions and provider state immediately before writing. Use one writer per surface. Reuse an existing approval only within its unchanged scope and validity. Pause on conflicting state or material changes.

## Check the record

Use `python3 scripts/gate_check.py record.json` when available. Resolve every BLOCK before proceeding. A PASS only checks consistency. Verify real user authorization, identities, permissions and current provider data separately. Never manufacture a field to obtain a pass. If Python is unavailable, apply the same checks manually.

| Scope | Required fields and checks |
| --- | --- |
| Every record | Nonblank `client_id`, `action_id`, `action`, `payload` as a JSON object and `cost` as a plain nonnegative decimal string, for example `"0"` or `"45.50"`. No duplicate fields or nonfinite values. |
| Local draft | `action=draft`. No cost, uploads, delivery, paid tools, media exposure or external changes. |
| Read and all writes | `account_id`, matching `verified_client_id` and `verified_account_id`, true `identity_verified` and `permission_verified`. A `read` must be free and expose no spend. |
| External actions | `stage`, `publish`, `spend`, `change`, `send`, `deploy`, `schedule` or `upload`. Include a nonempty payload, `rollback_plan`, true `state_verified`, `rights_verified`, `compliance_verified`, an explicit boolean `media_spend_exposure` and the approval below. |
| Approval | Match `client_id`, `account_id`, `action_id`, `action`, `media_spend_exposure` and `payload_sha256`. Require `approved=true`, unexpired UTC `expires_at` such as `2027-01-15T12:00:00Z`, and `max_cost` covering the proposed cost. |
| Positive cost | Use the same three-letter currency in the record and approval. Require `committed_budget_checked=true` and sufficient `remaining_budget`. Use plain decimal strings for all money. |
| Media exposure | True for any change that exposes media spend, including delivery and budget edits. Always true for `spend`. Require `tracking_verified=true` and a positive cost equal to maximum incremental exposure over the approved window. |

Version 2 requires both the record and the approval to state `media_spend_exposure` for external actions. For an older record, recover the classification from the original approved scope. If it is ambiguous, keep the draft until clarified. An unchanged, documented approval remains valid within its terms.

Use `python3 scripts/gate_check.py --fingerprint record.json` to bind the exact payload. Include destination-specific IDs, versions, delivery settings, window and exposure details in the payload. Keep the actual approval reference in the private ledger. For a batch, include a manifest of immutable actions and verify every destination and result separately.

## Recovery

Reconcile a timeout or ambiguous result with the provider using the idempotency key or exact object identifiers. If already applied, record it. If definitely unapplied, retry only within the still-valid approval. Escalate unresolved ambiguity. On partial failure preserve successful IDs and stage a corrective action. Roll back only within explicit authority.

Log before and after, timestamps, responses, errors, remaining exposure and recovery steps. On unexpected spend, identity mismatch, consent issues or compromised access, halt further writes and notify the owner. Stop initiating affected scheduled work and request containment if provider changes require approval. Verify any actual suspension at the provider.
