---
title: Side-by-Side Migration Runbook
status: proposed
date: 2026-08-07
---

# Side-by-side migration runbook

Do not delete or overwrite the current Hermes home during this process.

The replacement must satisfy the clean-slate policy in
`06-clean-slate-extension-policy.md`: no unreviewed hub/registry skills, no user-installed
plugins, no legacy local skills, and no automatic skill creation or curation.

## Phase 0 — security gate

- [ ] Revoke the legacy Atlassian API token present in the old
      `project-manager/config.yaml`.
- [ ] Remove or disable the corresponding legacy MCP configuration after the
      token is revoked.
- [ ] Enable JWT authentication on Honcho.
- [ ] Mint scoped JWTs and confirm unauthenticated workspace listing returns
      `401` or `403`.
- [ ] Confirm the Honcho API and deriver worker are both running.
- [ ] Confirm PostgreSQL backup and restore procedures.
- [ ] Move the ignored HygeiaRx Firebase service-account file and any similar
      credentials out of repository trees into an approved secret store.

Stop here until all security-gate items pass.

## Phase 1 — immutable backup

- [ ] Stop profile gateways long enough to obtain consistent Hermes backups.
- [ ] Run a machine-level Hermes backup.
- [ ] Export the existing `project-manager` profile separately.
- [ ] Record checksums for the archives.
- [ ] Store archives outside this Git repository.
- [ ] Verify archives do not expose `.env`, `auth.json`, MCP tokens, or the
      legacy Atlassian token before moving them elsewhere.
- [ ] Restart the existing gateway if the migration will span multiple days.

No backup command should be treated as verified until a test import succeeds in
a temporary Hermes home.

## Phase 2 — clean staging home

Create a staged Hermes home under `staging/hermes-home` or another temporary
location. Use `HERMES_HOME` to keep all setup writes away from `~/.hermes`.

Build the baseline from a blank setup, not `--clone`:

1. Configure the preferred model/provider.
2. Set the default profile identity to personal.
3. Enable only required baseline tools.
4. Configure Honcho against the Tailscale URL.
5. Create `dolphin`, `synap`, and `hygeia` from the clean baseline.
6. Install only each profile's reviewed skills, including the healthcare-data
   guardrails for Dolphin, Synap/HygeiaRx, and Hygeia.
7. Apply the profile-specific SOUL and description templates.
8. Configure organization-specific integrations interactively.
9. Seed only the reviewed memory facts into the matching workspace.
10. Create the first approved Synap-to-Hygeia product dossier as a static,
    versioned handoff artifact—not shared free-form memory.
11. Set `curator.enabled: false`, `skills.guard_agent_created: true`, and
    `skills.write_approval: true` in every profile.
12. Run `scripts/verify_clean_baseline.py` and require a passing result.

## Phase 3 — Honcho mapping

Create one host block per active profile using the current underscore host-key
format:

```text
hermes            -> workspace adrian-personal, AI peer personal
hermes_dolphin    -> workspace org-dolphin, AI peer dolphin
hermes_synap      -> workspace org-synap, AI peer synap
hermes_hygeia     -> workspace org-hygeia-tt, AI peer hygeia
```

Use `templates/honcho/honcho.json.example` as a shape reference only. Let the
Hermes setup flow create the real credential-bearing file, then make reviewed
host-level edits.

## Phase 4 — validation

- [ ] Run the acceptance tests in `03-acceptance-tests.md`.
- [ ] Run `hermes doctor` for the staged default profile.
- [ ] Run the equivalent doctor check for every organization profile.
- [ ] Verify each MCP sees only its intended organization.
- [ ] Verify Honcho writes, queue processing, recall, and workspace isolation.
- [ ] Run a full Dolphin PM scenario without making external changes.

## Phase 5 — cutover

Cutover is a separate, explicitly approved operation:

1. Stop all old gateways.
2. Take a final backup and checksum it.
3. Move the old Hermes home to a dated, read-only archive.
4. Promote the staged Hermes home.
5. Reinstall/restart only the approved profile gateways.
6. Run smoke tests.
7. Keep the old archive until at least two successful working weeks have passed.

For a genuine clean slate, the final cutover may use `hermes uninstall --full`
followed by a fresh official installation. This is performed only after the
backup/import drill and staged acceptance tests. Never import the old backup into
the new live home; it is rollback evidence only.

Do not reuse the old `project-manager` command alias; the replacement is
`dolphin` so the security boundary is visible in normal use.

## Phase 6 — later cleanup

After the retention period and explicit approval:

- Remove stale profiles and aliases.
- Remove old OAuth/token caches.
- Remove the archived Hermes home only after restore evidence exists.
- Review Honcho conclusions and delete any mistakenly shared or stale facts.
