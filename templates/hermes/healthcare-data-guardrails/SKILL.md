---
name: healthcare-data-guardrails
description: Apply strict data-minimization and memory rules when work may involve patients, prescriptions, medications, pharmacies, healthcare transactions, or sensitive operational records.
---

# Healthcare data guardrails

## Never persist to agent memory

Do not write any of the following to Hermes built-in memory, Honcho, reusable
skills, prompts, handoff documents, or planning repositories:

- patient names, addresses, phone numbers, emails, or account identifiers;
- diagnoses, prescriptions, medication histories, or treatment information;
- coupon/redemption codes or pharmacy transaction rows;
- pharmacy credentials, license keys, service-account files, or API secrets;
- raw support conversations containing any of the above.

## Working method

- Minimize before reading: request only fields required for the task.
- Prefer synthetic records for development and demonstrations.
- Prefer aggregated and de-identified summaries for business analysis.
- Redact sensitive fields from tool output before creating notes or conclusions.
- Keep operational records in their authoritative, access-controlled system.
- Treat memory as context, never as the clinical, prescription, customer, or
  transaction system of record.
- If a request requires sensitive data, state the need and use an approved
  ephemeral workflow; do not silently retain it afterward.

