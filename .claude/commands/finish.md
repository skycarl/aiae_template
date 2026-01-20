# Finish Work

Finalize the current task by running quality checks and committing changes.

## Quality Standards

**Zero-tolerance policy**: All quality gates must pass with zero errors AND zero warnings. This ensures consistent code quality across the codebase.

## Workflow

Execute these steps in order. Do not proceed to the next step until the current step passes.

### 1. Run Linting

```bash
make lint
```

If there are linting errors or warnings:
- Fix all issues (both errors AND warnings)
- Re-run `make lint`
- Repeat until lint passes with zero errors and zero warnings

### 2. Run Formatting

```bash
make format
```

Stage any files that were reformatted.

### 3. Run Tests

```bash
make test
```

If there are test failures:
- Fix the failing tests
- Re-run `make lint`, then `make format`, then `make test`
- Repeat until everything passes

### 4. Commit Changes

Once all checks pass:

1. Run `git status` and `git diff` to review all changes
2. Run `git log --oneline -5` to see recent commit message style
3. Stage all relevant changes
4. Commit with a descriptive message that:
   - Summarizes what was done (not just "fix lint errors")
   - Follows the repository's commit message conventions
   - Ends with the standard AI attribution footer

Do NOT push to remote unless explicitly requested.
