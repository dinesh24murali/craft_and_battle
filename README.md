# Craft and Battle

A Godot game-development workspace for a portrait Android campaign. The first milestone prepares the design workflow. The 96-second [reference recording](source.mp4) is the starting point for a playable first level and an expandable campaign on the Poco X8 Power.

## Start with the reference

1. From the repository root, run `make scaffold` and `make verify`. The framework requires Make, Bash and Python 3.
2. Review the [intake](docs/00_intake/intake_questionnaire.md) alongside the recording. Add timestamps for observations and record proposed mechanics and unanswered questions in their own sections.
3. During the document-generation milestone, run the prompts below in order. Give your AI tool the prompt and each file listed under **Required inputs**, attaching the video where necessary. Save the single Markdown result under `docs/02_outputs/` using the exact filename shown. Review it before continuing. That directory starts with only its marker.
4. Record accepted architectural decisions in [adr/](adr/) and durable project knowledge in [memory/](memory/_index.md). Use the reviewed delivery plan to open the first playable task.

| Step | Output in `docs/02_outputs/` |
| --- | --- |
| [1. Reference analysis](docs/01_prompts/01_reference_analysis.prompt.md) | `01_gameplay_reference.md` |
| [2. Game and campaign design](docs/01_prompts/02_game_and_campaign_design.prompt.md) | `02_game_design.md` |
| [3. Mobile presentation and controls](docs/01_prompts/03_mobile_presentation_and_controls.prompt.md) | `03_mobile_presentation.md` |
| [4. Godot architecture](docs/01_prompts/04_godot_architecture.prompt.md) | `04_godot_architecture.md` |
| [5. Playable milestones](docs/01_prompts/05_playable_milestones.prompt.md) | `05_delivery_plan.md` |
| [6. Android setup and playtesting](docs/01_prompts/06_android_setup_and_playtesting.prompt.md) | `06_android_playtest.md` |

## Develop and verify

Use `make task NAME=first-level` to open a task. Write its scratch plan before coding, record significant decisions with `make adr SLUG=short-decision`, then verify and archive both task files. See the [contributor instructions](AGENTS.md).

`make scaffold` prepares `game/scenes/`, `game/scripts/`, `game/levels/`, `game/assets/` and `tests/gameplay/` for development. Put the future Godot project at `game/project.godot`. Re-running scaffold preserves existing files.

`make verify` checks the prompt chain and workflow references. Once the project exists, it also imports the project in headless Godot and runs the [gameplay tests](tests/AGENTS.md). Set `GODOT_BIN` to the editor executable if it is outside PATH. CI uses the same target.

For the playable milestone, export a debug APK, then use `make device-test ANDROID_SERIAL=<Poco-USB-serial> APK=<debug-apk>`. The [device playtest](verify/android-playtest.md) covers selecting the phone, installation, a portrait playthrough and recording the result.
