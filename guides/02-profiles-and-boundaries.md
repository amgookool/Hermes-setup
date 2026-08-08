# Profiles and company boundaries

A Hermes profile is a security and context boundary—not merely a different
personality.

## Personal/default

Command: `hermes`

Use for:

- personal priorities and weekly planning;
- high-level commitments across roles;
- private notes that do not contain company operating detail;
- deciding which organization profile should handle a task.

Do not use it as a universal company workspace. Move into the matching profile
before reading or writing company material.

## Dolphin

Command: `dolphin`

Use for Adrian's Dolphin project-manager and lead-software-engineer work:

- intake and backlog governance;
- two-week sprint planning;
- release and environment readiness;
- architecture and implementation planning;
- documentation and workflow drift;
- engineering handoffs to Claude Code or Codex;
- onboarding and operational readiness.

Its PM behavior is verification-first and ends management work with status,
risks, decisions needed, and next actions.

Never store patient identity, contact details, diagnoses, prescriptions,
medication history, coupon/redemption identifiers, or pharmacy transaction rows
in Hermes or Honcho.

## Synap Technologies

Command: `synap`

Use for the US IP-owning company:

- HygeiaRx product strategy and roadmap;
- source code, architecture, cloud, and security planning;
- product IP and brand stewardship;
- licensing and regional-operator enablement;
- product documentation and versioned release dossiers;
- billing/Merchant-of-Record operational planning;
- engineering handoffs.

Legal, tax, transfer-pricing, and settlement material must distinguish working
drafts from executed or adviser-approved records.

## Hygeia

Command: `hygeia`

Use for the Trinidad and Tobago operating company:

- pharmacy sales and market development;
- customer onboarding and training;
- implementation coordination;
- customer support and escalation;
- approved marketing communication;
- local operations and regulatory execution;
- aggregated market feedback to Synap.

Hygeia should use the latest Synap-approved HygeiaRx dossier. It should not
access source code, cloud administration, Stripe, security internals, or
privileged Synap files by default.

## Crossing an organization boundary

Do not ask one profile to remember another company's raw context. Use an
explicit, reviewed handoff artifact.

Example Synap-to-Hygeia flow:

1. In `synap`, create a versioned product dossier containing approved features,
   limitations, release compatibility, territory, owner, and approver.
2. Review and approve the dossier outside the agent.
3. Place the approved, non-secret artifact where the Hygeia profile may read it.
4. In `hygeia`, use that artifact for sales, onboarding, and training.
5. Return only aggregated, de-identified market feedback to Synap.

Never use shared free-form memory as an intercompany integration.

