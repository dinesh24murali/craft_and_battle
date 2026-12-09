# Poco X8 Power playtest

Use this at a playable milestone. Record the build revision, Godot version, Android version, starting save state and level. Mark each check pass, fail or pending. For a failure include the expected result, actual result and shortest reproduction steps.

## Install the debug build

1. Export a debug APK using the project's Android export preset and matching Godot export templates. Keep the build outside the Godot resource tree. For a command-line export see the [Godot CLI guide](https://docs.godotengine.org/en/stable/tutorials/editor/command_line_tutorial.html).
2. Install Android SDK Platform Tools and put `adb` on PATH. Enable USB debugging on the Poco, connect a data cable, unlock the phone and accept the computer's RSA fingerprint. See the [Android Debug Bridge guide](https://developer.android.com/tools/adb).
3. Run `adb devices -l`. Identify the Poco by observing which serial appears when its USB cable is connected. Select its authorized `device` entry. For `unauthorized`, unlock and accept the prompt. For `offline` or a missing phone, reconnect and check the cable and USB permissions.
4. Run `make device-test ANDROID_SERIAL=<Poco-USB-serial> APK=<path-to-debug.apk>` with the actual values. This installs over the existing app and preserves its data on a compatible update. Record install failures, including signing conflicts. Open the game from its launcher icon after successful installation.

## Portrait playthrough

| Check | Action and observation | Result / evidence |
| --- | --- | --- |
| Launch and movement | Hold the Poco in portrait. Start the first level, drag and release near each edge and check for stuck movement, obscured HUD or lost camera framing. | |
| Economy and construction | Note both starting counters. Gather a resource, visit a pad, observe the cost and confirm the expected structure or ally appears. | |
| Combat | Lead allied units to an enemy and observe targeting, hits, unit removal and readable feedback. | |
| Suspend and resume | During combat, press Home and reopen the game. Compare input, camera, audio and state with the agreed lifecycle behavior. | |
| Victory | Complete the objective. Confirm victory triggers once, presents **Next** and stops the encounter as designed. | |
| Campaign | Tap **Next**. Verify the expected level ID, changed encounter and carried or reset values. On a first-level-only build, record the second-level check as pending. | |
| Persistence | Background and reopen after advancing. Relaunch after process exit and compare the selected level, unlocks and saved resources with the design. | |

Record observations in the playable task with the build and device details. An installation alone completes only the install step.
