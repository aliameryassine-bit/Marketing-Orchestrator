# Specialist routing and connector policy

Use actual installed skills, not hardcoded assumptions. The names below are candidates; discover and load the most specific available skill. If unavailable, follow the corresponding workflow in this bundle and disclose limitations. Do not bulk load every skill. ChatGPT Marketing index applies when using its workspace; product-marketing context is the foundation for a new client.

| Workstream | Candidate skills | Preferred evidence / tools |
|---|---|---|
| Brand / strategy | Marketing index, create-brand-voice-and-style, product-marketing, marketing-plan, offers, pricing | approved client sources, interviews, sales records |
| Market / competitive intelligence | customer-research, competitor-profiling, reverse-engineer-marketing if installed, competitors, marketing-ideas | public websites, reviews, Meta Ad Library, dated search data, authorized research tools |
| SEO | seo-audit, open-seo, claude-seo, schema, site-architecture, programmatic-seo, content-strategy, claude-blog, link-building if installed | Search Console, GA4, Bing Webmaster Tools, crawler, PageSpeed, Ahrefs/OpenSEO/Semrush if authorized |
| GEO / AI discovery | geo-seo, ai-seo | dated engine/query/citation samples, crawl access, authoritative content and entity consistency |
| Paid acquisition | ads, ad-creative, conversion-tracking, analytics, ab-testing, attribution if installed | Meta/Google/TikTok first-party reports, CRM and sales truth; connector capabilities verified per platform |
| Organic social | social, content-strategy, influencer-marketing, community-marketing | owned channel analytics, content calendar, public competitor observations |
| Creative | image, video, video-studio, video-quality-control, studio-soundtrack, applicable connected creative tools | approved assets, licensed audio, brand references; choose free/local or approved paid tools |
| Website / conversion | cro, copywriting, copy-editing, signup, onboarding, popups, paywalls, ui-ux-pro-max, webapp-testing, website-integrations | authorized CMS/repo, staging, analytics, user testing |
| Lifecycle / sales | emails, sms, cold-email, revops, sales-enablement, churn-prevention, referrals | CRM, consent, opt-outs, lead quality, sales outcomes |
| PR / authority | public-relations, events, directory-submissions, community-marketing | verified coverage, earned links, original sources |
| Measurement / automation | analytics, conversion-tracking, ab-testing, marketing-loops | actual sales/leads, reconciled reports, authorized scheduler, persistent state |

## Connector selection
1. Discover exact provider and capabilities, account selector, authentication, read/write scope, quotas, costs, privacy terms and availability. Prefer direct first-party data; use an authorized connector or export. Do not confuse ChatGPT Ads Manager with Meta Ads Manager.
2. Meta: prefer a verified official integration if available and authorized; otherwise choose one suitable connector such as Windsor.ai, Supermetrics or Lena after comparing supported operations, pricing and permissions. Do not connect all three by default. Meta Muse is optional; verify actual regional/account availability and review capability. Without a verified API/connector, exchange a sanitized review packet manually; do not claim direct communication. Keep only one writer for a given ad account; Muse is read/review by default.
3. SEO/GEO: start with first-party Search Console/GA4 and public checks. Add a single paid research provider (e.g. OpenSEO or Ahrefs) only if a real data gap justifies cost. Estimated competitor metrics are not first-party facts.
4. Creative: choose the cheapest viable tool that meets quality, rights and output requirements; confirm paid credits before using them. No external upload of confidential assets without permission.
5. Website: use authorized staging/repo/CMS; no production writes without approval. CRM and messaging: verify opt-in, suppression lists and permissions.
6. Scheduling: prefer native scheduling for simple read-only reviews; add n8n or another durable workflow engine only if required for state, retries, audit, integrations or SLAs. Do not claim an automation exists until created and tested. Never use a scheduler to bypass an approval.

## Failure paths
No connector: research public sources, request authorized export only if needed, draft exact manual steps. No data: mark MISSING, do not infer performance. No write permission: prepare an approval-ready draft. Unclear client ID: stop writes and clarify. Conflicting tool advice: compare evidence and propose a test; do not let tools independently edit the same surface.
