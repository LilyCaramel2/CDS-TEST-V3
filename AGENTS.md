# Agent operating entrypoint

This repository is Caramel Digital Studio Version 3 for UK, US, European and approved international audiences. Read this file, `AGENT_OPERATIONS_AND_TESTING.md`, the complete `AGENT_HANDOFF_LOG.md`, the latest Issue #1 comments and the smallest applicable repository skill before editing.

## Mandatory preflight

1. Fetch and compare `origin/<branch>` with local `HEAD`.
2. Inspect the current source and live public routes.
3. Read the handoff log and Issue #1.
4. Record `REMOTE_STATE`, `HANDOFF_STATE`, `ISSUE_STATE`, `LIVE_STATE`, `CONFLICTS` and `AUTHORIZED_SCOPE`.
5. Record an `agent_start` TODO list in Issue #1 before editing.

## Market boundary

Keep Version 3 international. Use the approved audience, spelling, currency, dates, legal wording, payment context and SEO origin for the selected international market. Keep Version 5 South African identity, Cape Town location, ZAR pricing and local payment routes in Version 5.

## Log-first and interruption-safe work

Before editing a tracked file, add an `agent_start` record to Issue #1 with purpose, authorised scope, excluded scope, inspected evidence, current commit and planned files. Use `TODO`, `IN_PROGRESS`, `BLOCKED`, `OWNER_DECISION_REQUIRED` and `DONE` states.

When tokens, time, context, browser access, provider keys or an external service becomes a constraint, stop starting new work. Record a checkpoint in `docs/caramel/AGENT-CHECKPOINT-AND-RESUME-PROTOCOL.md`, update `AGENT_HANDOFF_LOG.md`, and update Issue #1 with changed files, commit, checks, blockers, remaining work and one next safe action.

## Privacy and provider boundary

Keep provider keys, private payment details, personal records and private links outside source, Issues and Markdown. Supabase remains an IDEA until the owner confirms the account and authorises the provider phase.

## Verified completion

After validation, add an `agent_end` record to Issue #1 and a dated handoff entry. Verify commits, pushes, checks and external actions independently. Merge, deployment, provider activation, credential rotation and public-copy changes require their own authorised scope.
