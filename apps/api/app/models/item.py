"""Item models."""

from datetime import UTC, datetime

from pydantic import BaseModel, ConfigDict, Field


class ItemBase(BaseModel):
    """Base item model with shared fields."""

    name: str = Field(..., min_length=1, max_length=100)
    description: str | None = Field(None, max_length=500)


class ItemCreate(ItemBase):
    """Model for creating an item."""

    pass


class ItemUpdate(BaseModel):
    """Model for updating an item."""

    name: str | None = Field(None, min_length=1, max_length=100)
    description: str | None = Field(None, max_length=500)


def _utcnow() -> datetime:
    """Return current UTC time."""
    return datetime.now(UTC)


class Item(ItemBase):
    """Full item model with all fields."""

    id: str
    created_by: str
    created_at: datetime = Field(default_factory=_utcnow)
    updated_at: datetime | None = None

    model_config = ConfigDict(from_attributes=True)
