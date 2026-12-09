# Verification

Run `make verify` from the repository root for framework and game changes. Framework checks validate the ordered prompt inventory, input availability, output destinations and contributor links, including the README generation sequence.

When `game/project.godot` exists the same target imports it headlessly and executes discovered [gameplay tests](../tests/AGENTS.md). A missing engine or failing test then fails verification. CI provisions a Godot editor only when the project exists. Keep the CI version aligned with the playable toolchain once selected.

Use `make device-test` with the intended USB serial and debug APK at playable milestones. Record the manual results using the [Poco playthrough](android-playtest.md).
