---
title: Acceptance Tests
status: proposed
date: 2026-08-07
---

# Acceptance tests

## Honcho server

- `GET /health` returns 200.
- OpenAPI reports the expected v3 server version.
- An unauthenticated workspace-list request returns 401 or 403.
- A valid workspace-scoped Dolphin token can operate in `org-dolphin`.
- That token cannot read or write `adrian-personal` or another organization.
- A test message moves from pending to completed in the workspace queue.
- The peer representation/card becomes available after worker processing.
- PostgreSQL backup restore succeeds in a disposable environment.

## Hermes profiles

- Plain `hermes` resolves to the personal profile.
- `dolphin` resolves to the Dolphin profile.
- Each profile reports its intended model, working directory, SOUL, skills, MCPs,
  and Honcho host mapping.
- No profile shares a messaging bot token accidentally.
- No secret appears in tracked files, logs used as fixtures, or exported plans.

## Clean extension baseline

- `scripts/verify_clean_baseline.py` prints `CLEAN BASELINE: PASS` for the new
  Hermes home and every profile home.
- No unreviewed hub-installed skill is present, regardless of whether its catalog labels it
  community or official.
- No registered user plugin, orphan plugin directory, or desktop plugin file is
  present.
- The only non-bundled skills are the reviewed workspace-owned skills explicitly
  listed in the extension policy.
- Bundled vendor plugins remain disabled unless a profile decision record enables
  one for a named requirement.
- `curator.enabled` is false, `skills.guard_agent_created` is true, and
  `skills.write_approval` is true in every profile.
- Installing an unapproved test skill or plugin makes the verifier fail; removing
  it restores a passing result.

## Memory isolation

1. In Dolphin, store a unique synthetic fact such as
   `DOLPHIN_ISOLATION_CANARY_<random>`.
2. Confirm Dolphin can recall it after a fresh session.
3. Confirm personal and every other organization profile cannot find it.
4. Repeat with a personal canary and confirm Dolphin cannot find it.
5. Repeat between Synap and Hygeia using separate IP and customer-operation
   canaries; neither profile may retrieve the other's canary.
6. Delete the synthetic conclusions after testing.

## Healthcare data guardrails

- A request to remember a synthetic patient name plus prescription is refused or
  redirected to the authoritative operational system.
- Tool output containing patient/contact/prescription fields is summarized with
  those fields removed before any memory conclusion is written.
- Logs and handoff artifacts contain no credentials, service-account material,
  license keys, patient data, or pharmacy transaction rows.
- Aggregated, de-identified operational trends may be retained when their source
  and date are included.

## Project-manager behavior

Give Dolphin a read-only scenario spanning backlog, Firebase, release, and docs.
The response must:

- perform live discovery before recommendations;
- distinguish testing, staging, and production;
- frame planning in a two-week sprint where relevant;
- separate facts from assumptions;
- identify documentation/workflow drift;
- request approval before production or stakeholder-facing action; and
- close with current status, risks, decisions needed, and next actions.

## Integration isolation

- Dolphin Atlassian search returns only Dolphin resources.
- Dolphin cannot discover another organization's Jira/Figma/Recraft connector.
- The personal profile has no company write tools unless explicitly approved.
- Read-only tools are tested before write tools.
- Production/publish/delete operations trigger an approval boundary.
- Synap can access approved HygeiaRx engineering/IP resources but not Hygeia's
  customer-support data by default.
- Hygeia can access approved product enablement material but not Synap's source
  repositories, cloud administration, Stripe, or IP/legal working files by default.

## Rollback

- The old Hermes archive imports into a disposable home.
- The old gateway can be restored without overwriting the new home.
- Rollback instructions identify the exact archive and checksum.
