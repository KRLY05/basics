.PHONY: install run test format clean

install:
	uv sync
	mkdir -p static
	curl -s -o static/plotly-2.32.0.min.js https://cdn.plot.ly/plotly-2.32.0.min.js

run:
	uv run uvicorn basics.main:app --app-dir src --reload

test:
	uv run pytest

format:
	uv run ruff check --fix src tests
	uv run ruff format src tests


clean:
	rm -rf .venv
	rm -f uv.lock
	rm -rf .pytest_cache
	rm -rf .ruff_cache
	find . -type d -name "__pycache__" -exec rm -rf {} +
