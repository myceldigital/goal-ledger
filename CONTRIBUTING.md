# Contributing

Goal Ledger is designed to stay small, portable, and obvious. Contributions should improve agent behavior without turning the project into a heavy task manager.

## Good Contributions

- Clarify the skill protocol
- Improve safety around deletion, reset, or sensitive data
- Add a small adapter for another agent environment
- Improve examples
- Strengthen validation

## Design Bar

Before opening a pull request, ask:

- Does this make the agent more reliable across sessions?
- Does this preserve plain Markdown as the source of truth?
- Does this keep the ledger readable in under a minute?
- Does this avoid platform lock-in?
- Does this avoid storing sensitive information?

## Local Validation

Run:

```bash
python3 scripts/validate_repo.py
```

## Pull Requests

Keep pull requests focused. If a change modifies the command protocol, update:

- `README.md`
- `skill/SKILL.md`
- `examples/cursor/goal-ledger.mdc`
- `scripts/validate_repo.py` if validation should cover the new behavior
