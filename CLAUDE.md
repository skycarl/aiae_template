# CLAUDE.md

This file provides guidance for working with code in this repository.

## Project Overview

This is a template repository demonstrating AI-accelerated development practices with a simple FastAPI backend, Astro + Vue frontend, and LocalStack for local AWS emulation.

**Status**: Template - customize for your specific use case.

## Coding Philosophy

**The code is not the point - solving the problem is.** Write code that works, is readable, and is maintainable. Don't write code to be clever.

### Core Principles

| Principle | Meaning |
|-----------|---------|
| **YAGNI** | You Ain't Gonna Need It. Don't build features until they're actually needed. |
| **DRY** | Don't Repeat Yourself. But wait for the Rule of Three - don't abstract on first duplication. |
| **KISS** | Keep It Simple. The best code is the code you don't write. |

### Practical Guidelines

- **Rule of Three**: Don't create an abstraction until you've seen the pattern three times
- **Code is a liability**: Every line of code is a line that can break. Less is more.

## Tech Stack

- **Frontend**: Astro (SSG) + Vue 3 -> S3 + CloudFront
- **Backend**: FastAPI on Lambda (container) -> API Gateway HTTP API
- **Database**: DynamoDB, S3 for artifacts
- **Infrastructure**: Terraform, AWS
- **Local Dev**: Docker Compose + LocalStack

## Development Commands

```bash
# Development
make dev-api        # Start API + LocalStack
make dev-web        # Start web frontend

# Testing
make test-fast      # Unit + contract tests
make test           # All tests

# Quality
make lint           # Run linting (ruff)
make format         # Format code
```

## Project Structure

```
apps/api/app/
├── routers/        # API endpoints
├── services/       # Business logic
├── repositories/   # Data access layer
├── models/         # Pydantic request/response models
└── core/           # Config and dependencies

apps/web/src/
├── components/     # Vue components
├── pages/          # Astro pages (file-based routing)
├── layouts/        # Page layouts
└── lib/            # Utilities, API client

apps/api/tests/
├── unit/           # Fast unit tests
└── contract/       # API contract tests

infra/              # Terraform
specs/              # Specifications
```

## Code Patterns

### Backend Dependencies

```python
from app.core.dependencies import get_current_user

@router.get("/endpoint")
async def endpoint(current_user: dict = Depends(get_current_user)):
    pass  # Authenticated endpoint
```

### Frontend API Calls

```vue
<script setup>
import { apiClient } from '../lib/api-client';
const items = await apiClient.getItems();
</script>
```

### Logging

**Always use the logger utility, never `console.*` methods:**

```vue
<script setup>
import { logger } from '../lib/logger';

// Good
logger.error('Upload failed:', error);
logger.info('File processed successfully');

// Bad - ESLint will flag these
console.error('Upload failed:', error);
</script>
```

## Testing

### Test Types

| Type | Purpose | Speed |
|------|---------|-------|
| **Unit** | Pure business logic | Fast |
| **Contract** | HTTP endpoints, request/response shapes | Fast |

### Running Tests

```bash
make test-fast      # Unit + contract tests
make test           # All tests

# Run specific tests
cd apps/api && uv run pytest tests/unit/
cd apps/api && uv run pytest tests/contract/
```

### Quality Gates

Before code is complete:
1. `make test-fast` - All tests pass
2. `make lint` - No linting errors
3. Fix any failures

## Key Gotchas

### Dynamic Routing (Astro)

Dynamic routes must use:
```javascript
export const prerender = import.meta.env.PROD
```

NOT `export const prerender = true` - this breaks dev mode SSR.

### Python Environment

Always use `uv run` (the `uv` environment is in the `apps/api` directory):

```bash
cd apps/api && uv run pytest
cd apps/api && uv run python script.py
```

### LocalStack Endpoints

Use empty string for production AWS endpoints:
```python
DYNAMODB_ENDPOINT = os.getenv("DYNAMODB_ENDPOINT", "") or None
```
Empty string becomes None for boto3 to use default AWS endpoint.

## Documentation Map

| Document | Purpose |
|----------|---------|
| `CLAUDE.md` | Development workflow (you are here) |
| `README.md` | Project overview and setup |
| `specs/` | Specifications (customize) |
| `docs/` | Additional documentation |
