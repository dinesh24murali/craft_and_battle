# Craft and Battle intake

## Project constraints

| Field | Starting point |
| --- | --- |
| Reference | [source.mp4](../../source.mp4), about 96 seconds, 392 × 850 pixels |
| Engine and platform | Godot for Android |
| Play orientation and input | Portrait, touch movement and touch HUD controls |
| Target device | Poco X8 Power, debug build tested over USB |
| Campaign goal | Deliver a playable first level and support more levels with reusable level definitions. Use a second playable level to exercise progression. |

## Timestamped observations

Times are approximate playback positions. Add a row for each new observation.

| Time | What is visible | Detail to check in the analysis |
| --- | --- | --- |
| 00:00–00:05 | Two resource counters appear at the upper right. Marked construction pads sit on the sandy playfield. A black strip above the playfield contains “Show more” and a speaker control. | Identify the recording player chrome separately from the gear and counters inside the game. |
| 00:20–00:35 | A blue structure stands near blue and red units. Units meet near the edge of the sand. | Trace the counter changes and the sequence of construction and combat. |
| 01:25–01:36 | Blue units approach red units. The playfield darkens under “You Win” and a green **Next** button. | Record the last visible frame and whether it shows a transition. |

## Proposed design decisions

| Proposal | Why consider it | Decision status |
| --- | --- | --- |
| Use a reusable level definition for a second encounter. | Exercise the expandable campaign without duplicating the first level. | Campaign goal approved. Data fields and encounter design open. |
| Let **Next** advance to a newly unlocked level. | Give the victory screen a playable continuation. | Proposed. Confirm unlock and end-of-campaign behavior. |

Add proposals for resource costs, combat tuning, camera behavior and original assets here as they are developed. Identify the decision owner or accepted ADR when resolved.

## Open questions

- Which touch gestures move the player, and which actions trigger on proximity?
- What are the exact construction costs, spawning rules, victory trigger and loss or retry conditions?
- How should successive levels differ? What unlocks each level, and can completed levels be replayed?
- What should survive backgrounding, process restart and replay? When should local progress be saved?
- Which Godot and Android toolchain versions will the playable build use? Record the device OS, USB authorization and first verified build when tested.
