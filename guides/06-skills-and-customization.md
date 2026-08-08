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

Expected result: zero hub-installed skills, zero bundled skills enabled, and
only the reviewed local skills listed above.

## Clean-baseline policy

Do not run `hermes skills install` or `hermes plugins install` casually. The
installation deliberately excludes skills from skills.sh, ClawHub, LobeHub,
GitHub, and other registries.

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

