# VeriAgent — common dev tasks. Drives uv under the hood.
# On Windows, run via `make` from a Bash shell (Git Bash / WSL); PowerShell users
# can copy the underlying commands or use `uv run` directly.

.PHONY: help install run test lint format typecheck check docker-build clean

help:
	@echo "Targets:"
	@echo "  install      uv sync (with dev extras)"
	@echo "  run          launch FastAPI on :8000 with autoreload"
	@echo "  test         run pytest"
	@echo "  lint         ruff check"
	@echo "  format       ruff format + ruff --fix"
	@echo "  typecheck    mypy"
	@echo "  check        lint + typecheck + test (CI parity)"
	@echo "  docker-build build the Docker image"
	@echo "  clean        remove caches and build artifacts"

install:
	uv sync --extra dev

run:
	uv run veriagent serve --reload

test:
	uv run pytest

lint:
	uv run ruff check .
	uv run ruff format --check .

format:
	uv run ruff format .
	uv run ruff check --fix .

typecheck:
	uv run mypy veriagent

check: lint typecheck test

docker-build:
	docker build -t veriagent:dev .

clean:
	rm -rf .pytest_cache .mypy_cache .ruff_cache build dist *.egg-info
	find . -type d -name __pycache__ -prune -exec rm -rf {} +
