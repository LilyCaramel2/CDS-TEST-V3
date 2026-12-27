# Version 3 agent operations and testing

**Repository:** `LilyCaramel2/CDS-TEST-V3`

**Market:** UK, US, Europe and approved international audiences.

**Coordination board:** [GitHub Issue #1](https://github.com/LilyCaramel2/CDS-TEST-V3/issues/1)

## Start of every batch

Before editing, fetch the remote branch, compare local `HEAD`, read `AGENTS.md`, the complete `AGENT_HANDOFF_LOG.md`, the latest Issue #1 comments and the relevant live routes. Record `REMOTE_STATE`, `HANDOFF_STATE`, `ISSUE_STATE`, `LIVE_STATE`, `CONFLICTS` and `AUTHORIZED_SCOPE`.

Post the task TODO list in Issue #1 before changing a tracked file. State planned files, excluded work, owner decisions and provider dependencies.

## Validation

Use the smallest relevant checks for the batch. Run `git diff --check`, inspect the final diff, confirm the working tree, and preserve command results in the handoff log. Public page work must include page metadata, canonical, locale, currency, payment, contact and duplicate-copy checks.

## Interruption and resume

When tokens, time, context, browser access, provider keys or external services become constrained, stop starting new work. Add a checkpoint using `docs/caramel/AGENT-CHECKPOINT-AND-RESUME-PROTOCOL.md`, update the handoff log and update Issue #1. Include completed items, active item, changed files, commit, checks, blockers, remaining items and one next safe action.

## Market separation

Version 3 uses its approved international audience and market profile. Keep South African location, `en-ZA`, ZAR pricing and local payment routes in Version 5. Keep Version 3 and Version 5 copy, contact identity, legal context, SEO origin and payment instructions separate.

## Privacy and provider boundary

Keep provider keys, private payment identifiers, private links and personal records outside source, Issues and Markdown. Supabase remains an IDEA until Lily confirms the account and authorises the provider phase.

## End of every batch

Add an `agent_end` record to Issue #1 and a dated entry to `AGENT_HANDOFF_LOG.md`. Record changed files, checks, external actions, verification, remaining work, next action, final commit and pull request state. Merge, deployment, provider activation, credential rotation and public-copy changes require their own authorised scope.
