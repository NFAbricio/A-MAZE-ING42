PYTHON ?= python3
CONFIG ?= config.txt
MAIN ?= a_maze_ing.py

.PHONY: install run debug clean lint lint-strict

install:
	@$(PYTHON) -m pip install --upgrade pip
	@$(PYTHON) -m pip install -e .
	@$(PYTHON) -m pip install flake8 mypy

run:
	@$(PYTHON) "$(MAIN)" "$(CONFIG)"

debug:
	@$(PYTHON) -m pdb "$(MAIN)" "$(CONFIG)"

clean:
	@find . -type d -name '__pycache__' -exec rm -rf {} + 2>/dev/null || true
	@rm -rf .pytest_cache .mypy_cache .ruff_cache
	@find . -type f \( -name '*.pyc' -o -name '*.pyo' \) -delete

lint:
	@flake8 . && mypy . --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs

lint-strict:
	@flake8 . && mypy . --strict
