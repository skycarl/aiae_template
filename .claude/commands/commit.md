# Commit Changes

Create a well-crafted commit for staged and unstaged changes.

## Workflow

### 1. Review Changes

Run these commands to understand what will be committed:

```bash
git status
git diff
git diff --staged
```

Review all changes (both staged and unstaged) to understand the full scope of modifications.

### 2. Check Recent Commit Style

```bash
git log --oneline -5
```

Note the commit message conventions used in this repository.

### 3. Stage Changes

Stage all relevant changes:

```bash
git add <files>
```

Or stage everything:

```bash
git add -A
```

### 4. Write Commit Message

Create a commit with a descriptive message that:

- Summarizes what was done in the imperative mood ("Add feature" not "Added feature")
- Focuses on the "why" rather than the "what" when helpful
- Follows the repository's commit message conventions
- Ends with the standard AI attribution footer

Use a HEREDOC for proper formatting:

```bash
git commit -m "$(cat <<'EOF'
<commit message here>

Co-Authored-By: Claude <noreply@anthropic.com>
EOF
)"
```

### 5. Verify

```bash
git status
```

Confirm the commit was created successfully.

**Do NOT push to remote unless explicitly requested.**
