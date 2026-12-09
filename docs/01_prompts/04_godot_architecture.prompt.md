# Godot architecture

## Required inputs

- `docs/00_intake/intake_questionnaire.md`
- `source.mp4`
- `docs/02_outputs/01_gameplay_reference.md`
- `docs/02_outputs/02_game_design.md`
- `docs/02_outputs/03_mobile_presentation.md`

## Output

`docs/02_outputs/04_godot_architecture.md`

## Instructions

Map Godot scenes, nodes, scripts and resources to their owners. Trace input actions through player movement, collection and construction, then combat and the transition from victory to the next level. Show how the HUD receives updates and when transient state is released.

Define reusable level data with stable IDs, spawns, costs, objectives and next-level selection. Illustrate two distinct entries. Define campaign state ownership, unlock updates, versioned local saves under user://, recovery from missing or invalid data, and save points around victory and suspend/resume. Name targeted headless tests and decisions that merit an ADR.

Deliver a single Markdown document at the declared output path.
