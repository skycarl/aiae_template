.PHONY: dev-api dev-web test test-fast lint format clean

# Development
dev-api:
	cd apps/api && docker compose up

dev-api-down:
	cd apps/api && docker compose down -v

dev-web:
	cd apps/web && pnpm dev

# Testing
test-fast:
	cd apps/api && uv run pytest tests/unit/ tests/contract/ -v

test:
	cd apps/api && uv run pytest -v

# Quality
lint:
	cd apps/api && uv run ruff check .

format:
	cd apps/api && uv run ruff format .
	cd apps/web && pnpm exec prettier --write "src/**/*.{vue,ts,astro}"

# Setup
install:
	cd apps/api && uv sync
	cd apps/web && pnpm install

# Clean
clean:
	cd apps/api && docker compose down -v
	find . -type d -name __pycache__ -exec rm -rf {} + 2>/dev/null || true
	find . -type d -name .pytest_cache -exec rm -rf {} + 2>/dev/null || true
	find . -type d -name .ruff_cache -exec rm -rf {} + 2>/dev/null || true

# Pre-commit
pre-commit:
	pre-commit run --all-files
