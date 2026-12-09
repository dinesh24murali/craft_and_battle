# Godot campaign framework

**Status:** done
**Created:** 2026-12-08
**ADR refs:** ADR-0001, ADR-0002

## Goal

Prepare the reference-to-design workflow for a portrait Godot campaign on Android. The approved milestone delivers the framework ahead of design generation and playable development.

## Acceptance criteria

- [x] Seed the intake from the recording and provide six ordered prompts with resolvable inputs and one Markdown output apiece.
- [x] Align instructions, templates, layout, Make targets and CI with the campaign workflow.
- [x] Verify the framework on its own and exercise the conditional game and device workflows.
- [x] Preserve the source recording, leave the output marker alone and archive this task and its scratch plan.

## Dependencies

Approved conversion plan, `memory/project.md`, `source.mp4` and ADR-0001.

## Files expected to change

See the corresponding scratch plan for the file groups and verification scope.

## Verification results

- Recreated the documented layout in a temporary checkout and reran scaffold successfully. The output directory contains only its marker.
- Ran `make verify` on the framework and rejected a future input, a changed output destination and a broken workflow link in isolated copies.
- Ran the conditional verification path with the CI-pinned Godot 4.6.3 editor, an empty project, a passing gameplay test and a deliberately failing test. Failure propagated to Make.
- Exercised the device script with simulated USB targets, including multiple devices, unauthorized and offline states, a mismatched wireless serial and a missing APK. Confirmed the install command selected the requested serial.
- The local device target reports missing Android SDK Platform Tools. Actual USB authorization, APK installation and portrait playthrough await a playable build and a connected Poco. CI commands were exercised locally.
