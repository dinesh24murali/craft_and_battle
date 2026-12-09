"""Check the prompt handoffs and repository-relative workflow references."""

import re
from pathlib import Path
from urllib.parse import urlsplit


ROOT = Path(__file__).resolve().parents[2]
INTAKE = "docs/00_intake/intake_questionnaire.md"
RECORDING = "source.mp4"
# This is the document-generation contract. Outputs may be absent until generation.
STEPS = [
    ("01_reference_analysis", "01_gameplay_reference"),
    ("02_game_and_campaign_design", "02_game_design"),
    ("03_mobile_presentation_and_controls", "03_mobile_presentation"),
    ("04_godot_architecture", "04_godot_architecture"),
    ("05_playable_milestones", "05_delivery_plan"),
    ("06_android_setup_and_playtesting", "06_android_playtest"),
]


def section(document, heading):
    parts = re.split(rf"^## {heading}\s*$", document, flags=re.MULTILINE)
    if len(parts) != 2:
        raise ValueError(f"expected one '{heading}' section")
    return re.split(r"^## ", parts[1], maxsplit=1, flags=re.MULTILINE)[0].strip()


def check_prompts():
    folder = ROOT / "docs/01_prompts"
    expected = [folder / f"{prompt}.prompt.md" for prompt, _ in STEPS]
    if sorted(folder.glob("*.md")) != expected:
        raise ValueError("docs/01_prompts must contain the six ordered prompts in the README")
    for name in (INTAKE, RECORDING):
        if not (ROOT / name).is_file() or not (ROOT / name).stat().st_size:
            raise ValueError(f"missing or empty input: {name}")
    if not (ROOT / "docs/02_outputs/.gitkeep").is_file():
        raise ValueError("missing docs/02_outputs/.gitkeep")

    earlier_outputs = set()
    readme = (ROOT / "README.md").read_text()
    rows = [line for line in readme.splitlines() if "](docs/01_prompts/" in line]
    if len(rows) != len(STEPS):
        raise ValueError("README generation table must include all six prompts")
    for path, (_, output), row in zip(expected, STEPS, rows):
        output_file = f"docs/02_outputs/{output}.md"
        if f"]({path.relative_to(ROOT)})" not in row or f"`{output}.md`" not in row:
            raise ValueError(f"README prompt order or destination disagrees with {path.name}")
        document = path.read_text()
        try:
            inputs = []
            for line in section(document, "Required inputs").splitlines():
                entry = re.fullmatch(r"- `([^`]+)`", line)
                if not entry:
                    raise ValueError(f"invalid input declaration: {line}")
                inputs.append(entry[1])
            if len(set(inputs)) != len(inputs) or not {INTAKE, RECORDING}.issubset(inputs):
                raise ValueError("declare the intake and recording once each")
            unknown = set(inputs) - {INTAKE, RECORDING} - earlier_outputs
            if unknown:
                raise ValueError(f"unavailable prerequisite: {sorted(unknown)}")
            if section(document, "Output") != f"`{output_file}`":
                raise ValueError(f"expected one Markdown output at {output_file}")
        except ValueError as error:
            raise ValueError(f"{path.name}: {error}") from error
        earlier_outputs.add(output_file)


def check_workflow():
    makefile = (ROOT / "Makefile").read_text()
    targets = set(re.findall(r"^([a-z][a-z-]*):", makefile, re.MULTILINE))
    for script in re.findall(r"^\s*@(?:bash|python3) (\S+)", makefile, re.MULTILINE):
        if not (ROOT / script).is_file():
            raise ValueError(f"Makefile references missing script {script}")

    documents = [
        "AGENTS.md", "README.md", INTAKE, "docs/AGENTS.md", "game/AGENTS.md",
        "tests/AGENTS.md", "verify/AGENTS.md", "verify/android-playtest.md",
        "tasks/AGENTS.md", "memory/AGENTS.md", "memory/_index.md", "memory/project.md",
        "adr/AGENTS.md", ".github/PULL_REQUEST_TEMPLATE.md", ".github/workflows/ci.yml",
    ]
    for name in documents:
        path = ROOT / name
        content = path.read_text()
        for link in re.findall(r"\]\(([^)\s]+)\)", content):
            uri = urlsplit(link)
            if not uri.scheme and uri.path and not (path.parent / uri.path).exists():
                raise ValueError(f"{name}: missing linked path {link}")
        for target in re.findall(r"\bmake ([a-z][\w-]*)", content):
            if target not in targets:
                raise ValueError(f"{name}: unknown Make target {target}")
    workflow = (ROOT / ".github/workflows/ci.yml").read_text()
    if not re.search(r"^\s*-?\s*run:\s*make verify\s*$", workflow, re.MULTILINE):
        raise ValueError("CI must run make verify")


if __name__ == "__main__":
    try:
        check_prompts()
        check_workflow()
    except (OSError, ValueError) as exc:
        raise SystemExit(f"Framework check failed: {exc}") from exc
    print("Framework verified: six prompt handoffs and workflow references.")
