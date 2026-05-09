# Goal Ledger Protocol

This document defines the behavioral contract behind Goal Ledger. Implementations may vary by agent environment, but they should preserve these semantics.

## Core Model

A ledger contains:

- A single focus pointer
- Active goals
- Blocked goals
- Completed goals
- Durable decisions

A goal contains:

- Stable ID
- Human-readable title
- Observable outcome
- Reason
- Next action
- Completion evidence
- Last updated date

## Invariants

- Goal IDs are stable and never renumbered.
- Deletion and reset require explicit confirmation.
- Completion requires evidence.
- The user's latest explicit instruction overrides older ledger state.
- Ledgers must not store secrets or sensitive personal/customer data.
- Plain Markdown is the source of truth.

## Completion Evidence

Valid evidence includes:

- Files changed
- Commands run
- Tests passed
- User confirmation
- Clearly observable application or document output

Invalid evidence includes:

- Agent confidence
- Unverified summaries
- Aspirational claims
- Work that was planned but not performed

## Command Semantics

Commands are command-like natural language triggers. Agents should interpret them case-insensitively.

### Add

`/goal <text>` and `/goal add <text>` create a new active goal. The agent should infer a concise title and fill missing fields when reasonable.

### Focus

`/goal focus <id>` sets the focus pointer. Focus guides future work but does not override the user's latest request.

### Next

`/goal next` returns the next concrete action for the focused goal, or the first active goal if no focus exists.

### Block

`/goal block <id> <reason>` moves a goal to blocked and records the unblock action when clear.

### Complete

`/goal done <id>` and `/goal complete <id>` move a goal to completed only when evidence is available or the user confirms completion.

### Decision

`/goal decision <text>` records durable constraints or choices that should shape future goal execution.

## Response Shape

Goal responses should be compact and operational. Prefer this:

```md
Goal updated.

Focus: G2
Active: G1, G2
Next: Run the focused verification step.
```

Avoid long retrospectives unless the user asks for one.
