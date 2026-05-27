# Basics Project

A modern full-stack boilerplate combining FastHTML (UI) and FastAPI (API), strictly managed by `uv`. Data storage and analytics generation use SQLite, DuckDB, Polars, and Plotly.

## Quickstart

This project uses `uv` for lightning-fast dependency and environment management.

1. **Install Dependencies:**
```bash
make install
```
*(This triggers `uv sync`, which automatically creates the virtual environment and generates the `uv.lock` file).*

2. **Run the application:**
```bash
make run
```
*(This triggers `uv run` to launch Uvicorn seamlessly).*

3. **Open your browser:**
- **UI:** [http://127.0.0.1:8000](http://127.0.0.1:8000)
- **API Docs:** [http://127.0.0.1:8000/api/docs](http://127.0.0.1:8000/api/docs)

## Commands

- `make install`: Syncs the `uv` environment.
- `make run`: Starts the server.
- `make test`: Runs pytest.
- `make format`: Runs ruff formatting and lint fixing.
- `make clean`: Removes `.venv`, `uv.lock`, and caches.

## Architecture

The project follows a clean **Layered Architecture** with distinct separation of concerns:

```mermaid
graph TD
    %% User Interfaces
    FastHTML[FastHTML UI]
    FastAPI[FastAPI API]

    %% Logic Layer
    Services[Services Layer]

    %% Data Pipeline
    SQLite[(SQLite Database)]
    DuckDB[DuckDB Engine]
    Polars[Polars DataFrame]

    %% Data Flows & Interactions
    FastHTML & FastAPI <--> Services
    Services -->|Writes| SQLite
    SQLite -->|Scanned by| DuckDB
    DuckDB -->|Converts to| Polars
    Polars -->|Returns data to| Services
```

- **`basics.main`**: Glues the FastHTML and FastAPI apps together under a single ASGI application.
- **`basics.ui`**: FastHTML UI layer for rendering browser layouts (including Plotly Express bar charts).
- **`basics.api`**: FastAPI layer exposing programmatic JSON REST endpoints (validated by Pydantic) and auto-docs.
- **`basics.services`**: Business logic layer managing SQLite transactional writes and DuckDB analytical queries.
- **`basics.dependencies`**: Request-scoped connection generators for injecting SQLite and DuckDB connection lifecycles.

