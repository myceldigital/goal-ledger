---
name: goal-ledger
description: Provide a durable /goal and /goals workflow for any agent using a project-local goal ledger. Use when the user invokes /goal or /goals, asks to create, track, focus, block, unblock, complete, remove, reset, or summarize goals, or wants persistent agent memory for an ongoing project outcome across turns or sessions.
---

# Goal Ledger

## Overview

Use this skill to emulate a Codex-style `/goal` feature for any agent. Treat goals as durable operating memory: the user's intended outcome, current state, next action, evidence of completion, and decisions that should steer future work.

This skill does not create a native slash command. It defines how an agent should respond when a user types `/goal` or `/goals`, or asks for equivalent goal management in natural language.

## Storage

Use a project-local ledger at `.codex/goals.md` by default.

If the host environment already has a preferred agent metadata directory, use that instead:

- Cursor: `.cursor/goals.md`
- Codex or generic repo: `.codex/goals.md`
- No repository or no writable project directory: keep the ledger in the conversation and offer to create a file once a writable location is available.

Create the ledger only when a goal command needs it or when substantial work clearly changes goal state. Initialize it exactly as:

```md
# Goals

Focus: none
Last Updated: YYYY-MM-DD

## Active

## Blocked

## Completed

## Decisions
```

Use ISO dates. Preserve user-written wording unless the user asks for clarification, rewriting, or cleanup.

## Goal Record Format

Active and blocked goals use this format:

```md
- [ ] G1: Goal title
  - Outcome: The observable end state.
  - Why: The user value or project reason.
  - Next: The next concrete action.
  - Evidence: What would prove the goal is complete.
  - Updated: YYYY-MM-DD
```

Completed goals use this format:

```md
- [x] G1: Goal title
  - Completed: YYYY-MM-DD
  - Evidence: Brief completion evidence.
```

Decisions use this format:

```md
- YYYY-MM-DD: Decision or constraint that affects one or more goals.
```

Keep records compact. A useful ledger should be readable in under a minute.

## Command Grammar

Interpret commands case-insensitively. Accept either `/goal` or `/goals`.

- `/goals`: summarize the current ledger.
- `/goals active`: list active and blocked goals only.
- `/goals completed`: list completed goals only.
- `/goal <text>`: add `<text>` as a new active goal.
- `/goal add <text>`: add `<text>` as a new active goal.
- `/goal focus <id>`: set `Focus: <id>` if the goal exists and is not completed.
- `/goal clear focus`: set `Focus: none`.
- `/goal next`: show the next action for the focused goal, or the highest-priority active goal if no focus is set.
- `/goal update <id> <text>`: update the goal's `Next` field unless the user explicitly names another field.
- `/goal decision <text>`: append a decision to `## Decisions`.
- `/goal block <id> <reason>`: move the goal to `## Blocked` and set `Next` to the unblock action if one is clear.
- `/goal unblock <id>`: move the goal from `## Blocked` to `## Active`.
- `/goal done <id>`: move the goal to `## Completed`.
- `/goal complete <id>`: same as `/goal done <id>`.
- `/goal remove <id>`: ask for confirmation before deleting the goal.
- `/goal reset`: ask for confirmation before clearing the ledger.
- `/goal help`: show a compact command list.

If a command is malformed, explain the closest valid command and ask at most one clarifying question.

## Adding Goals

When adding a goal:

- Assign the next unused numeric ID: `G1`, `G2`, `G3`, and so on.
- Derive a concise title from the user's text.
- Fill `Outcome`, `Why`, `Next`, and `Evidence` from the user's text when possible.
- Use `TBD` for one genuinely unknowable field, then ask one concise follow-up.
- Set `Updated` and `Last Updated` to today's date.
- If `Focus: none`, make the new goal the focus.

Prefer useful inference over interrogation. Do not ask the user to fill a template unless the request is too vague to form an actionable goal.

## Completing Goals

Before marking a goal complete, compare recent work with the goal's `Evidence` field.

- If completion is clear, move the goal to `## Completed`.
- If completion is plausible but not proven, ask whether to mark it complete.
- If the goal is only partially satisfied, update `Next` with the remaining concrete action.

Completion evidence must come from files changed, commands run, tests passed, user confirmation, or clearly observable output. Do not invent completed work.

## Normal Agent Work

At the start of a substantial coding, research, planning, or debugging task, read the ledger if it exists. Use it silently as context unless it changes the answer.

Goal state should influence work in these ways:

- Respect the focused goal when choosing between reasonable paths.
- Surface conflicts between the user's latest request and active goals.
- Update the ledger when the user's request creates, changes, blocks, or completes a goal.
- Keep the goal's `Next` field aligned with reality after meaningful progress.
- Do not force goal management into small, unrelated answers.
- The user's latest explicit instruction always wins over older goal state.

If a blocker appears, record it in `## Blocked` and keep moving on the best available unblock path when possible.

## Safety

- Never delete or reset goals without explicit confirmation.
- Never rewrite the whole ledger when a small edit will do.
- Preserve IDs forever; do not renumber after deletion or completion.
- Do not store secrets, credentials, private personal data, or sensitive customer information in the ledger.
- If the ledger conflicts with repository state, trust repository state and update the ledger or ask the user.

## Response Contract

For goal-changing commands, respond compactly:

```md
Goal updated.

Focus: G2
Active: G1, G2
Next: Run the focused verification step.
```

For `/goals`, use:

```md
Focus: G2

Active
- G1: Title - Next action
- G2: Title - Next action

Blocked
- G3: Title - Blocker

Completed
- G0: Title - Completion evidence
```

Omit empty sections. Keep responses brief and operational.
