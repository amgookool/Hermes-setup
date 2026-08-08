# Real-world use cases

These examples are designed for the current organization boundaries. Replace
placeholder paths and issue identifiers with real ones, but never paste secrets
or sensitive health data.

## Personal: weekly operating review

Run:

```bash
hermes
```

Prompt:

```text
Help me plan next week across my roles. Keep company details at commitment level
only; do not pull operating data into personal memory.

Create a realistic weekly plan with focus blocks, decision deadlines, meeting
preparation, and risks from overcommitment. Identify which follow-up belongs in
Dolphin, Synap, or Hygeia.
```

Useful result: a personal schedule and a routing list without mixing company
memory.

## Dolphin: backlog intake and sprint proposal

Run from the Dolphin repository:

```bash
dolphin
```

Prompt:

```text
Triage the proposed pharmacy reservation feature.

Read-only discovery first: inspect the relevant application/API code, current
documentation, CI workflows, and Jira records if available. Distinguish
testing, staging, and production impacts. Draft a two-week sprint proposal with
stories, dependencies, acceptance criteria, test strategy, documentation work,
release gates, risks, and open decisions. Do not create or edit Jira issues.
Use synthetic data only.
```

## Dolphin: staging release readiness

```text
Assess staging readiness for the current release candidate.

Verify the branch and workflows, test status, configuration drift, migrations,
monitoring, rollback, and user-facing documentation. Do not deploy. Finish with
current status, risks, decisions needed, and next actions.
```

## Dolphin: documentation drift audit

```text
Compare the repository's README, runtime declarations, CI configuration, and
deployment runbooks. Identify contradictions and stale instructions. Draft a
correction plan with evidence and file references; do not edit files yet.
```

## Dolphin: production incident support

```text
Help coordinate this production incident using de-identified facts only.

Build a timeline from provided logs, identify likely failure domains, propose
safe diagnostic checks, define customer-communication checkpoints, and maintain
a decision log. Do not run production writes, restart services, or retain raw
patient/support data without explicit approval.
```

## Synap: HygeiaRx architecture decision

Run:

```bash
synap
```

Prompt:

```text
Prepare an architecture decision for improving offline synchronization in
HygeiaRx.

Inspect the live code and architecture documents. Compare at least three
options across correctness, conflict handling, security, operating cost,
migration risk, observability, and pharmacy connectivity constraints. Recommend
one option with explicit assumptions, an incremental rollout, rollback, and
tests. Do not implement it.
```

## Synap: approved product dossier

```text
Draft version 0.1 of a HygeiaRx product dossier for Hygeia.

Include supported release, approved features, limitations, target pharmacy
types, territory, implementation prerequisites, support boundaries, owner,
approver, and effective date. Exclude code, credentials, security internals,
customer records, patient data, unapproved pricing, and roadmap promises. Mark
the document internal and unapproved.
```

## Synap: engineering packet for Codex

```text
Create a bounded engineering handoff for adding inventory reconciliation
reporting. Verify current behavior first. Include requirements, non-goals,
affected components, tenant isolation, offline behavior, acceptance tests,
rollout, rollback, telemetry, and documentation. Do not write code.
```

## Hygeia: pharmacy onboarding plan

Run:

```bash
hygeia
```

Prompt:

```text
Create a reusable onboarding plan for a Trinidad pharmacy using the current
approved HygeiaRx dossier.

Cover discovery, hardware/network readiness, data preparation, staff training,
pilot operation, go-live criteria, support escalation, and post-launch review.
Use synthetic examples and do not include a real pharmacy's credentials,
patients, prescriptions, or transaction data.
```

## Hygeia: sales meeting preparation

```text
Prepare a discovery agenda for a prospective pharmacy. Use only approved
product claims. Include questions about branches, inventory, connectivity,
dispensing workflow, POS needs, training, decision process, and implementation
timing. Do not invent pricing, promise roadmap features, or make regulatory
claims.
```

## Hygeia: support escalation to Synap

```text
Convert this de-identified support pattern into a Synap product-feedback
handoff. Remove pharmacy identity, user identity, prescriptions, medication
details, and transaction rows. Include frequency, business impact,
reproduction conditions using synthetic data, workaround, evidence quality,
and requested product decision.
```

## Cross-company: controlled release communication

1. In `synap`, create and approve a release dossier.
2. In `hygeia`, prepare training and customer communication from that dossier.
3. Do not ask Hygeia to infer features from source code or Synap memory.
4. Return aggregated implementation feedback through a reviewed artifact.

