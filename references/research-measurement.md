# Research and measurement standards

## Competitive intelligence / reverse engineering
Select 3-5 direct, search and aspirational competitors; explain selection. Collect dated public snapshots of positioning, offers/prices, product pages, content formats, visible ads, hooks, CTAs, landing-page flows, reviews, SEO keywords/backlinks and AI citations. Use public archives and dated changes where accessible. Build a timeline of observable moves and public outcomes. Record source, date, exact observation, inference, confidence, proposed experiment. Never infer private spend, ROAS, targeting, motives or causal growth from ad longevity, engagement or estimated traffic. Respect access controls, rights and platform terms; adapt strategies, do not copy creative or misrepresent competitors.

## SEO and GEO
Audit crawl/indexation, sitemap, robots, canonicals, rendering, mobile, performance, internal links, content, structured data and local/international signals as applicable. Verify JS-injected schema with rendered inspection or appropriate validator; missing data is not a failure. Prioritize indexing blockers, high-intent pages and near-ranking opportunities. Plan evidence-backed useful content, avoid scaled thin pages and manipulative links. GEO shares the same content backlog: clear entities, factual standalone answers, original evidence, citations, accessible content and accountable authors. Respect publisher crawler preferences. Sample a fixed query set by engine, language, region, date and cited URLs; repeat consistently and report sample size and variability. Never guarantee rankings or AI citations. Do not present sampled AI answers as population-wide share of voice.

## Measurement contract
Use the client's actual primary outcome: net sales/contribution, qualified leads, bookings, retention or an agreed awareness proxy. Define each metric, event source, currency, timezone, attribution window, deduplication key, freshness and owner. Reconcile platform conversions with CRM/order records; account for refunds, taxes, shipping, attribution overlap and conversion lag. Do not sum platform-attributed conversions as unique sales. Use matching closed windows and label incomplete periods. Report raw counts and denominators; zero denominator = unavailable, not zero rate.

- CPA = spend / attributed acquisitions (define acquisition); CPL = spend / leads; qualified CPL uses qualified leads.
- ROAS = attributed revenue / ad spend; blended MER = total revenue / total ad spend for the same scope. Neither is profit. Contribution after ads = net revenue minus variable costs and ad spend, using agreed definitions.
- CTR = relevant clicks / impressions; conversion rate = conversions / relevant sessions or clicks (label denominator); distinguish link clicks from all clicks.
- SEO: clicks, impressions, query/page ranking, index coverage, organic conversions. GEO: cited/mentioned responses divided by sampled responses, with engine/query/date and uncertainty.
- Awareness: reach, frequency, qualified engagement; do not treat views as sales.

Verify conversion fires on confirmed success, deduplicates browser/server events, respects consent, and arrives in destination. Test with non-sensitive sample data. If tracking is broken, block scaling decisions and prioritize repair. For lead businesses, include lead quality and close rate; for ecommerce, inventory, margin and returns. If economics missing, propose a test budget only, not a guaranteed target CPA.

## Experiment discipline
Record hypothesis, primary metric, guardrails, comparison/control, audience, sample requirement or uncertainty, duration, conversion lag, budget cap, stop rule, owner and decision rule before launch. Avoid repeated peeking and overlapping changes; use platform learning considerations, seasonality and sample adequacy. Distinguish directional observations from causal results. Do not declare a winner from a few conversions. For low-volume clients, extend observation or use qualitative evidence and smaller reversible tests. Track null/negative results as well as wins.

## Diagnose the first reliable loss

| Symptom | First comparison | Decision |
| --- | --- | --- |
| Many views, no attributed sales | Compare paid orders and refunds to unique purchase IDs, then to delivered and attributed events. Align timezone, channel scope and reporting delay. | Confirm consent, success-only firing, event IDs and deduplication. Hold spend increases while counts disagree. |
| Verified sales gap | Compare qualified impressions, outbound clicks, loaded sessions, product views, carts, checkout starts, payments and retained orders. Use matched cohorts at each step. | Check the first material loss against a suitable baseline. Inspect traffic quality, page friction, price, shipping or payment errors at that step. |
| WhatsApp clicks without enrollments | Separate click, distinct conversation, qualification, deposit, paid seat, cancellation and refund. Reconcile with the roster. | Confirm what reserves a seat and the capacity left. Avoid collecting money for unconfirmed capacity. |
| More leads than sales can handle | Compare qualified lead volume to response time, acceptance rate and fulfillment capacity. | Fix routing or capacity before recommending more volume. |

For a one-order business, break-even acquisition cost starts from net revenue per retained order less non-media variable costs, including expected losses. For qualified leads, use contribution per won customer times a mature qualified-to-won rate, less incremental lead-handling costs. Reserve the required profit before setting a target. If margin, cohort quality or attribution is missing, show the formula and missing terms. Never divide spend by all business orders and label the result campaign CPA.

## Capacity and profit before growth

Define the period and units before comparing targets. Subtract reserved inventory, committed renewals and the agreed operating buffer once. If each retained order uses one unit, available units × contribution per unit is an optimistic upper bound on the contribution available for media. Existing organic demand, returns, additional costs and required profit reduce the feasible test cap. This ceiling never authorizes spend.

For example, 40 remaining units at $12 contribution before ads can cover at most $480 of media. A $600 plan loses at least $120 on that stock, even if every sale is incremental. Confirm whether repeat orders or replenishment are in the decision window before relying on them.

For a 60-person target with 30 weekly slots, ask which unit matters only if needed for a binding decision. Sixty invitations may fit a staggered launch. Sixty weekly subscribers require at least 30 more slots even before renewals and buffers. Show both cases, keep a capacity-safe draft moving, and verify limits before accepting payment. A waitlist is a separate outcome.

For channel overlap, compute a union only when records are distinct within each source and overlap is complete. If 25 and 23 order claims have 12 confirmed shared IDs, the union has at most 36 distinct IDs. With incomplete matching, the remaining gap to store sales is unresolved. Report monetary differences only with compatible order values and refund treatment.
