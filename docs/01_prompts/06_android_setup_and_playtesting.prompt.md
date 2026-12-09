# Android setup and playtesting

## Required inputs

- `docs/00_intake/intake_questionnaire.md`
- `source.mp4`
- `docs/02_outputs/01_gameplay_reference.md`
- `docs/02_outputs/02_game_design.md`
- `docs/02_outputs/03_mobile_presentation.md`
- `docs/02_outputs/04_godot_architecture.md`
- `docs/02_outputs/05_delivery_plan.md`

## Output

`docs/02_outputs/06_android_playtest.md`

## Instructions

Write the steps from a clean machine to a debug build running on the Poco X8 Power. Specify the chosen Godot version, matching export templates, compatible JDK and Android SDK components, editor paths, export preset and debug signing prerequisites. Provide commands, expected results and recovery steps for missing tools, templates or failed exports.

Cover USB debugging and RSA authorization, identifying the phone by serial and handling offline or ambiguous targets. Use `make device-test ANDROID_SERIAL=<serial> APK=<debug-apk>` for installation. Give a repeatable portrait playthrough covering touch, readability, camera, resources, construction, combat, victory, **Next** and suspend/resume against the agreed save rules. Include a results form for build, device, expected/actual behavior and reproduction steps. Identify any steps awaiting a device run.

Deliver a single Markdown document at the declared output path.
