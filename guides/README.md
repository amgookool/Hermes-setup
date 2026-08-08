# Hermes Agent Guidebook

This guidebook explains how to use Adrian's clean Hermes installation with the
Personal, Dolphin, Synap, and Hygeia profiles and the self-hosted Honcho memory
server.

## Start here

1. [Getting started](01-getting-started.md)
2. [Profiles and company boundaries](02-profiles-and-boundaries.md)
3. [Daily working method](03-daily-workflows.md)
4. [Real-world use cases](04-real-world-use-cases.md)
5. [Memory and Honcho](05-memory-and-honcho.md)
6. [Skills and customization](06-skills-and-customization.md)
7. [Safety and approvals](07-safety-and-approvals.md)
8. [Troubleshooting and recovery](08-troubleshooting-and-recovery.md)
9. [Command reference](09-command-reference.md)

## Current installation at a glance

| Command | Profile | Long-term memory | Primary purpose |
|---|---|---|---|
| `hermes` | Personal/default | `adrian-personal` | Personal coordination |
| `dolphin` | Dolphin | `org-dolphin` | PM and engineering leadership |
| `synap` | Synap Technologies | `org-synap` | Product, IP, engineering, and licensing |
| `hygeia` | Hygeia TT | `org-hygeia-tt` | Sales, onboarding, training, and support |

All profiles currently use OpenAI Codex OAuth with `gpt-5.6-terra`. Honcho is
available at:

- home LAN: `http://192.168.0.9:8000`;
- Tailscale: `https://koolbuntu.crested-truck.ts.net`.

Hermes currently uses the LAN URL. The Tailscale URL is an authenticated remote
alternative, not automatic failover.

## Five rules to remember

1. Choose the profile before discussing company work.
2. Verify current state from repositories and business systems instead of
   treating memory as live truth.
3. Never put patient, prescription, transaction, customer-secret, or credential
   data in prompts or memory.
4. Require explicit approval for production, publishing, financial,
   stakeholder-facing, and destructive actions.
5. Do not install hub skills or third-party plugins into this clean baseline.

