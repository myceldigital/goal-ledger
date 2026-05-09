# Goal Ledger

**A portable `/goal` memory layer for coding agents.**

Goal Ledger gives any compatible AI coding agent a durable, project-local way to track outcomes, focus, blockers, decisions, and completion evidence. It is intentionally small: one skill, one ledger format, one operating protocol.

Most agent memory fails because it is either too vague to execute or too heavy to maintain. Goal Ledger is built around a sharper primitive:

> A goal is not a wish. A goal is an observable outcome, a next action, and evidence that proves completion.

## Why This Exists

Coding agents are excellent at local execution and fragile at durable intent. They forget what the user is trying to achieve, confuse "done" with "attempted", and drift across long-running work.

Goal Ledger fixes that with a simple project file:

```text
.codex/goals.md
```

or, in Cursor projects:

```text
.cursor/goals.md
```

The result is a lightweight operating memory that survives chat resets, agent handoffs, and context churn.

## Features

- `/goal` and `/goals` command-like workflow
- Durable project-local ledger
- Focused goal tracking
- Active, blocked, completed, and decision sections
- Evidence-based completion
- Safe deletion and reset behavior
- Cursor-compatible project rule
- Zero runtime dependencies
- Plain Markdown storage

## Quick Start

### Codex Skill

Copy the skill into your Codex skills directory:

```bash
./scripts/install.sh codex
```

Then invoke it:

```text
Use $goal-ledger to track goals for this project.
```

Examples:

```text
/goal ship the onboarding flow
/goals
/goal focus G1
/goal block G1 waiting for API credentials
/goal done G1
```

### Cursor Rule

Install the Cursor project rule into the current repo:

```bash
./scripts/install.sh cursor
```

Then use the same commands in Cursor Agent chat:

```text
/goal add make checkout resilient to failed payment retries
/goal next
/goals
```

Cursor does not currently support arbitrary custom slash command registration through rules. Goal Ledger emulates the command behavior by teaching the agent to treat `/goal` and `/goals` as command-like triggers.

## Ledger Format

```md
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

## Completed

## Decisions

- 2026-05-09: Treat test output as stronger completion evidence than narrative claims.
```

## Command Reference

| Command | Behavior |
| --- | --- |
| `/goals` | Summarize current focus, active goals, blockers, and completed goals |
| `/goals active` | Show active and blocked goals |
| `/goals completed` | Show completed goals |
| `/goal <text>` | Add a new active goal |
| `/goal add <text>` | Add a new active goal |
| `/goal focus <id>` | Set the focused goal |
| `/goal clear focus` | Clear focus |
| `/goal next` | Show the next action |
| `/goal update <id> <text>` | Update the next action by default |
| `/goal decision <text>` | Record a durable decision |
| `/goal block <id> <reason>` | Move a goal to blocked |
| `/goal unblock <id>` | Move a goal back to active |
| `/goal done <id>` | Complete a goal with evidence |
| `/goal remove <id>` | Confirm, then remove a goal |
| `/goal reset` | Confirm, then reset the ledger |
| `/goal help` | Show compact help |

## Design Principles

**Plain text over platform lock-in.** The ledger is Markdown so people and agents can both read it.

**Evidence over vibes.** A goal is complete when there is observable evidence: files changed, tests passed, commands run, user confirmation, or visible output.

**Small records over ceremony.** The ledger should stay readable in under a minute.

**Latest instruction wins.** Durable memory should guide the agent, not trap the user inside old intent.

**No secrets.** The ledger must never store credentials, private personal data, or sensitive customer information.

## Repository Layout

```text
goal-ledger/
├── docs/                   # Protocol details
├── skill/                  # Codex skill package
├── examples/
│   ├── codex/              # Example .codex/goals.md
│   └── cursor/             # Cursor .mdc rule
├── scripts/
│   ├── install.sh          # Install Codex skill or Cursor rule
│   └── validate_repo.py    # Lightweight repository validation
└── .github/workflows/ci.yml
```

## Validation

Run:

```bash
python3 scripts/validate_repo.py
```

The validator checks the skill frontmatter, UI metadata, examples, install script, and core documentation markers.

## Spec And Examples

- [Protocol](docs/protocol.md)
- [Example session](examples/sessions/onboarding.md)

## Roadmap

- Goal compaction for large ledgers
- Agent handoff summaries
- Optional JSON sidecar for programmatic tooling
- Adapters for additional agent environments
- Tiny TUI for reviewing and editing goals

## Contributing

Goal Ledger should stay small, legible, and agent-portable. See [CONTRIBUTING.md](CONTRIBUTING.md) for contribution guidelines.

## License

MIT. See [LICENSE](LICENSE).
