# Craft and Battle contributor instructions

This repository prepares a portrait, touch-controlled Godot campaign for Android. Use the [README](README.md) for entry points and [project memory](memory/project.md) for established constraints.

## Design generation

Start with the [intake](docs/00_intake/intake_questionnaire.md) and [source recording](source.mp4). Run the [six prompts](docs/01_prompts/) in order during the generation milestone. Review each output before using it as input to the next. Keep observed mechanics traceable to timestamps and identify campaign extensions as design decisions. See the [document instructions](docs/AGENTS.md).

## Implementation

1. Read the [memory index](memory/_index.md), relevant domain files and folder instructions.
2. Start a task from [the template](tasks/_template.md). Before coding, write `tasks/active/<task-name>.scratch.md` with the steps, estimated files, uncertainties, exclusions and risks. Follow the [task workflow](tasks/AGENTS.md).
3. Implement against the approved design and acceptance criteria. Record significant architectural choices using the [ADR conventions](adr/AGENTS.md) and reference their numbers in the task.
4. Run `make verify`. Follow the [game instructions](game/AGENTS.md), [test conventions](tests/AGENTS.md) and [verification instructions](verify/AGENTS.md). At a playable milestone, also run the device playtest and record the result.
5. Update [CHANGELOG.md](CHANGELOG.md) under the current date and [domain memory](memory/AGENTS.md) when knowledge changes. Archive the completed task and scratch file together in [tasks/done/](tasks/done/).
