# Hermes + Honcho setup workspace

This workspace contains the proposed clean-slate setup for Hermes and the
self-hosted Honcho service at `192.168.0.9:8000`.

For day-to-day operation, start with the
[Hermes Agent Guidebook](guides/README.md).

## Recommendation

Use a side-by-side migration. Keep the current Hermes home untouched until the
new setup passes acceptance tests. Do not clone the current default profile: it
contains accumulated state and broad capabilities that would defeat the clean
slate.

Use these boundaries:

- A Hermes profile answers **which organization owns this context and these
  credentials**.
- A skill answers **what kind of work the agent performs**.
- A Honcho workspace answers **which long-term memories may mix**.
- Jira, Figma, Git, and other source systems remain authoritative for current
  state; Honcho stores durable context, preferences, decisions, and history.

The existing `project-manager` profile is Dolphin-specific. Preserve it as:

1. a `dolphin` Hermes profile for Dolphin data, tools, and memory; and
2. a reusable `project-manager` skill for its verification-first PM behavior.

## Proposed first cut

```text
Hermes default profile: personal
  Honcho workspace: adrian-personal
  Purpose: personal priorities and high-level commitments only

Hermes profile: dolphin
  Honcho workspace: org-dolphin
  Purpose: Dolphin PM, engineering leadership, releases, and documentation

Hermes profile: synap
  Honcho workspace: org-synap
  Purpose: US IP owner, product portfolio, engineering, cloud, brand, and billing

Hermes profile: hygeia
  Honcho workspace: org-hygeia-tt
  Purpose: Trinidad operator, sales, onboarding, training, support, and compliance
```

The same Honcho server can host all workspaces. The workspaces must remain
separate; portable behavior belongs in skills, not shared employer memory.

## Documents

- [Current-state audit](docs/00-current-state-audit.md)
- [Target architecture](docs/01-target-architecture.md)
- [Migration runbook](docs/02-migration-runbook.md)
- [Acceptance tests](docs/03-acceptance-tests.md)
- [Decisions and inputs](docs/04-decisions-and-inputs.md)
- [Organization and product research](docs/05-organization-research.md)
- [Clean-slate extension policy](docs/06-clean-slate-extension-policy.md)
- [Existing extension inventory](docs/07-extension-inventory.md)
- [Implementation report](docs/08-implementation-report.md)
- `scripts/preflight.sh`: read-only local/Honcho preflight checks
- `scripts/verify_clean_baseline.py`: verifies that only explicitly reviewed
  hub skills remain and that no user plugins are present

## Templates

- `templates/honcho/honcho.json.example`: redacted multi-workspace client map
- `templates/hermes/project-manager/SKILL.md`: preserved PM behavior
- `templates/hermes/dolphin/SOUL.md`: Dolphin-specific identity and guardrails
- `templates/hermes/dolphin/profile.yaml`: profile description
- `templates/hermes/dolphin/memory-seed.md`: reviewed seed facts, not raw history
- `templates/hermes/synap/`: US IP-owner profile templates
- `templates/hermes/hygeia/`: Trinidad operator profile templates
- `templates/hermes/healthcare-data-guardrails/`: memory and data-safety policy

No live credentials or server data belong in this repository.
