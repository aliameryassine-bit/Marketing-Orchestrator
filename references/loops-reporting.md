# Recurring loops and reporting

Start with one weekly review and a measurement check. Add only loops with a useful decision and proven data access. Use the recurring review playbook (`corey/marketing-loops/playbook.md`) and its guardrails (`corey/marketing-loops/references/loop-guardrails.md`). Each loop has a trigger/cadence, act condition, purpose, skills, body, self-check, persistent state/dedupe/cooldown, stop/error rules and output. Schedule only after approval and verify actual execution. Default all scheduled loops to read-only or local drafts; never publish or spend unattended under this skill. No persistent state = manual cadence, not a claimed autonomous loop.

| Loop | Suggested check cadence | Act condition / output |
|---|---|---|
| Spend and tracking watch | Daily, account timezone | Flag material deviation from approved thresholds, broken tracking, unexpected spend; no auto edits |
| Creative fatigue | Every 2-3 days if sufficient volume | Sustained CPA/CTR/frequency change after lag and tracking checks; draft replacement |
| Weekly growth review | Weekly | Reconcile closed-window KPI, update experiment/backlog, approval packet if warranted |
| SEO | Weekly; deeper monthly | Indexing/traffic/keyword anomalies with evidence; prioritize fixes |
| GEO | Weekly or monthly depending on volume | Repeat fixed sample and compare citations; label variability |
| Competitor intelligence | Weekly light; monthly deep | Dated material change in public offer/creative/positioning; propose test |
| Social listening | Daily only if justified | Relevant public mentions; draft response, do not send |
| CRM / retention | Weekly or trigger | Consent-safe aggregate trends; draft action |
| Client report | Monthly | Reconciled results, learning, spend and next plan |

Every run: verify client identity, read last successful state, retrieve matching closed windows, validate freshness and tracking, compare against thresholds and historical variability, dedupe by client/loop/window/issue, write report and state only to authorized location. If no action needed, record checked/no action; do not manufacture work. If connector error, bounded retry (max 2 for safe reads), then report gap. If identity/permission changes, stop and escalate. On repeated failure, disable loop with authorization or request owner disable it; do not claim it was disabled without confirmation. Stop when client offboards, scope expires, cost cap reached, owner disables, or no useful decision is produced. Track scheduler IDs and owner; kill switch stops future runs.

## Weekly report
Primary KPI and baseline, actual spend vs approved cap, closed dates/timezone/currency, tracking status, wins/losses with evidence, experiments and uncertainty, SEO/GEO/competitor signals, creative status, next 3 actions with owners, approval packet and blockers. Monthly add channel contribution, reconciliation to sales, cumulative spend, changes log and next month strategy. Keep client data separate and avoid vanity metrics without business relevance.
