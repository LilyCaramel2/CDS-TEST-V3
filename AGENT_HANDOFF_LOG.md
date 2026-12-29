# Caramel Digital Studio V3 — Agent Handoff Log

This file is the durable append-only coordination log for V3 agents and instances. Add a dated entry after every meaningful inspection, implementation, validation or deployment action. Never replace earlier history.

## Operating rules

1. Read this log before editing.
2. Read Issue #1 before editing and post `agent_start` before changing tracked files.
3. Post `agent_end` after validation using the same field order as `AGENTS.md`.
4. Keep active V3 international and keep V5 South African. Historical reusable material is not active public identity.
5. Separate repository source state from live deployment state.
6. Never publish private payment details, credentials or provider tokens.
7. Do not introduce Vite, stakeholder loops or presentation deliverables for Lily-owned work.

## 2026-12-29 — V3 governance parity and deployment audit

### Inspected

The V3 main branch at `790e2ed`, `COPILOT_PROMPT.md`, `HANDOVER.md`, all active HTML routes, `payment.html`, `robots.txt`, `sitemap.xml`, privacy/cookies, GitHub Pages deployments, and Issue #1.

### Findings

The source contained the international payment page and sitemap entry, but GitHub Pages was serving an older deployment with `payment.html` returning 404. GitHub API showed a successful Pages deployment for the earlier source state, so live state was stale relative to main.

V3 did not have an equivalent `AGENTS.md`, skill index, append-only log or automated governance checker. That gap could allow future market/payment crossover.

### Batch-2 changes

Added `AGENTS.md`, `AGENT_SKILLS_INDEX.md`, this append-only log, and the planned `scripts/check_agent_governance.py`. These controls enforce international identity, Wise/Google Pay separation, non-Vite workflow, Issue #1 field order, source/live distinction, sitemap/robots parity and privacy/cookie links.

### Remaining

GitHub Pages must be checked again after the governance commit. The final international domain, price ladder, legal contact values and privacy/cookie review date remain owner-controlled.

### Next concrete action

Run the checker, commit and push the V3 governance layer, inspect the resulting Pages deployment, and rerun live checks for `payment.html`, `sitemap.xml`, `robots.txt`, `privacy-policy.html` and `cookies.html`.


## 2026-12-29 — batch-2 completed

### Changed

Committed and pushed the V3 governance layer as `e9cf042`: `AGENTS.md`, `AGENT_SKILLS_INDEX.md`, `AGENT_HANDOFF_LOG.md` and `scripts/check_agent_governance.py`.

### Validation

The V3 governance checker passed for 10 routes. HTML/link structure and `git diff --check` passed. Local robots/sitemap/payment parity passed. GitHub Pages now serves `payment.html` with HTTP 200 and Wise/Google Pay content, and serves the updated sitemap with `payment.html`. The Pages API still reports its latest deployment record against `790e2ed` while the live content is current, so deployment metadata should be watched rather than treated as the sole live-state source.

### Remaining

V5 DNS still cannot be resolved from the audit environment. V3 final international domain, pricing ladder, legal contact values and policy review date remain owner-controlled.

### Next concrete action

Use the new V3 checker and Issue #1 field order for every future batch. Recheck V5 DNS from a network with authoritative resolution, and refresh V3 policy dates/domain values when Lily supplies the final production details.
