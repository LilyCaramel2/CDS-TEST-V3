# Version 3 and Version 5 SEO separation migration checklist

**Planning date:** 3 December 2026  
**Execution posture:** staged, owner-approved, repository-by-repository.  
**Repositories:** `CDS-TEST-V3` and `caramel-digital-studio-vs-5`

## Operating sequence

Run Version 3 and Version 5 as separate workstreams. Complete identity and source decisions before public copy edits. Keep one focused branch and one GitHub Issue trail per repository. Version 5 uses Issue #1 as the agents-board. Version 3 requires an owner-approved issue structure before implementation.

## Phase 0 — identity and approval gate

**Target window: 4 December 2026**

- [ ] Confirm the public identity, address context and production origin for Version 3.
- [ ] Confirm whether Version 3 serves UK, US, Europe, global or several separately approved markets.
- [ ] Confirm Version 3 language, spelling, currency and tax-display approach per market.
- [ ] Confirm Version 3 public contact route and high-level Wise/Lloyds wording.
- [ ] Confirm Version 5 South African business identity, public origin and approved local-area list.
- [ ] Confirm Version 5 ZAR pricing and current payment-choice language.
- [ ] Confirm the owner for legal, privacy, pricing, payment and location approvals.
- [ ] Record each decision in the correct repository handover and issue trail.
- [ ] Keep the proposed root `AGENTS.md` files in draft status until the decisions above are recorded.

**Exit evidence:** signed-off identity matrix, market profiles, owner list and issue links.

## Phase 1 — inventory and baseline capture

**Target window: 5–6 December 2026**

- [ ] Capture current commit SHA, branch, Git status, deployment origin and Action status for both repositories.
- [ ] Export page list, title, description, language, locale, canonical, Open Graph URL, Open Graph locale and sitemap membership.
- [ ] Export H1/H2 headings, navigation labels, footer contact routes, currencies and location terms.
- [ ] Record payment terms, form providers, provider keys and privacy references by class and file path, with values withheld.
- [ ] Capture screenshots or preview evidence at mobile, tablet and desktop widths.
- [ ] Run the deterministic pair-audit script and retain the redacted output.
- [ ] Build a shared-phrase triage list and classify each phrase as brand boilerplate, shared service language, market-specific copy or rewrite candidate.

**Exit evidence:** baseline metadata CSV/Markdown, screenshots, redacted security scan and page-pair matrix.

## Phase 2 — Version 5 security and content freeze

**Target window: 7 December 2026**

- [ ] Complete private Web3Forms provider review.
- [ ] Rotate, revoke or restrict the exposed key through the provider account.
- [ ] Inspect provider activity, quota and submissions for suspicious activity.
- [ ] Decide between a restricted static submission key, a direct-email transition or an approved server-side relay.
- [ ] Run the Web3Forms remediation script in plan mode first.
- [ ] Obtain owner approval for the focused Version 5 security branch.
- [ ] Apply the script only after the private provider step and owner approval.
- [ ] Test project enquiry, consultation enquiry, missing-key fallback, success, provider failure and network failure states.
- [ ] Freeze approved Version 5 pricing and payment copy during the security change.
- [ ] Record the result in Issue #1 without publishing secrets.

**Exit evidence:** provider action record, focused diff, test results, Action run and Issue #1 comment.

## Phase 3 — Version 3 identity and copy rewrite

**Target window: 8–12 December 2026**

- [ ] Replace the current South African public identity only after Version 3 approval.
- [ ] Rewrite the homepage hero, services, founder context, contact route and payment explanation for the approved international audience.
- [ ] Decide whether public prices use GBP, USD, EUR, enquiry-led ranges or separate market routes.
- [ ] Rewrite all local Fish Hoek/Cape Town references that belong to Version 5.
- [ ] Rewrite privacy and cookie wording for the confirmed business identity and provider set.
- [ ] Review the quote tool dataset and date-sensitive launch page.
- [ ] Archive, redirect or rewrite the dated Summer Launch page according to owner decision.
- [ ] Keep Version 3 payment details high-level and private.
- [ ] Update the Version 3 market profile and root `AGENTS.md` only through a separate approved governance change.

**Exit evidence:** approved copy deck, source register, updated content matrix, legal/privacy review and preview screenshots.

## Phase 4 — Version 5 local differentiation pass

**Target window: 13–16 December 2026**

