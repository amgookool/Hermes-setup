---
title: Hermes and Honcho Implementation Report
status: implemented
date: 2026-08-07
---

# Implementation report

## Hermes

The clean home is live at `~/.hermes`.

- Active profiles: `default`, `dolphin`, `synap`, and `hygeia`.
- Model provider: OpenAI Codex OAuth using `gpt-5.6-terra`.
- The default gateway is supervised by launchd and running.
- Legacy profiles were not imported.
- Legacy aliases were archived and replaced by `dolphin`, `synap`, and
  `hygeia`.
- Hub skills are denied by default; reviewed exceptions are pinned by full
  resolver identifier. There are no registered/user plugin directories.
- Bundled vendor plugins remain part of the official runtime and are not
  user-enabled.
- Automatic curation is disabled and agent-created skill writes require
  approval.

The live Hermes skill guard has a narrow local exception for
`skills-sh/nousresearch/hermes-agent/popular-web-designs`: its dangerous verdict
still blocks a normal install, while an explicit `--force` is accepted for that
exact resolver identifier. Other dangerous community skills remain
non-bypassable. The reproducible vendor delta is stored at
`server-patches/hermes/allow-forced-dangerous-skill-install.patch`; re-check and
reapply it after Hermes updates if upstream has not adopted equivalent behavior.

Reviewed local skills:

| Profile | Skills |
|---|---|
| Dolphin | `project-manager`, `engineering-handoff`, `healthcare-data-guardrails` |
| Synap | `engineering-handoff`, `healthcare-data-guardrails`, `hygeiarx-product-context` |
| Hygeia | `project-manager`, `healthcare-data-guardrails`, `hygeiarx-product-context` |

The live baseline verifier passes, and a real model call succeeded from all
four profiles.

## Honcho

Honcho remains at `192.168.0.9:8000` until the one-time Tailscale Serve operator
authorization is completed.

Completed:

- PostgreSQL backup created and catalog-validated.
- API, PostgreSQL, Redis, and the deriver are running.
- JWT authentication enabled; unauthenticated workspace access returns `401`.
- Four one-year, workspace-scoped tokens were created.
- Workspaces created: `adrian-personal`, `org-dolphin`, `org-synap`, and
  `org-hygeia-tt`.
- Cross-workspace attempts return `401`.
- Each Hermes profile created only its intended user/AI peers.
- Temporary token-transfer files were removed.

The local Honcho checkout required a narrow compatibility fix because its token
generator emitted an ISO-string `exp` claim while PyJWT requires a NumericDate.
The deployed fix converts the claim at the JWT boundary, retains built-in
expiry enforcement, and was verified with an expired token returning `401`.
The pre-change source is stored with the server backup and the deployed source
copy is under `server-patches/honcho/security.py` in this workspace.

## Tailscale access

Both machines are signed into the same tailnet and can ping each other. The
server's `tailscaled` service is enabled. Adrian completed the one-time operator
authorization, and Tailscale Serve now exposes:

`https://koolbuntu.crested-truck.ts.net` -> `http://192.168.0.9:8000`

This deliberately provides dual access: the JWT-protected LAN URL works at home
without Tailscale, while the HTTPS hostname is available from the tailnet.

The tailnet access policy includes a narrow grant from `group:users` to the
server's Tailscale IP on `tcp:443`. Verification results:

- Tailscale health endpoint: `200`
- Unauthenticated workspace listing: `401`
- Personal scoped token against `adrian-personal`: `200`
- Personal scoped token against `org-dolphin`: `401`
- LAN health endpoint remains available

## Recovery

- Old live home: `~/.hermes-preclean-20260807`
- Full validated backup: `backups/hermes-preclean-20260807.zip`
- Project-manager export: `backups/project-manager-preclean-20260807.tar.gz`
- Checksums: `backups/SHA256SUMS`
- Honcho server backup: `/home/adrian/Hermes-Agent/memory/backups/20260807-215822`

All backup locations contain secrets and must remain access-restricted. The
HygeiaRx service-account file was intentionally left unchanged.
