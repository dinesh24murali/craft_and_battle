# ADR-0002 · Godot campaign workflow

- **Status:** Accepted
- **Date:** 2026-12-08
- **Deciders:** Project owner

## Context

The project has a short portrait gameplay reference and a named Android test device. The recording ends at victory, leaving campaign and persistence rules open.

## Decision

Retain the file-based workflow from ADR-0001. Use six ordered design prompts grounded in the recording. Prepare a dedicated Godot project root, reusable level data and a headless verification path that can run before scenes exist. Keep deployment and touch playtesting as a separate USB device target.

## Consequences

Contributors can verify the documentation chain on a clean framework checkout. Playable work adds the engine and gameplay tests to that same check. Touch feel, portrait readability and lifecycle behavior still require time on the Poco. Engine and export choices can be revisited when the first playable build is scoped.

## Alternatives considered

Generating the full game specification during conversion would resolve unanswered design questions before reference review. Requiring the phone on every check would prevent contributors and CI from checking the framework independently.

## References

- [Reference intake](../docs/00_intake/intake_questionnaire.md)
- [Original framework decision](0001-use-vibecode-framework.md)
