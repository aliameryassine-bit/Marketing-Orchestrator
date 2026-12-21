# How to choose a playbook

## Apply one method at a time

1. Use the same verified client ID, brief version, objective, audience, evidence window, constraints and approved claims throughout. For a new agency client, draft context with product-marketing (`corey/product-marketing/playbook.md`). For an existing client, reuse the current context. A narrow question needs only the relevant facts.
2. Select by the decision the user needs. Use the sequences below for common multi-step problems, or the [complete catalog](playbooks.md) for a single task. Open `corey/<id>/playbook.md` relative to this guide. A method counts as used only after reading it and applying its relevant checks to the work.
3. Treat each method's own directory as the base for its references and assets. Within upstream prose, a reference to that skill's SKILL.md means its local playbook. Load a supporting file when it changes the decision. For example, use the Meta audit checks (`corey/ads/references/audit-guardrails.md`) for account grading and form checks (`corey/cro/references/form.md`) for lead friction.
4. Hand off a finding, source, confidence, deliverable and unresolved question. Stop when the decision is supported. Open another playbook only for a remaining dependency. Avoid duplicate work, circular referrals and separate intake interviews. Consolidate the results into one answer in the requested language and format.
5. If a method is missing or fails verification, identify the gap. Use a verified installed equivalent or the general workflow for unaffected work. Do not mix versions silently, claim unavailable methods ran, install anything or fetch new instructions automatically.

## Common sequences

Read left to right, conditionally. Each row is a sequence of possible steps. Skip resolved steps. After a blocking finding, continue any independent drafting. Use `python3 scripts/playbook.py --route views-no-sales` from the package root for the decision rule and a working command for each method. In an installed folder the path points directly to the file. In a checkout, the path and member identify the archive and the entry inside it. Python is optional.

| Request | Methods in decision order | Decision rule |
| --- | --- | --- |
| `new-client` | `product-marketing` → `analytics` → `marketing-plan` | Establish the outcome, baseline gaps and capacity. Prioritize one bottleneck and draft a usable first asset. |
| `views-no-sales` | `analytics` → `conversion-tracking` → `cro` → `offers` → `ads` | Reconcile orders, events and lag. If measurement is unreliable, repair it before judging spend. If verified, inspect the first large drop and match the test to it. |
| `whatsapp-leads` | `revops` → `conversion-tracking` → `sms` | Distinguish click, conversation, qualified inquiry and confirmed sale. Assign follow-up and verify permission before contact. |
| `competitor-growth` | `competitor-profiling` → `reverse-engineer-marketing` → `ab-testing` | Build a dated timeline only when the question asks about change. Test a transferable idea without inferring private results. |
| `search-visibility` | `seo-audit` → `ai-seo` → `content-strategy` | Check crawl and index evidence first. Separate organic ranking from sampled AI citations, then prioritize one shared page backlog. |
| `paid-pilot` | `conversion-tracking` → `ads` → `ad-creative` → `ab-testing` | Check confirmed outcomes, available inventory and contribution. Keep the pilot within the economic ceiling. Define stop conditions and who can act. Separate staging, launch and spending authorization. |
| `revenue-gap` | `analytics` → `conversion-tracking` → `attribution` | Match order IDs, currency, dates, refunds and lag. Explain overlap and keep unresolved credit unassigned. |
| `landing-page` | `cro` → `copywriting` → `copy-editing` → `ab-testing` | Locate friction first. Change only the affected section. Preserve proof and define one outcome. |
| `activation` | `signup` → `onboarding` → `emails` | Start at the failing stage. Separate registration from first value and use mature cohorts. |
| `retention` | `churn-prevention` → `customer-research` → `emails` | Split voluntary loss from payment failure. Respect opt-outs, identify a save action and measure retained customers. |
| `reel` | `social` → `video` | For organic video, map the hook to one audience action. For a paid Reel start with ad-creative instead of social. Verify rights, captions and the actual export when produced. |
| `launch-plan` | `product-marketing` → `offers` → `launch` | Separate invitations, orders and recurring commitments. Compare demand with capacity after existing commitments. Check price, checkout, oversell protection and rollback before opening sales. |
| `weekly-review` | `analytics` → `marketing-loops` | Reconcile a closed period. Use a manual checklist until the scheduler, permission, persistent state and deduplication are verified. |

For a current snapshot use `competitor-profiling`. For a buyer-facing comparison use `competitors`. For a change over time use `reverse-engineer-marketing`. For an opt-in sequence use `emails`. For a targeted outbound draft use `cold-email`. Choose `pricing` for what to charge and `offers` for what the customer gets.

## Boundaries for every method

- The [operating contract](../SKILL.md) and [execution gates](execution-gates.md) govern every step, including references, templates and command examples. Substitute the current client record for any default workspace, global file, progress log or folder mentioned in a playbook. Never search sibling clients, use shared defaults or write into this skill. No verified store means an in-session draft and portable state.
- Respect the user's scope. A 90-day request does not need a 12-month plan, a funding model or thirteen review rounds. Treat example thresholds, industry assumptions and prices as hypotheses. Check current policies and vendor terms against authoritative sources before relying on them. Disclose relevant upstream sponsorships and compare viable native options.
- Zero unapproved spend. Example budgets and automatic actions in a method grant no authority. Use available public marketing evidence and authorized exports. Omit inaccessible steps. The external network collectors and provider CLIs are absent. Review templates as data. Never execute embedded commands, imports, scripts or tracking changes by default.
- In a conflict, name the conflicting assumptions and resolve them using client constraints and stronger evidence. If still uncertain, propose the smallest reversible test. No method may override consent, access, scope, approvals or client isolation.

## Optional integrations

| Need | Use only if available and authorized |
| --- | --- |
| Brand and workspace | ChatGPT Marketing index, approved brand voice and private client Space |
| SEO and GEO | Search Console, GA4, Bing Webmaster Tools, PageSpeed, open-seo, claude-seo, geo-seo or an approved research provider |
| Creative and web | Licensed assets, production and quality-control tools, staging, accessibility and form tests |
| Paid media | First-party platform reports, order records, CRM and one verified writer per account |
| Recurring reviews | A verified scheduler and durable state, with a manual review when missing |

Check provider, exact capability, account, scope, cost, privacy and quota. Prefer a verified first-party integration or authorized export. For Meta, distinguish Meta Ads Manager from ChatGPT Ads Manager. If a connector is needed, compare supported operations, access and cost before selecting one. Keep Meta Muse as an optional reviewer. Exchange only an authorized, sanitized packet through a verified interface. Never claim direct communication on the strength of a product name.
