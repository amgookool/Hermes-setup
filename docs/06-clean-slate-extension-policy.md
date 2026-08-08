---
title: Clean-Slate Skill and Plugin Policy
status: approved-direction
date: 2026-08-07
---

# Clean-slate skill and plugin policy

## Baseline rule

The rebuilt Hermes installation permits only:

1. the official Hermes runtime and capabilities shipped in its repository;
2. bundled provider/platform plugins required by the selected configuration;
3. the bundled Honcho memory provider;
4. explicitly approved first-party skills authored for Adrian in this workspace;
5. narrowly reviewed hub skills whose full resolver identifiers are allowlisted
   in the baseline verifier.

Everything else is removed or left unavailable.

## Disallowed

- Hub skills that have not been reviewed and allowlisted by full resolver
  identifier.
- Hub entries labeled `official` but installed into `.hub/lock.json`; the clean
  baseline does not depend on registry state at all.
- User-installed Git/native plugins.
- Orphan plugin directories under a Hermes profile's `plugins/` directory.
- Legacy local skills copied from the previous installation unless reviewed and
  re-authored into this workspace.
- Agent-created skills without explicit approval.
- Automatic curator installation, consolidation, or pruning decisions.
- Imported old profile backups, skill snapshots, plugin state, or hub lockfiles.

## Allowed user-owned skills

Initial allowlist:

- `project-manager`
- `engineering-handoff`
- `healthcare-data-guardrails`
- `hygeiarx-product-context`

Additional Dolphin/Synap/Hygeia skills must be reviewed, copied into this
repository, and added to the allowlist before installation.

Reviewed hub exceptions:

- `official/creative/blender-mcp`
- `official/dogfood/adversarial-ux-test`
- `skills-sh/nousresearch/hermes-agent/popular-web-designs`
- `skills-sh/steipete/clawdis/notion`,
- `official/autonomous-ai-agents/honcho`,
- `skills-sh/google-labs-code/stitch-skills/design-md`
- `skills-sh/nousresearch/hermes-agent/google-workspace`

The scanner remains blocking by default. An operator may use `--force` only
after reading the complete scan report and only when the exact identifier is
also allowlisted for its verdict. This does not turn off scanning or create a
wildcard trust rule.

## Bundled Hermes content

Bundled plugins and optional skills live inside the official Hermes checkout and
are restored by updates. Physically deleting them is brittle and would modify the
vendor installation. The policy therefore distinguishes **present in the
official distribution** from **enabled for an agent**:

- bundled plugins remain vendor files but stay disabled unless required;
- bundled skills are enabled through a small per-profile allowlist;
- no profile receives the broad default skill catalog;
- a capability is not enabled merely because Hermes ships it.

If “third-party” is later defined as excluding even externally sourced material
vendored by Hermes, the enabled bundled allowlist must be provenance-reviewed
one skill at a time.

## Required configuration

Apply to every new profile:

```yaml
skills:
  guard_agent_created: true
  write_approval: true

curator:
  enabled: false
```

Also:

- never run `hermes skills install` without an explicit reviewed change;
- use `--force` only for a reviewed, full resolver identifier;
- never run `hermes plugins install` in production profiles;
- keep plugin/skill installation out of SOUL instructions;
- review the extension audit after every Hermes update.

## Clean rebuild sequence

1. Stop all gateways.
2. Create encrypted/offline machine and project-manager rollback archives.
3. Test-import the archives into a disposable location.
4. Preserve only reviewed behavior/templates in this repository.
5. Build and test a new blank `HERMES_HOME` without importing old state.
6. Run the clean-baseline verifier.
7. Complete profile, memory, MCP, and healthcare-isolation tests.
8. With explicit cutover approval, fully uninstall the old Hermes data and
   reinstall from the official source.
9. Recreate profiles manually from the reviewed templates.
10. Retain the old encrypted archive for two successful operating weeks.

## Verification conditions

A profile is clean only when:

- `hermes plugins list --user --json` returns an empty list;
- every entry in `.hub/lock.json` is on the reviewed hub allowlist;
- every local skill is on the reviewed allowlist;
- every profile has curator disabled and skill-write approval enabled;
- no legacy profile, plugin directory, skill bundle, token cache, or cron state
  was imported; and
- only the intended provider/platform plugins activate at runtime.
