# Daily working method

## The verification-first loop

Use this five-stage loop for substantive work:

1. **Orient** — profile, repository, branch, environment, objective.
2. **Discover** — inspect authoritative current sources read-only.
3. **Plan** — facts, assumptions, risks, acceptance criteria, approvals.
4. **Execute** — only actions within the authorized scope.
5. **Verify** — tests, diffs, system state, documentation, and rollback.

Prompt pattern:

```text
We are in the [organization] profile.

Objective: [desired outcome]
Scope: [systems/directories/issues included]
Authority: [read-only, drafts allowed, or exact writes authorized]
Do not: [production/publishing/deletion/etc.]
Sources: [repo, Jira project, docs, design, runbook]
Acceptance criteria: [observable conditions]

Start with live discovery. Separate facts from assumptions and stop for approval
before expanding scope.
```

## Project-management workflow

For backlog, sprint, release, or delivery work:

```text
Act as project manager for this Dolphin initiative.

Inspect current repository and project records before recommending changes.
Frame the work for a two-week sprint. Identify dependencies, acceptance tests,
environment impacts, documentation updates, release controls, and unresolved
decisions. Do not update Jira yet—draft proposed changes first.
```

Expected structure:

1. Current status
2. Risks
3. Decisions needed
4. Next recommended actions

## Engineering handoff workflow

Hermes coordinates and validates; Claude Code or Codex remains the primary code
implementation tool.

Ask Hermes to create a handoff containing:

- business objective and user outcome;
- verified current behavior;
- requirements and non-goals;
- affected services and environments;
- data, security, and privacy constraints;
- acceptance criteria and tests;
- rollout and rollback;
- observability and documentation;
- unresolved decisions.

After implementation:

```text
Validate this implementation against the approved handoff. Inspect the diff and
test evidence. Do not deploy. Report requirement coverage, regressions, missing
tests, security/privacy concerns, documentation impact, and release readiness.
```

## Draft-then-approve workflow

Use two separate turns for external writes:

First turn:

```text
Draft the Jira updates and release announcement. Do not publish anything.
Show every proposed external change and its target.
```

Second turn, only after review:

```text
Approved: publish exactly the reviewed Jira changes listed below. Do not modify
any other issue or field. Return links and evidence for each update.
```

## End-of-day review

```text
Summarize today's work using only this session and verified source state.
Separate completed work, in-progress work, blockers, decisions waiting on me,
and tomorrow's first actions. Do not store volatile ticket status as durable
memory.
```

