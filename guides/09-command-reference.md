# Command reference

## Start and resume

```bash
hermes                 # Personal interactive session
dolphin                # Dolphin interactive session
synap                  # Synap interactive session
hygeia                 # Hygeia interactive session
dolphin -c             # Continue most recent Dolphin session
dolphin -c "title"     # Continue a named session
dolphin -z "prompt"    # One-shot; approvals are bypassed
```

## Profiles

```bash
hermes profile list
hermes profile show dolphin
hermes profile use default
hermes profile alias dolphin
```

Prefer the aliases instead of changing the sticky default. The command name
makes the active organization visible.

## Status and diagnosis

```bash
hermes --version
hermes status
hermes status --all
hermes status --deep
hermes doctor
hermes logs
hermes logs errors
```

## Sessions

```bash
dolphin sessions list
dolphin sessions browse
dolphin sessions stats
dolphin sessions rename SESSION_ID "Release readiness"
dolphin sessions export --help
```

Deletion and pruning are destructive; inspect their help and targets first.

## Memory

```bash
hermes memory status
dolphin memory status
synap memory status
hygeia memory status
```

Do not run `memory reset` unless the exact profile and deletion impact have been
reviewed and approved.

## Skills and plugins

```bash
dolphin skills list
synap skills list
hygeia skills list
hermes plugins list --user --json
```

The expected user-plugin list is empty. New installs require a reviewed baseline
change.

## Gateway

```bash
hermes gateway status
hermes gateway list
hermes gateway start
hermes gateway stop
hermes gateway restart
```

## Projects

Projects group one or more folders within a profile:

```bash
dolphin project list
dolphin project create --help
dolphin project show PROJECT_NAME
dolphin project use PROJECT_NAME
```

Project state is profile-specific.

## Scheduled work

```bash
hermes cron status
hermes cron list
hermes cron create --help
hermes cron runs
```

Scheduled prompts can perform work without a person present. Keep them
read-only or tightly bounded, never include secrets, and test manually first.

## Setup verification

```bash
cd /Users/adrian/Desktop/hermes-setup
python3 scripts/verify_clean_baseline.py --home /Users/adrian/.hermes
```

Expected: `CLEAN BASELINE: PASS`.

## Get detailed help

```bash
hermes --help
hermes COMMAND --help
dolphin COMMAND --help
```

