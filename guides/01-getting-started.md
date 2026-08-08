# Getting started

## Open the right profile

Start an interactive session from the directory relevant to the work:

```bash
# Personal work
hermes

# Dolphin
dolphin

# Synap Technologies
synap

# Hygeia
hygeia
```

The organization commands are aliases. They isolate configuration, persona,
skills, sessions, and Honcho workspace selection.

You can confirm the installation at any time:

```bash
hermes profile list
hermes status
hermes gateway list
```

## A good first request

Give Hermes an outcome, scope, authoritative sources, constraints, and the kind
of result you want:

```text
Review the current Dolphin staging release readiness.

Scope:
- inspect the repository and CI workflows read-only;
- compare open release blockers against Jira if that integration is available;
- do not deploy or update tickets.

Return verified status, assumptions, risks, decisions needed, and next actions.
```

Hermes works best when it knows whether the task is discovery, planning,
drafting, execution, or validation.

## Continue previous work

```bash
# Continue the most recent session in the active profile
dolphin -c

# Browse/search sessions interactively
dolphin sessions browse

# List recent sessions
dolphin sessions list
```

Sessions are profile-specific. A Dolphin session should not appear in Synap or
Hygeia.

## One-shot mode

For a short, non-destructive request:

```bash
dolphin -z "Summarize the release checklist in this directory. Do not modify files."
```

Important: `-z`/`--oneshot` automatically bypasses Hermes approval prompts. Use
it only for bounded read-only analysis or controlled output generation. Do not
use it for deployments, publishing, deletion, production changes, or external
system writes.

## Working-directory discipline

Launch a profile from the repository or documentation directory it should
inspect:

```bash
cd /path/to/dolphin-repository
dolphin
```

Before acting, ask Hermes to state:

- current working directory;
- repository and branch;
- environment being discussed;
- sources it inspected;
- facts versus assumptions.

This prevents a correct-looking answer based on the wrong project or stale
memory.

