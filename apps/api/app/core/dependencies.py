"""FastAPI dependencies."""

from fastapi import Depends, Header, HTTPException


async def get_current_user(
    authorization: str | None = Header(None),
) -> dict:
    """
    Get current user from authorization header.

    In production, this would validate JWT tokens.
    For this template, it returns a mock user.
    """
    # For demo purposes, return a mock user
    # In production, validate the token and return actual user info
    return {
        "user_id": "demo-user",
        "email": "demo@example.com",
        "role": "user",
    }


async def require_auth(
    current_user: dict = Depends(get_current_user),
) -> dict:
    """Require authentication - returns user or raises 401."""
    if not current_user:
        raise HTTPException(status_code=401, detail="Not authenticated")
    return current_user
