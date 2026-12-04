# Revenue Engine — zero-budget plan

## Objective
Build a low-maintenance, measurable revenue stream around genuinely useful content and tools. Do not optimize for impressions, publish thin AI-generated pages, or promise passive income. Revenue is not considered real until a partner confirms the commission/payment.

## Initial model
**Affiliate-first, content-led, zero paid acquisition.** Universe Intelligence researches recurring user problems and useful opportunities; a human reviews the evidence and offer terms; the system prepares a useful comparison, guide, calculator, or briefing; distribution begins only on channels whose rules permit it. Use clear affiliate disclosures and track only aggregate campaign metrics.

Why this first: no advertiser sales pipeline is required, no inventory or paid ad spend is needed, and a small number of useful pages can be tested before building a marketplace. This does not guarantee traffic, approval, conversions, or income. Affiliate availability and rules vary by merchant and country.

## Revenue loop
1. **Discover:** find a repeated, specific problem with evidence of demand.
2. **Qualify:** verify that a legitimate affiliate program exists, Thai audience eligibility, commission rules, attribution window, payout threshold, prohibited traffic, and disclosure requirements.
3. **Unit economics:** estimate effort and potential value using clearly labelled assumptions; do not treat estimates as revenue forecasts.
4. **Create:** draft a genuinely useful asset that stands alone without a purchase. Cite sources, disclose limitations, avoid copied product descriptions, and label affiliate links.
5. **Review:** human approval is mandatory before account registration, link activation, publication, or any paid action.
6. **Distribute:** use free, policy-compliant channels. No unsolicited DMs, spam, fake reviews, cookie stuffing, deceptive redirects, or automated account activity that violates platform rules.
7. **Measure:** record clicks, conversions, confirmed commissions, refunds, and costs. Optimize for net confirmed revenue and usefulness, not raw clicks.
8. **Prune:** pause offers/assets that are stale, non-compliant, costly, or fail to demonstrate value.

## Build sequence

### R0 — Measurement foundation (implemented)
- Local append-only, content-addressed event ledger.
- Integer satang for exact THB accounting.
- Separate clicks and conversions from confirmed commission, refunds, and costs.
- Idempotent event recording and campaign-level summaries.
- No personal identifiers or payment-card data stored.

### R1 — Opportunity and offer registry (next)
- Store evidence-linked audience problem, intended audience, asset type, source evidence, affiliate program, eligibility, terms URL, payout conditions, expiry, and review state.
- State machine: discovered → qualified → approved → published → paused/retired.
- Never auto-approve merchants, claims, links, or content.

### R2 — Content production workflow
- Generate drafts from verified evidence and original analysis.
- Required disclosure and source citations.
- Duplicate/thin-content and stale-link checks.
- Human approval before publishing.

### R3 — Distribution and attribution
- Start with one free owned channel (e.g. static site or existing site) after confirming hosting and platform constraints.
- Privacy-minimal click redirect and aggregate metrics; no cross-site tracking or sensitive profiling.
- Add affiliate integrations only after a real program is approved.

### R4 — Monetization expansion
- Add display ads only when a website has sufficient legitimate traffic and meets network policies.
- Add direct sponsorship only after audience fit and measurable reach exist.
- Add self-service advertiser marketplace only if sponsor demand justifies the operational and compliance burden.

## Zero-cost operating constraints
- Use the existing GitHub Actions schedule and Supabase backup already configured; do not add paid services or new infrastructure by default.
- Prefer static content and existing repository workflows; verify free-tier limits before depending on them.
- No paid ads, paid APIs, premium LLM calls, or automatic purchases.
- If a free tier changes or a service requires payment, fail closed and report it; do not incur charges.

## Safety, trust, and compliance
- Clear disclosure such as “ลิงก์แนะนำ/อาจได้รับค่าคอมมิชชัน”.
- Follow Thai consumer-protection and PDPA requirements and the affiliate partner's terms; obtain qualified advice for legal/tax obligations when needed.
- Do not make unsupported health, financial, or performance claims.
- No fake reviews, fabricated scarcity, misleading rankings, hidden sponsorship, or copying protected content.
- Do not collect names, emails, phone numbers, or other identifiers for basic click analytics.
- Human approval for account creation, affiliate applications, publication, payments, and any external side effect.

## Success gates
- First milestone is one eligible program, one approved useful asset, and a permitted distribution channel—not an automated marketplace.
- Measure qualified visits, click-through rate, confirmed conversion rate, confirmed commission, refunds, costs, net revenue, freshness, and user feedback.
- Do not scale until at least one asset shows repeatable legitimate value. A zero-revenue result is a valid experiment outcome.
