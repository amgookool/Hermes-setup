---
title: Hermes and Honcho Current-State Audit
status: verified
date: 2026-08-07
---

# Current-state audit

## Verified

- Hermes Agent is installed from Git and is up to date at `v0.20.0`
  (upstream `b3aa561f`).
- The default Hermes gateway is running.
- Existing profiles are `default`, `dolphin-designer`, `dolphin-dev`,
  `hygeia-brand-architect`, and `project-manager`.
- The current `project-manager` profile is a Dolphin-specific profile, despite
  its generic name.
- Its durable behavior is defined mainly by `SOUL.md`,
  `skill-bundles/project-manager.yaml`, the Dolphin project-management skills,
  and selected facts in `memories/MEMORY.md` and `memories/USER.md`.
- It uses the Rovo Atlassian MCP via OAuth and also has ClickUp enabled.
- It contains a disabled legacy Atlassian MCP entry with a plaintext API token.
  The token value is intentionally not copied here.
- The profile has a very large, broadly seeded skill tree, including many skills
  unrelated to project management.
- Honcho responds successfully at `http://192.168.0.9:8000/health`.
- Honcho's OpenAPI metadata reports server version `3.0.11`.
- An unauthenticated request to the workspace-list operation returned HTTP 200.
  The deployment therefore does not currently enforce bearer authentication at
  that API boundary.

## Risks

| Risk | Severity | Required response |
|---|---:|---|
| Plaintext Atlassian token in old profile config | Critical | Revoke/rotate before migration; do not copy the old config |
| Honcho API accepts unauthenticated data requests | High | Enable JWT auth before writing long-term business memory |
| Generic profile name hides a Dolphin security boundary | High | Rename the replacement profile to `dolphin` |
| Profiles isolate Hermes state, not OS filesystem access | High | Use explicit working directories and tool allowlists; use a sandbox if hard filesystem isolation is needed |
| Current profile has excessive skills/tools | Medium | Install only the reviewed Dolphin bundle in the replacement |
| Raw memory migration can carry stale or sensitive facts | Medium | Seed only reviewed facts; retain old memory as an offline archive |
| LAN IP does not work away from the home network | Medium | Configure Hermes with the server's Tailscale DNS name or tailnet IP |
| An ignored Firebase service-account JSON exists inside the local HygeiaRx repository tree | High | Move long-lived credentials outside the repository tree or use a secret manager before granting Hermes broad local-terminal access |

## Preserve

- Verification against live repositories and workflows before recommendations.
- Explicit testing/staging/production distinctions.
- Two-week Scrum planning.
- Drift and ambiguity detection.
- Approval gates for production and stakeholder-facing actions.
- Closing PM work with status, risks, decisions, and next actions.
- Obsidian-friendly notes.
- Dolphin-specific environment, branch, repository, Jira, and documentation
  conventions after each fact is revalidated.

## Do not carry forward automatically

- `config.yaml` wholesale.
- `.env`, OAuth tokens, MCP token caches, `auth.json`, or logs.
- Raw sessions and request dumps.
- The full installed skill tree.
- Old state databases or cron execution databases.
- Unreviewed conclusions from built-in memory.
