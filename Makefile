.PHONY: scaffold verify device-test adr task help

## scaffold - Prepare the documentation, Godot and gameplay test directories
scaffold:
	@mkdir -p docs/00_intake docs/01_prompts docs/02_outputs tasks/active tasks/done \
		game/scenes game/scripts game/levels game/assets tests/gameplay verify/scripts
	@touch docs/02_outputs/.gitkeep

## verify - Check the framework and run available headless gameplay tests
verify:
	@python3 verify/scripts/check-framework.py
	@bash verify/scripts/check-game.sh

## device-test - Install a debug APK on the selected Poco USB serial
device-test:
	@bash verify/scripts/device-test.sh

## task - Start a task, e.g. make task NAME=first-level
task:
	@test -n "$(NAME)" || { echo "Usage: make task NAME=my-task"; exit 1; }
	@test ! -e "tasks/active/$(NAME).md" && cp tasks/_template.md "tasks/active/$(NAME).md"
	@echo "Write tasks/active/$(NAME).scratch.md before coding."

## adr - Create a decision record, e.g. make adr SLUG=level-format
adr:
	@test -n "$(SLUG)" || { echo "Usage: make adr SLUG=my-decision"; exit 1; }
	@last=$$(ls adr/[0-9][0-9][0-9][0-9]-*.md | sort | tail -1 | cut -c5-8 | sed 's/^0*//'); \
	next=$$(printf '%04d' $$((last + 1))); \
	cp adr/template.md "adr/$$next-$(SLUG).md" && echo "Created adr/$$next-$(SLUG).md"

## help - Show available targets
help:
	@sed -n 's/^## //p' Makefile
