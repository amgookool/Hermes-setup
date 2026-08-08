---
title: Decisions and Inputs Needed
status: open
date: 2026-08-07
---

# Decisions and inputs needed

These inputs are required before implementation, but they do not block the
architecture or preservation work.

## Organizations

For each organization, record:

| Field | Example |
|---|---|
| Safe profile slug | `dolphin` |
| Display name | `Dolphin` |
| Honcho workspace | `org-dolphin` |
| Default working directory | absolute path |
| Jira/Confluence account | OAuth identity, no token value |
| Figma account/team | account/team label |
| Recraft account/project | account/project label |
| Messaging entry point | CLI, Telegram, Discord, etc. |
| Allowed cross-profile summary | high-level commitments only / none |

Initial organization map:

| Profile | Entity/domain | Confirmed role |
|---|---|---|
| `dolphin` | Dolphin Health | Adrian: project manager and lead software engineer |
| `synap` | Synap Technologies LLC, Wyoming | US IP/software owner; HygeiaRx owner |
| `hygeia` | Hygeia, Trinidad and Tobago | Regional sales and operating company for HygeiaRx |

Still needed: Hygeia's exact registered legal name, Synap/Hygeia contract status,
approved territory, and the authoritative system for sales/support records.

For Dolphin, confirm the legal/credential boundary before connecting tools. The
public website names Dolphin Health Inc., while current app-store surfaces name
Agostini's entities as developer/seller. Record which entity owns the product,
repositories, Jira/ClickUp, cloud projects, app-store accounts, and patient/data-
controller obligations.

## Network

- Tailscale MagicDNS hostname or stable `100.x` address for the Honcho server.
- Whether TLS is terminated in front of Honcho. HTTPS is preferred even inside
  the tailnet when practical.
- How the Honcho JWT secret and scoped client tokens will be managed.

## Memory

- Whether to start Honcho with empty workspaces (recommended).
- Which reviewed Dolphin facts in `templates/hermes/dolphin/memory-seed.md`
  remain accurate.
- Whether any old sessions need archival search access. They should not be
  imported into live Honcho by default.

## Entry points

- CLI only for initial validation is recommended.
- Add messaging gateways only after profile, memory, and MCP isolation tests pass.
- If using one chat surface for several profiles, routing must select the profile
  before any memory or tools are loaded.
