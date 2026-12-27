# Version 3 agent checkpoint and resume protocol

## Core rule

Log the task plan before editing a tracked file. Issue #1 and the repository handoff log must contain the authorised scope, planned files, excluded work, current state and next safe action.

## Start record

Use an `agent_start` record in Issue #1 with:

```text
agent_start=YYYY-MM-DD task name
agent=<agent or instance>
repository=<owner/repository>
branch=<branch>
purpose=<plain-language purpose>
authorised_scope=<approved files and actions>
inspected=<remote commit, handoff, Issues, live routes and checks>
current_commit=<full SHA>
planned_files=<files allowed to change>
excluded=<work kept outside this batch>
TODO:
- [ ] task
BLOCKED:
- [ ] dependency
OWNER_DECISION_REQUIRED:
- [ ] decision
```

## Interruption checkpoint

When tokens, time, context, browser access, provider keys or external services become constrained, stop starting new work. Record:

```text
CHECKPOINT_UPDATE=YYYY-MM-DD task name
completed=<verified items>
in_progress=<active item>
changed_files=<tracked and untracked files>
current_commit=<full SHA>
working_tree=<clean or exact status>
checks=<commands and results>
blocked=<dependency or owner decision>
remaining=<unfinished items>
next_action=<one safe action>
```

Update `AGENT_HANDOFF_LOG.md` and Issue #1 before the session ends. Save valid work, commit only intended files and verify every push.

## Resume order

A returning agent reads `AGENTS.md`, the relevant skill, `AGENT_OPERATIONS_AND_TESTING.md`, the complete handoff log, the latest Issue #1 comments, the remote branch and the live routes. It then creates a new `agent_start` record naming the prior checkpoint.

## Provider and privacy boundary

Provider keys remain private and outside source, Issues and Markdown. Record that a key is awaited or validated without recording its value. Supabase remains an IDEA until Lily confirms the account and authorises the provider phase.

## End record

After validation, add an `agent_end` record to Issue #1 and a dated handoff entry with exact changed files, checks, external actions, verification, remaining work, next action, final commit and pull request state.
