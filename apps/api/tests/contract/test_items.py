"""Contract tests for items endpoints."""

import os
from unittest.mock import patch

import boto3
import pytest
from fastapi.testclient import TestClient
from moto import mock_aws


@pytest.fixture(autouse=True)
def aws_setup():
    """Set up AWS environment for all tests."""
    os.environ["DYNAMODB_ENDPOINT"] = ""
    os.environ["S3_ENDPOINT"] = ""
    os.environ["AWS_ACCESS_KEY_ID"] = "testing"
    os.environ["AWS_SECRET_ACCESS_KEY"] = "testing"
    os.environ["AWS_DEFAULT_REGION"] = "us-east-1"


@pytest.fixture
def mock_dynamodb_table():
    """Create a mock DynamoDB table."""
    with mock_aws():
        dynamodb = boto3.resource("dynamodb", region_name="us-east-1")
        dynamodb.create_table(
            TableName="items",
            KeySchema=[
                {"AttributeName": "PK", "KeyType": "HASH"},
                {"AttributeName": "SK", "KeyType": "RANGE"},
            ],
            AttributeDefinitions=[
                {"AttributeName": "PK", "AttributeType": "S"},
                {"AttributeName": "SK", "AttributeType": "S"},
            ],
            BillingMode="PAY_PER_REQUEST",
        )

        # Patch the get_dynamodb_resource to return mocked resource
        with patch("app.core.config.get_dynamodb_resource") as mock_get_resource:
            mock_get_resource.return_value = dynamodb

            # Also patch it in the repository module where it's imported
            with patch(
                "app.repositories.item_repository.get_dynamodb_resource"
            ) as mock_repo_resource:
                mock_repo_resource.return_value = dynamodb

                # Import app after patching
                from app.main import app

                with TestClient(app) as client:
                    yield client


class TestListItems:
    """Tests for GET /api/items."""

    def test_list_items_empty(self, mock_dynamodb_table):
        """Test listing items when none exist."""
        response = mock_dynamodb_table.get("/api/items")
        assert response.status_code == 200
        assert response.json() == []


class TestCreateItem:
    """Tests for POST /api/items."""

    def test_create_item_success(self, mock_dynamodb_table):
        """Test creating an item successfully."""
        response = mock_dynamodb_table.post(
            "/api/items",
            json={"name": "Test Item", "description": "A test item"},
        )
        assert response.status_code == 201
        data = response.json()
        assert data["name"] == "Test Item"
        assert data["description"] == "A test item"
        assert "id" in data
        assert "created_by" in data

    def test_create_item_without_description(self, mock_dynamodb_table):
        """Test creating an item without description."""
        response = mock_dynamodb_table.post(
            "/api/items",
            json={"name": "Test Item"},
        )
        assert response.status_code == 201
        data = response.json()
        assert data["name"] == "Test Item"
        assert data["description"] is None

    def test_create_item_invalid_name(self, mock_dynamodb_table):
        """Test creating an item with invalid name fails."""
        response = mock_dynamodb_table.post(
            "/api/items",
            json={"name": ""},
        )
        assert response.status_code == 422


class TestGetItem:
    """Tests for GET /api/items/{item_id}."""

    def test_get_item_not_found(self, mock_dynamodb_table):
        """Test getting a non-existent item."""
        response = mock_dynamodb_table.get("/api/items/nonexistent-id")
        assert response.status_code == 404

    def test_get_item_success(self, mock_dynamodb_table):
        """Test getting an existing item."""
        # Create an item first
        create_response = mock_dynamodb_table.post(
            "/api/items",
            json={"name": "Test Item"},
        )
        item_id = create_response.json()["id"]

        # Get the item
        response = mock_dynamodb_table.get(f"/api/items/{item_id}")
        assert response.status_code == 200
        assert response.json()["name"] == "Test Item"


class TestDeleteItem:
    """Tests for DELETE /api/items/{item_id}."""

    def test_delete_item_not_found(self, mock_dynamodb_table):
        """Test deleting a non-existent item."""
        response = mock_dynamodb_table.delete("/api/items/nonexistent-id")
        assert response.status_code == 404

    def test_delete_item_success(self, mock_dynamodb_table):
        """Test deleting an existing item."""
        # Create an item first
        create_response = mock_dynamodb_table.post(
            "/api/items",
            json={"name": "Test Item"},
        )
        item_id = create_response.json()["id"]

        # Delete the item
        response = mock_dynamodb_table.delete(f"/api/items/{item_id}")
        assert response.status_code == 204

        # Verify it's gone
        get_response = mock_dynamodb_table.get(f"/api/items/{item_id}")
        assert get_response.status_code == 404
