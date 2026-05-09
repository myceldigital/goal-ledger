# Example Session

```text
User:
/goal ship the onboarding flow so new users reach the dashboard after signup

Agent:
Goal updated.

Focus: G1
Active: G1
Next: Identify the onboarding success path and add verification for reaching the dashboard.
```

The ledger now contains:

```md
# Goals

Focus: G1
Last Updated: 2026-05-09

## Active

- [ ] G1: Ship onboarding flow
  - Outcome: New users reach the dashboard after signup.
  - Why: Activation depends on completing onboarding successfully.
  - Next: Identify the onboarding success path and add verification for reaching the dashboard.
  - Evidence: Onboarding verification passes and the dashboard loads after signup.
  - Updated: 2026-05-09

## Blocked

## Completed

## Decisions
```

Later:

```text
User:
/goal decision use Playwright output as completion evidence for onboarding

Agent:
Goal updated.

Focus: G1
Active: G1
Next: Add or run the Playwright onboarding verification.
```

Then:

```text
User:
/goal done G1

Agent:
I do not yet have evidence that G1 is complete. Run the onboarding verification or confirm that the dashboard loads after signup?
```

After tests pass:

```text
User:
/goal done G1

Agent:
Goal updated.

Focus: none
Active: none
Next: No active goals.
```
