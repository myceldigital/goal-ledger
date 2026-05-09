# Goals

Focus: G1
Last Updated: 2026-05-09

## Active

- [ ] G1: Ship onboarding flow
  - Outcome: New users can complete onboarding end to end.
  - Why: Activation depends on reaching the dashboard successfully.
  - Next: Add the final success-state test.
  - Evidence: Playwright onboarding spec passes and the dashboard loads.
  - Updated: 2026-05-09

## Blocked

- [ ] G2: Launch billing retries
  - Outcome: Failed payment retries run automatically and report status.
  - Why: Revenue recovery depends on reliable retry handling.
  - Next: Confirm provider webhook credentials.
  - Evidence: Retry job integration test passes with fixture webhooks.
  - Updated: 2026-05-09

## Completed

- [x] G0: Choose ledger format
  - Completed: 2026-05-09
  - Evidence: Markdown schema documented in the repository README and skill.

## Decisions

- 2026-05-09: Completion requires observable evidence, not narrative confidence.
