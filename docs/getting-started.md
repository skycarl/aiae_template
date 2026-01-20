# Getting Started

This guide walks through setting up and running the template project.

## Prerequisites

Ensure you have the following installed:

- **Docker** and **Docker Compose** - For LocalStack and containerized development
- **Python 3.12+** - Backend runtime
- **Node.js 18+** - Frontend runtime
- **uv** - Python package manager ([install guide](https://docs.astral.sh/uv/getting-started/installation/))
- **pnpm** - Node.js package manager ([install guide](https://pnpm.io/installation))

## Installation

1. Clone the repository:

   ```bash
   git clone <your-repo-url>
   cd aiae_template
   ```

2. Install all dependencies:

   ```bash
   make install
   ```

   This runs:
   - `uv sync` in `apps/api/` for Python dependencies
   - `pnpm install` in `apps/web/` for Node.js dependencies

## Running the Application

### Backend (API + LocalStack)

```bash
make dev-api
```

This starts:
- **LocalStack** on port 4566 (DynamoDB + S3)
- **FastAPI** on port 8000

Wait for the health check to pass:

```bash
curl http://localhost:8000/api/healthz
# {"status":"healthy"}
```

### Frontend

In a separate terminal:

```bash
make dev-web
```

The frontend runs on http://localhost:3000

## Verification

Test the API:

```bash
# List items (empty initially)
curl http://localhost:8000/api/items

# Create an item
curl -X POST http://localhost:8000/api/items \
  -H "Content-Type: application/json" \
  -d '{"name": "My First Item", "description": "Testing the template"}'

# List items again
curl http://localhost:8000/api/items
```

Visit http://localhost:3000 to see the frontend.

## Running Tests

```bash
# Fast tests (unit + contract)
make test-fast

# With verbose output
cd apps/api && uv run pytest -v
```

## Development Workflow

1. Make changes to code
2. Run `make lint` to check for issues
3. Run `make format` to auto-format
4. Run `make test-fast` to verify
5. Use `/commit` command (if using Claude Code) or commit manually

## Stopping Services

```bash
# Stop API and LocalStack
make dev-api-down

# Or Ctrl+C in the terminal running make dev-api
```

## Troubleshooting

### LocalStack not starting

Check Docker is running:
```bash
docker ps
```

Check LocalStack logs:
```bash
docker logs template-localstack
```

### API can't connect to DynamoDB

Ensure LocalStack is healthy before starting the API. The docker-compose.yml includes a health check dependency.

### Port conflicts

If ports 4566, 8000, or 3000 are in use, stop the conflicting service or modify the port mappings in `docker-compose.yml`.
