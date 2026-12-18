set dotenv-load

default:
    @just --list

run:
    uv run decision

lint:
    uv run ruff check .

fmt:
    uv run ruff format .

typecheck:
    uv run ty check

check: lint typecheck
    uv run ruff format --check .
