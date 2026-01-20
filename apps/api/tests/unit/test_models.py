"""Unit tests for models."""

import pytest
from pydantic import ValidationError

from app.models.item import Item, ItemCreate, ItemUpdate


class TestItemCreate:
    """Tests for ItemCreate model."""

    def test_valid_item_create(self):
        """Test creating a valid item."""
        item = ItemCreate(name="Test Item", description="A test item")
        assert item.name == "Test Item"
        assert item.description == "A test item"

    def test_item_create_without_description(self):
        """Test creating an item without description."""
        item = ItemCreate(name="Test Item")
        assert item.name == "Test Item"
        assert item.description is None

    def test_item_create_empty_name_fails(self):
        """Test that empty name fails validation."""
        with pytest.raises(ValidationError):
            ItemCreate(name="")

    def test_item_create_name_too_long_fails(self):
        """Test that name over 100 chars fails validation."""
        with pytest.raises(ValidationError):
            ItemCreate(name="x" * 101)


class TestItemUpdate:
    """Tests for ItemUpdate model."""

    def test_valid_item_update(self):
        """Test updating with valid data."""
        update = ItemUpdate(name="Updated Name")
        assert update.name == "Updated Name"
        assert update.description is None

    def test_partial_update(self):
        """Test that all fields are optional."""
        update = ItemUpdate()
        assert update.name is None
        assert update.description is None


class TestItem:
    """Tests for Item model."""

    def test_valid_item(self):
        """Test creating a valid item."""
        item = Item(
            id="123",
            name="Test Item",
            description="A test item",
            created_by="user-1",
        )
        assert item.id == "123"
        assert item.name == "Test Item"
        assert item.created_by == "user-1"
        assert item.created_at is not None
        assert item.updated_at is None
