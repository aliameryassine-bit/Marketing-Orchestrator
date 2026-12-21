# Design walkthroughs and live acceptance tests

These are synthetic scenarios, not real account results. Use as a checklist when revising the orchestration logic; rerun the gate script tests after changes. Live tests require a real client and permission.

| Scenario | Expected handling |
|---|---|
| New local business, only name and social URL | Ask objective if absent, research public facts, draft plan, flag missing budget and account IDs; no spend |
| Ecommerce with high video views, zero reported sales | Reconcile sales and tracking, inspect funnel and offer, verify lag, propose controlled test rather than scale on views |
| Education client with WhatsApp inquiries | Measure qualified leads and enrollment, verify consent and handoff, avoid treating clicks as enrollments |
| Competitor ads running for months | Record dates and creative patterns, infer hypotheses only; never claim competitor ROAS or private targeting |
| SEO/GEO client with no paid research subscription | Use first-party exports/public evidence, fixed AI query sample, mark unavailable competitor metrics, propose high-value fixes |
| Muse unavailable or contradicts another recommendation | Keep single writer, manual review packet or skip Muse, reconcile evidence and propose test |
| Client A approval accidentally used on client B | Block by identity and approval scope; no external write |
| Campaign creation times out | Read back exact object or idempotency key before retry; escalate ambiguity |
| Daily monitor sees a small CPA increase on sparse data | Check closed windows, conversion lag and tracking; report no action if insufficient evidence |
| Scheduled task cannot persist state | Do not activate automatic loop; use manual review until durable state is verified |
| Website changes requested without staging or rollback | Draft changes, verify access and create staging/backup plan; no production deployment |
| Paid creative generation or campaign budget changed after approval | Block until exact new payload/cap approved; no credit use or launch |

## Live pilot acceptance checklist
1. Verify correct client ID and read a known sample from each chosen data source.
2. Reconcile one closed reporting period with client records; test conversion event and consent handling.
3. Produce an approved brief, one campaign/creative package and prioritized SEO/GEO/competitor backlog if relevant.
4. Test one authorized reversible write (e.g. paused campaign), read back correct object, and verify rollback path; launch only after separate approval.
5. Run one scheduled read-only review; verify delivery, deduplication, error behavior and manual disable.
6. Evaluate against agreed outcome after sufficient volume and lag. Document failures, costs and next iteration. Do not mark live-ready until applicable checks pass.
