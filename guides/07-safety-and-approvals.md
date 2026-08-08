# Safety and approvals

## Actions that require explicit approval

Hermes should stop before:

- production deployments or configuration changes;
- publishing documentation, announcements, or marketing;
- updating Jira/Confluence or another external system when only drafting was
  requested;
- deleting files, records, sessions, workspaces, or cloud resources;
- sending stakeholder/customer communications;
- changing pricing, contracts, invoices, or payment behavior;
- making legal, tax, regulatory, or compliance representations;
- broadening access to another organization or data source;
- storing a sensitive or uncertain memory conclusion.

Approval should identify the exact action and target. “Go ahead” should not be
interpreted as permission for unrelated changes.

## Safe prompt controls

Use phrases such as:

```text
Read-only discovery. Do not modify files or external systems.
```

```text
Draft only. Show proposed writes and their targets before requesting approval.
```

```text
Approved only for [exact action] against [exact target]. Stop if scope changes.
```

```text
Use synthetic data. Redact sensitive fields before producing notes or memory.
```

## The `--oneshot` warning

`hermes -z`, `dolphin -z`, `synap -z`, and `hygeia -z` automatically bypass
approval prompts. Treat one-shot mode like an automation interface:

Safe examples:

- summarize a local document;
- classify a non-sensitive list;
- draft text without publishing;
- report repository status read-only.

Unsafe examples:

- deploy to production;
- delete resources;
- publish or message stakeholders;
- run broad autonomous remediation;
- process patient or credential material.

## Healthcare data rule

Use minimum necessary data and prefer synthetic records. Do not place patient,
prescription, medication, coupon/redemption, transaction, or raw support data in
Hermes sessions intended for durable reuse. Never store it in Honcho.

## Secret handling

- Never paste API keys, JWTs, passwords, service-account JSON, or OAuth tokens
  into chat.
- Refer to secret locations or environment-variable names, not values.
- Do not copy `.env`, `auth.json`, or `honcho.json` into repositories.
- Treat backups as credential-bearing and access-restricted.
- Rotate a credential if it appears in output, logs, or version control.

## Environment discipline

Always distinguish:

- **testing** — internal feature validation;
- **staging** — stable external-demo/pre-production validation;
- **production** — customer-impacting and explicitly approval-gated.

Do not infer an environment solely from a branch name; verify workflow and
configuration mappings.

