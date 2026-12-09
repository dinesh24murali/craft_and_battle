#!/usr/bin/env bash
set -euo pipefail

if [[ ! -f game/project.godot ]]; then
    echo "Framework-only checkout. Headless checks start when game/project.godot exists."
    exit 0
fi

engine=${GODOT_BIN:-}
if [[ -z "$engine" ]]; then
    engine=$(command -v godot || command -v godot4) || {
        echo "Install the Godot 4 editor or set GODOT_BIN to its executable." >&2
        exit 1
    }
fi

log=$(mktemp)
trap 'rm -f "$log"' EXIT
run_engine() {
    "$engine" --headless --path game "$@" 2>&1 | tee "$log"
    # Godot can log script or resource errors while returning success.
    if grep -Eq '^(SCRIPT ERROR|ERROR):' "$log"; then
        echo "Godot reported an error." >&2
        return 1
    fi
}

echo "Importing game/project.godot headlessly"
run_engine --editor --import

shopt -s nullglob globstar
tests=(tests/gameplay/**/*_test.gd)
for test_file in "${tests[@]}"; do
    echo "Running $test_file"
    run_engine --script "$PWD/$test_file"
done
echo "Headless project check passed. Gameplay tests run: ${#tests[@]}."
