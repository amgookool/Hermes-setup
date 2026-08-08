---
title: Target Architecture
status: proposed
date: 2026-08-07
---

# Target architecture

```text
                         Adrian
                            |
             portable working-style skill
                            |
       +----------------+----------------+----------------+
       |                |                |                |
   personal          dolphin           synap            hygeia
       |                |                |                |
adrian-personal    org-dolphin      org-synap      org-hygeia-tt
       |                |                |                |
 personal tools    Dolphin tools    IP/product tools  TT ops tools
```

## Boundary rules

1. Create one Hermes profile per organization or credential owner.
2. Give each organization its own Honcho workspace.
3. Use the same user peer name (`adrian`) in each workspace, but do not use a
   shared cross-employer workspace.
4. Give each profile its own AI peer (`personal`, `dolphin`, and so on).
5. Put reusable behavior in skills and copy those skills into approved profiles.
6. Keep the personal profile's company knowledge at the commitment level only:
   project name, responsibility, and next high-level action. Do not store
   proprietary details there.
7. Keep current status in authoritative systems. Honcho may remember what a Jira
   issue means, but Jira supplies its current status.

## Capability matrix

| Profile | Core skills | Default integration scope |
|---|---|---|
| Personal | working style, planning | Calendar/notes; no employer writes |
| Dolphin | project manager, engineering handoff, release/incident governance, healthcare guardrails | Dolphin Jira/Confluence, ClickUp, repos, Figma, approved operational tools |
| Synap | portfolio/product strategy, engineering handoff, IP/brand stewardship, healthcare guardrails | Synap repos, cloud/product docs, Figma/Recraft, approved billing/licensing tools |
| Hygeia | sales operations, onboarding, training, support, product dossier, healthcare guardrails | Hygeia CRM/tasks/docs and approved customer-operations tools |

## Profile design

### `default` / personal

- Personal planning and cross-role prioritization.
- No write access to employer Jira/Figma instances by default.
- Honcho workspace: `adrian-personal`.
- May store high-level commitments, not employer artifacts.

### `dolphin`

- Replacement for the old `project-manager` profile.
- Honcho workspace: `org-dolphin`.
- Explicit Dolphin repository working directory.
- Rovo OAuth for Atlassian; no legacy token-based Atlassian MCP.
- Reviewed project-management skill bundle only.
- Supports Adrian's PM and lead-software-engineer responsibilities, but Hermes
  prepares engineering briefs and validates delivery while Claude Code and Codex
  remain the primary code-writing systems.
- Applies healthcare data guardrails because Dolphin handles medication searches,
  prescription discount eligibility, pharmacies, doctors, and patient-related
  interactions.

### `synap`

- Represents Synap Technologies LLC, the Wyoming US intellectual-property and
  software holding company.
- Honcho workspace: `org-synap`.
- Owns product strategy, source code, architecture, cloud infrastructure,
  security, trademarks, brand, licensing, and billing context for HygeiaRx and
  other Synap products such as IsleStudy.
- May hold durable product and architecture decisions, but never secrets,
  credentials, production customer records, or patient data.
- Treats contracts, tax positions, transfer pricing, and settlement amounts as
  adviser-controlled records—not model memory or model-generated truth.

### `hygeia`

- Represents the Trinidad and Tobago operating company.
- Honcho workspace: `org-hygeia-tt`.
- Owns regional sales, marketing, pharmacy onboarding, training, support,
  implementation, territory operations, and local regulatory execution.
- Uses an approved, versioned HygeiaRx product dossier for product facts. It does
  not become the owner of Synap source code, trademarks, cloud credentials, or
  product IP merely because it sells and supports the product.
- Customer and pharmacy context stays in `org-hygeia-tt`. Patient-level or
  prescription-level data is excluded from Honcho entirely.

### Synap–Hygeia handoff

Do not merge the two workspaces. Their relationship is close, but the legal and
operating responsibilities differ. Exchange explicit, reviewable artifacts:

```text
Synap -> Hygeia
approved product dossier, release notes, pricing/packaging, enablement material,
known limitations, support escalation instructions

Hygeia -> Synap
aggregated market feedback, de-identified support trends, feature requests,
onboarding friction, approved service/cost reports
```

Each handoff records source, owner, effective date, confidentiality, and approval
status. Avoid automatic cross-workspace memory replication.

### Additional organizations

- Repeat the `dolphin` pattern with independent credentials, skills, SOUL, and
  Honcho workspace.
- Do not clone an employer profile to create another employer profile. Start
  from the clean baseline and add only approved capabilities.

## Honcho defaults

Recommended starting values:

| Setting | Value | Reason |
|---|---|---|
| Recall mode | `hybrid` | Automatic continuity with explicit tools available |
| Write frequency | `async` | Durable writes without blocking every turn |
| Session strategy | `per-repo` for org work, `global` for personal | Stable project scoping without one giant employer session |
| Context tokens | `2000` | Bounded injection while the system is being evaluated |
| Dialectic reasoning | `low` | Useful synthesis with controlled cost |
| Dialectic cadence | `3` | Avoid an extra reasoning call on every turn |
| Dialectic depth | `1` | Establish baseline quality and latency first |
| Observation | directional defaults | Builds both user and profile-specific AI representations |

Tune only after measuring recall quality, queue latency, and token use.

## Honcho network and auth

- Prefer a Tailscale MagicDNS hostname or stable tailnet IP in `baseUrl`; do not
  configure the laptop with `192.168.0.9` if it must work away from home.
- Keep port 8000 private to LAN/tailnet interfaces.
- Enable Honcho `AUTH_USE_AUTH=true` and configure `AUTH_JWT_SECRET`.
- Mint a workspace-scoped JWT per Hermes profile/workspace where practical.
- Store each local JWT in the relevant Hermes Honcho host block. Never commit
  the real `honcho.json`.
- Back up PostgreSQL separately from Hermes. Hermes profile backups do not back
  up the Honcho database.

## Integration naming

Use names that encode both system and organization:

```text
atlassian_dolphin
figma_dolphin
recraft_dolphin
clickup_dolphin

github_synap
figma_synap
recraft_synap
stripe_synap

crm_hygeia
clickup_hygeia
figma_hygeia

atlassian_<org>
figma_<org>
recraft_<org>
```

Prefer OAuth when the integration supports it. Expose only required MCP tools,
and require approval for destructive, production, publishing, and
stakeholder-facing operations.

## Healthcare data boundary

Neither Hermes built-in memory nor Honcho should store patient names, contact
details, prescriptions, diagnoses, medication histories, coupon/redemption IDs,
pharmacy transaction records, or support transcripts containing those fields.
Use synthetic records for engineering and aggregated/de-identified trends for
planning. Live operational systems remain the source of truth.

## Filesystem and secret boundary

Hermes profiles isolate Hermes state and credentials, but they do not inherently
prevent the local terminal backend from reading other directories owned by the
same macOS user. Before enabling Synap/HygeiaRx repository tools:

- move service-account JSON and other long-lived secrets outside repository trees;
- inject secrets only into the process that needs them;
- prefer a container/sandbox with explicit mounts for routine Hermes work; and
- never mount another organization's project directory into that environment.