- [ ] Preserve approved South African pricing and 05A guidance.
- [ ] Add useful local context only where supported by the market profile and owner evidence.
- [ ] Strengthen local service-area pages or sections through distinct audience needs and useful proof.
- [ ] Review Capabilities, Work and Start pages for South African business language.
- [ ] Keep public payment wording high-level and route private instructions through approved channels.
- [ ] Review the public privacy and cookie wording against the actual form and contact providers.
- [ ] Keep future connected-system language clearly labelled as planned.

**Exit evidence:** Version 5 content review, local-claim source list, pricing approval and Issue #1 update.

## Phase 5 — metadata and technical SEO pass

**Target window: 17–19 December 2026**

For each public route in each repository:

- [ ] Confirm one useful title.
- [ ] Confirm one audience-specific meta description.
- [ ] Confirm language and locale.
- [ ] Confirm canonical origin and route.
- [ ] Confirm Open Graph URL, title, description, image and alt text.
- [ ] Confirm Twitter/card metadata where used.
- [ ] Confirm robots decision.
- [ ] Confirm sitemap entry and URL.
- [ ] Confirm heading hierarchy.
- [ ] Confirm internal links and anchor text.
- [ ] Confirm image alt text and asset origin.
- [ ] Confirm structured data claims and business identity.
- [ ] Confirm forms, status messages, consent and privacy links.
- [ ] Check duplicate titles, descriptions, H1s and materially shared six-word phrases.
- [ ] Check external links and provider URLs.

**Exit evidence:** route-by-route SEO matrix, automated check output and human review notes.

## Phase 6 — visual, accessibility and conversion review

**Target window: 20–22 December 2026**

- [ ] Review at agreed mobile, tablet and desktop widths.
- [ ] Verify keyboard navigation and visible focus states.
- [ ] Verify form labels, required fields and status messaging.
- [ ] Verify navigation, footer and CTA routes.
- [ ] Verify pricing readability and currency clarity.
- [ ] Verify payment language stays within the correct repository boundary.
- [ ] Verify local and international claims match the selected market.
- [ ] Verify social preview images and text.
- [ ] Record screenshots, defects, owners and correction scope.

**Exit evidence:** visual QA record, accessibility notes and correction list.

## Phase 7 — PR and release gates

**Target window: 23–24 December 2026**

- [ ] Create one focused PR per repository.
- [ ] Link Version 5 work to Issue #1 or the approved child issue.
- [ ] Link Version 3 work to the approved issue structure.
- [ ] Confirm exact changed-file list through the GitHub API.
- [ ] Run existing repository checks.
- [ ] Run the proposed governance checker.
- [ ] Run the Caramel Review Gates.
- [ ] Review payment/privacy findings.
- [ ] Review duplicate-copy triage.
- [ ] Confirm current Action runs for push and pull request.
- [ ] Obtain human approval for market identity, copy, visual quality, legal wording and merge.
- [ ] Merge and verify post-merge deployment only after approval.

## Phase 8 — post-release monitoring

**Target window: 25–31 December 2026**

- [ ] Verify canonical, sitemap, robots and social URL behaviour on the deployed origins.
- [ ] Inspect form delivery and spam signals privately.
- [ ] Review search indexing and branded result presentation.
- [ ] Record any market confusion, incorrect currency or contact enquiries.
- [ ] Update the relevant handover and issue with observed results.
- [ ] Schedule a 30-day copy and SEO review.

## Page completion record

| Repository | Page | Market | Intent | Copy owner | SEO owner | Legal/payment owner | Status |
|---|---|---|---|---|---|---|---|
| V3 | `index.html` | | | | | | |
| V3 | `about.html` | | | | | | |
| V3 | `services.html` | | | | | | |
| V3 | `contact.html` | | | | | | |
| V3 | `blog.html` | | | | | | |
| V3 | `quote-generator.html` | | | | | | |
| V3 | `summer-launch-special.html` | | | | | | |
| V3 | `privacy-policy.html` | | | | | | |
| V3 | `cookies.html` | | | | | | |
| V5 | `index.html` | South Africa | | | | | |
| V5 | `capabilities.html` | South Africa | | | | | |
| V5 | `pricing.html` | South Africa | | | | | |
| V5 | `start.html` | South Africa | | | | | |
| V5 | `work.html` | South Africa | | | | | |

## Release rule

A route reaches release review when its audience, business identity, content source, payment/privacy status, title, description, locale, canonical, social metadata, internal links, accessibility and responsive evidence are recorded. Any unresolved identity, pricing, legal, provider or payment decision moves the route into the blocked or deferred state.
