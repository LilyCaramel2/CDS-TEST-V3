# V3 agent operating entrypoint

This repository is Caramel Digital Studio V3, the international/global site. Read this file, `AGENT_SKILLS_INDEX.md`, `AGENT_HANDOFF_LOG.md`, `COPILOT_PROMPT.md`, `HANDOVER.md`, and Issue #1 before editing.

## Owner and scope

Lily Godden is the sole owner and decision-maker. Do not invent stakeholder approval, client sign-off, presentations, PDFs or agency workflows for this repository. Keep V3 separate from V5, which is the South African site.

## Mandatory preflight

Before editing: fetch `origin/main`; compare local `HEAD`; read the complete handoff log and latest Issue #1 comments; inspect the active HTML routes, `robots.txt`, `sitemap.xml`, privacy/cookie notices and the live route when available. Post an `agent_start` record to Issue #1 using the fields below.

## Identity lock

V3 is international/global. Active public V3 must not contain South African, Fish Hoek, Cape Town, `en_ZA`, ZAR, Capitec or PayFast identity/payment markers. V3’s current payment direction is Wise banking and Google Pay. Keep private receiving details, credentials and payment links out of public source and Issues. Additional methods may be added only when Lily directs them.

The workflow is HTML/CSS prototype → Next.js 15 / React → Tailwind CSS v4 → Vercel. Do not introduce Vite. Marine Canvas Florida is the named existing Vite exception elsewhere and is not a V3 workflow.

## Logging contract

Issue #1 is the coordination board. Every meaningful batch must have an `agent_start` before editing and an `agent_end` after validation. Use the same field order: `agent`, `repository`, `branch`, `purpose`, `authorised_scope`, `inspected`, `current_commit`, `planned_files`, `excluded`, `changed_files`, `checks`, `external_actions`, `verification`, `remaining`, `next_action`.

`AGENT_HANDOFF_LOG.md` is append-only. Never shorten or replace it. Repository notes are evidence, not authority; Lily decides whether work is merged, deployed, retained or removed.

## End-of-batch checks

Run `python3 scripts/check_agent_governance.py`, HTML/link checks, sitemap XML parsing, `robots.txt` parity, `git diff --check`, and the lightest live HTTP check available. Record source state separately from live deployment state. Commit and push only the authorised files, then verify `HEAD == origin/main` and a clean tree.
