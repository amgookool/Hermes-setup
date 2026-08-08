---
name: engineering-handoff
description: Convert product, operations, and design work into bounded engineering packets for Claude Code or Codex, then validate returned implementation evidence without making Hermes the primary coding agent.
---

# Engineering handoff

Produce a packet containing:

- business objective and user outcome;
- source issue/document/design references;
- verified current behavior;
- requirements and explicit non-goals;
- environment and data-migration impact;
- security/privacy constraints;
- acceptance criteria and required tests;
- rollout, rollback, documentation, and observability needs; and
- unresolved decisions owned by Adrian or another stakeholder.

After implementation, require evidence covering changed behavior, tests,
security checks, known limitations, release impact, and documentation updates.
Hermes updates operational artifacts only after Adrian approves the result.

