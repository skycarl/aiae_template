---
name: template-project
description: Core project context including specs, patterns, and commands. Use when working on any development task. Auto-loaded by development agents.
---

# Template Project Context

## Project Overview

This is a template repository demonstrating AI-accelerated development practices with a FastAPI backend, Astro + Vue frontend, and LocalStack for local AWS emulation.

**Status**: Template project - customize for your specific use case.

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
make test           # All tests including integration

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
└── lib/            # Utilities, types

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
    pass
```

### Frontend

```vue
<script setup>
import { apiClient } from '../lib/api-client';
const items = await apiClient.getItems();
</script>
```

## Testing Requirements

### Quality Gates

Before considering code complete:
1. `make test-fast` - All tests pass
2. `make lint` - No type errors or linting violations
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
```

### LocalStack

Use empty string for production AWS endpoints:
```python
DYNAMODB_ENDPOINT = os.getenv("DYNAMODB_ENDPOINT", "") or None
```
Empty string becomes None for boto3 to use default AWS endpoint.
