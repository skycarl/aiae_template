# AIAE Template

A template repository demonstrating AI-accelerated development practices with:

- **FastAPI** backend with DynamoDB
- **Astro + Vue 3** frontend
- **LocalStack** for local AWS emulation
- **Claude Code** AI development configuration

## Quick Start

### Prerequisites

- Docker and Docker Compose
- Python 3.12+
- Node.js 18+
- [uv](https://docs.astral.sh/uv/) for Python package management
- [pnpm](https://pnpm.io/) for Node.js package management

### Setup

1. **Install dependencies:**

   ```bash
   make install
   ```

2. **Start the API with LocalStack:**

   ```bash
   make dev-api
   ```

   This starts:
   - LocalStack (DynamoDB + S3) on port 4566
   - FastAPI server on port 8000

3. **Start the frontend (in another terminal):**

   ```bash
   make dev-web
   ```

   Frontend runs on port 3000.

4. **Verify everything works:**

   ```bash
   # Health check
   curl http://localhost:8000/api/healthz

   # Create an item
   curl -X POST http://localhost:8000/api/items \
     -H "Content-Type: application/json" \
     -d '{"name": "Test Item"}'
   ```

## Development

### Commands

| Command | Description |
|---------|-------------|
| `make dev-api` | Start API + LocalStack |
| `make dev-web` | Start frontend |
| `make test-fast` | Run unit + contract tests |
| `make lint` | Run linting |
| `make format` | Format code |
| `make install` | Install all dependencies |
| `make clean` | Clean up containers and caches |

### Running Tests

```bash
# All fast tests
make test-fast

# Specific test file
cd apps/api && uv run pytest tests/unit/test_models.py -v
```

### Project Structure

```
aiae_template/
├── .claude/              # AI development configuration
│   ├── agents/           # Custom AI agents
│   ├── commands/         # Workflow commands
│   └── skills/           # Project-specific skills
├── apps/
│   ├── api/              # FastAPI backend
│   │   ├── app/          # Application code
│   │   ├── tests/        # Unit and contract tests
│   │   └── localstack/   # LocalStack init scripts
│   └── web/              # Astro + Vue frontend
├── infra/                # Terraform (templates)
├── specs/                # Specifications
└── docs/                 # Documentation
```

## AI Development

This template includes Claude Code configuration for AI-accelerated development:

- **Agents**: Pre-configured for development tasks and code review
- **Commands**: `/commit` and `/finish` workflows
- **Skills**: Project context for AI assistants
- **Hooks**: Auto-formatting on file changes

See `.claude/` directory and `CLAUDE.md` for details.

## Customization

This is a starting point. Customize for your needs:

1. Update `CLAUDE.md` with your project's guidelines
2. Add specifications to `specs/`
3. Modify the Item model/endpoints for your domain
4. Add authentication (the template has a placeholder)
5. Set up Terraform in `infra/` for your cloud resources

## License

MIT
