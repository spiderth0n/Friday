.PHONY: up down logs status doctor setup build frontend test lint format

# One command to run Friday: Docker if available, else natively. See README.md.
up:
	./friday up

down:
	./friday down

logs:
	./friday logs

status:
	./friday status

doctor:
	./friday doctor

# --- development; mirrors .github/workflows/ci.yml so `make test` matches CI ---
setup:
	uv sync --extra dev --extra server

build:
	uv run maturin develop --manifest-path rust/crates/ultron-python/Cargo.toml

frontend:
	cd frontend && npm ci && npx tsc --noEmit && npm test && npm run build

test: build
	uv run pytest tests/ -n auto -q --tb=short -m "not live and not cloud and not hub"

lint:
	uv run ruff check src/ tests/
	uv run ruff format --check src/ tests/

format:
	uv run ruff format src/ tests/
