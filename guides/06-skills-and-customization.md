# Skills and customization

## Current reviewed skills

### Dolphin

- `project-manager`
- `engineering-handoff`
- `healthcare-data-guardrails`

### Synap

- `engineering-handoff`
- `healthcare-data-guardrails`
- `hygeiarx-product-context`

### Hygeia

- `project-manager`
- `healthcare-data-guardrails`
- `hygeiarx-product-context`

The Personal profile intentionally has no local skill pack.

## Inspect skills

```bash
dolphin skills list
synap skills list
hygeia skills list
```

Expected result: only reviewed hub skills, only intended bundled skills, and
only the reviewed local skills listed above.

## Clean-baseline policy

Do not run `hermes skills install` or `hermes plugins install` casually. Hub
skills are denied by default and admitted only by their full reviewed resolver
identifier.

To add a new skill safely:

1. Define the capability and owning profile.
2. Review its source, tools, network behavior, data access, and write actions.
3. Author or copy it into this setup repository first.
4. Remove embedded credentials and broad instructions.
5. Add explicit approval and data-boundary rules.
6. Test in a staged Hermes home.
7. Add it to the baseline verifier's allowlist.
8. Install only into the required profile.
9. Re-run acceptance and isolation tests.

For a reviewed skill whose scanner findings are understood and whose full
identifier is allowlisted for that verdict, the operator can make the
one-install override explicit:

```bash
hermes skills install <full-identifier> --force --yes
```

`--force` does not suppress the scan report. Review the reported files, lines,
categories, source, and content hash before proceeding.

### Add another reviewed hub skill

1. Run `hermes skills inspect <full-identifier>` and review its source and
   complete scan report.
2. Add the exact identifier recorded in `.hub/lock.json` to
   `ALLOWED_HUB_SKILLS` in `scripts/verify_clean_baseline.py`. Do not allowlist
   only the short skill name.
3. Add the identifier to the reviewed hub exceptions in
   `docs/06-clean-slate-extension-policy.md`.
4. Install it with `hermes skills install <full-identifier> --yes` and rerun
   the baseline verifier.

If Hermes reports `dangerous`, the verifier allowlist alone does not bypass the
installer. Review every finding first. A deliberate exception must also add the
same exact identifier to `FORCE_DANGEROUS_INSTALL_ALLOWLIST` in the maintained
Hermes patch, reapply that patch, and install with `--force --yes`. Never add a
registry, organization, wildcard, or short name to either allowlist.

## Verify the baseline

From this setup workspace:

```bash
cd /Users/adrian/Desktop/hermes-setup
python3 scripts/verify_clean_baseline.py --home /Users/adrian/.hermes
```

Required result:

```text
CLEAN BASELINE: PASS
```

## Persona versus skill

- `SOUL.md` defines who the profile is, its organization, stance, and hard
  boundaries.
- A skill defines a reusable working procedure.
- Honcho stores durable context for one workspace.
- Current truth remains in repositories and business systems.

Do not encode volatile ticket status, secrets, or customer data into a skill.
