---
title: Dolphin Memory Seed
status: requires-revalidation
source: existing-project-manager-profile
---

# Dolphin memory seed

Every fact below must be checked against a live source before it is written to
Honcho. This file intentionally excludes credentials, raw conversations, and
volatile Jira status.

- Dolphin repository root was
  `/Users/adrian/Development/dolphin-development/dolphin-v2`.
- Dolphin PM artifacts were stored under
  `/Users/adrian/Development/dolphin-development/ai-assistants/dolphin-proj-management`.
- Firebase environments were:
  - testing: `dolphin-pet-dev`
  - staging: `dolphin-dev-697e3`
  - production: `dolphin-prod-63baf`
- Branch mapping was `dev -> testing`, `staging -> staging`, and
  `main -> production`.
- The repository was a pnpm monorepo with `apps/`, `packages/`, `emulators/`,
  and `patient_app/`.
- Known documentation drift existed between a Node 20 README and Node 22 package
  declarations.
- Known workflow drift existed: portal testing deployment was disabled and API
  automation covered staging/production only.
- The mobile rewrite targeted the `dolphin_patient` repository and a dedicated
  Cloud Functions API under `packages/api/mobile-functions`, with Firestore
  hidden behind that API.
- Mobile rewrite ADRs belonged under
  `/Users/adrian/Development/dolphin_patient/docs/adr`.
- In Dolphin Jira, the `Area` dropdown represented the guide's technical
  component field.
- Dolphin Atlassian access should use the Rovo OAuth MCP path.
- Aventa Company Admin Portal and Manufacturer Dashboard are separate products
  and their Jira scope must not be conflated.
- Adrian prefers concise responses, two-week Scrum sprints, and
  Obsidian-formatted notes and guides.

Do not seed volatile ticket statuses, deadlines, credentials, or claims that
cannot be reverified.

