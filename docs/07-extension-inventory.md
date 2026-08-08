---
title: Existing Hermes Extension Inventory
status: verified
date: 2026-08-07
---

# Existing extension inventory

This inventory explains why a fresh installation is preferable to attempting an
in-place cleanup.

## Profiles

Current profiles:

- `default`
- `dolphin-designer`
- `dolphin-dev`
- `hygeia-brand-architect`
- `project-manager`

All are legacy inputs. None should be imported into the replacement home.

## Hub-installed skills

The default and cloned profiles currently include hub/registry-installed skills.
Observed names include:

- `writing-plans` — skills.sh/community
- `code-review` — skills.sh/community
- `svelte` — skills.sh/community
- `flutter-dev` — ClawHub/community
- `ios-develop` — LobeHub/community
- `yuanbao`, `blender-mcp`, `code-wiki`, `docker-management`, `polymarket`,
  `best-practices-ecc`, and `kirk-typescript` — additional registry entries

Counts observed:

| Profile | Hub-installed skills |
|---|---:|
| default | 11 |
| dolphin-designer | 11 |
| dolphin-dev | 2 |
| hygeia-brand-architect | 1 |
| project-manager | 12 |

The clean baseline removes all unreviewed hub-installed entries, including hub entries
labeled official.

## Legacy local skills

The baseline audit finds dozens of non-bundled local skills in the default and
project-manager homes, with additional profile-specific copies and archives.
These include useful Dolphin-specific material mixed with broad creative,
red-team, development, ML, automation, and integration capabilities.

Examples include `godmode`, `antigravity-cli`, `open-design`, `hyperframes`,
`mcp-operations`, broad workflow collections, and the Dolphin PM suite. Because
origin and intent are mixed, local skill directories will not be copied
wholesale. The Dolphin behavior is preserved through the reviewed templates and
offline rollback archive.

## Plugins

`hermes plugins list --user --json` currently reports no registered user plugins.
However, two legacy directories exist under `~/.hermes/plugins/`:

- `hermes-achievements`
- `hermes-agent-self-evolution`

They are treated as orphan/legacy third-party plugin state and excluded from the
new installation. No desktop-plugin files were observed.

The official checkout contains many bundled plugins. They are vendor components,
not user installations, and should remain unmodified but disabled unless the new
configuration requires them.

## Decision

Do not attempt to infer a safe keep/delete list inside the live home. Back it up,
build a blank home, install only the four reviewed user-owned skills, and verify
the absence of hub and user plugin state before cutover.
