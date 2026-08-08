# Memory and Honcho

## What Honcho is for

Honcho provides durable context across sessions. Good memory candidates include:

- stable preferences;
- durable organization roles and boundaries;
- approved decisions with source and date;
- recurring working conventions;
- long-lived project constraints;
- lessons that remain useful after the current ticket closes.

Honcho is not the authoritative system for:

- current Jira status;
- source code or branch state;
- customer records;
- contracts and invoices;
- production configuration;
- clinical/prescription data;
- credentials or secret material.

## Workspace isolation

| Profile | Honcho workspace |
|---|---|
| Personal | `adrian-personal` |
| Dolphin | `org-dolphin` |
| Synap | `org-synap` |
| Hygeia | `org-hygeia-tt` |

Workspace-scoped JWTs enforce these boundaries. A profile cannot use its token
to access another workspace.

## Check memory status

```bash
hermes memory status
dolphin memory status
synap memory status
hygeia memory status
```

Each should report provider `honcho`, installed, and available.

## Ask before remembering

Useful prompt:

```text
Before storing anything as durable memory, show the proposed conclusion, its
source, date, organization, expected lifetime, and why it is safe to retain.
Do not store it until I approve.
```

The current configuration requires approval for memory/skill writes where
supported. Still review the content—technical enforcement does not replace data
judgment.

## Never retain

- patient/customer identity and contact information;
- diagnoses, prescriptions, medication history, or treatment data;
- coupon/redemption identifiers or transaction rows;
- support transcripts containing sensitive data;
- credentials, tokens, API keys, service-account contents, or license keys;
- volatile task status that should be read from the source system;
- draft legal/tax statements presented as executed truth.

## Safe memory examples

Good:

```text
Adrian prefers two-week sprint planning for Dolphin and wants PM outputs to end
with status, risks, decisions needed, and next actions. Source: user-approved
working convention, 2026-08-07.
```

Bad:

```text
Patient Jane Doe at Pharmacy X takes [medication] and had transaction [ID].
```

## Connectivity

- LAN: `http://192.168.0.9:8000`
- Tailscale HTTPS: `https://koolbuntu.crested-truck.ts.net`

At home, the LAN endpoint works without the Tailscale client. Outside the home
network, connect Tailscale and use the HTTPS hostname. Hermes currently points
to the LAN endpoint; there is no automatic endpoint failover.

