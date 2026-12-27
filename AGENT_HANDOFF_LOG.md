# Version 3 agent handoff log

This is the durable coordination record for agents and instances working on the Version 3 international repository.

## Operating rules

1. Read this log before editing.
2. Read `AGENTS.md` and Issue #1 before editing.
3. Log the TODO list before changing tracked files.
4. Record a checkpoint before tokens, time or access become constrained.
5. Separate implemented, tested, planned, blocked and owner-decision work.
6. Keep Version 3 international and preserve the Version 5 South African boundary.
7. Keep provider keys and private payment details outside public source and Issues.
8. Verify commits, pushes, checks and external actions independently.

---

## 2026-12-28 — checkpoint protocol initialized

### Inspected

- Repository: `LilyCaramel2/CDS-TEST-V3`
- Current main commit: `2084e588d0eca9aca5cfc1dfdfa794ab3aeee37e`
- Current remote branch: `caramel/seo-migration-schedule-2026-12-04`
- Existing source pages, `HANDOVER.md`, SEO schedule and repository state.
- GitHub Issue #1 created as the agents-board.

### Created

- `AGENTS.md`
- `AGENT_OPERATIONS_AND_TESTING.md`
- `AGENT_HANDOFF_LOG.md`
- `docs/caramel/AGENT-CHECKPOINT-AND-RESUME-PROTOCOL.md`

### Current findings

Version 3 requires a separate page-cleanup workstream for international copy, metadata, locale, pricing, contact context, payment wording and duplicate-copy review. That implementation remains a separate task.

Supabase remains prepared or proposed work awaiting owner confirmation, project details and private keys through an approved channel.

### Next action

Review this protocol, create a page-by-page Version 3 international cleanup TODO in Issue #1, then work on a separate feature branch with checkpoints before each implementation batch.
