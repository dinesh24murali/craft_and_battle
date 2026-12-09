# Gameplay tests

Add headless tests in `tests/gameplay/` with names ending in `_test.gd`. Each is a standalone Godot SceneTree script, run with the game project as its resource root. Return a process result with `quit(0)` on success and `quit(1)` on failure. Keep fixtures isolated from player saves.

`make verify` imports the project first, then runs each test in a fresh process. Cover the rules introduced by each playable task, including resource spending, victory, level selection and save restoration. Capture touch and lifecycle observations on the [target device](../verify/android-playtest.md).
