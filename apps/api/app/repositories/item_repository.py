"""Item repository for DynamoDB operations."""

import logging
from datetime import datetime

from boto3.dynamodb.conditions import Key

from app.core.config import get_dynamodb_resource, settings
from app.models.item import Item, ItemUpdate

logger = logging.getLogger(__name__)


class ItemRepository:
    """Repository for item CRUD operations."""

    def __init__(self):
        self.dynamodb = get_dynamodb_resource()
        self.table = self.dynamodb.Table(settings.DYNAMODB_TABLE_NAME)

    def _item_to_dynamodb(self, item: Item) -> dict:
        """Convert Item model to DynamoDB format."""
        data = {
            "PK": f"ITEM#{item.id}",
            "SK": f"ITEM#{item.id}",
            "id": item.id,
            "name": item.name,
            "created_by": item.created_by,
            "created_at": item.created_at.isoformat(),
        }
        if item.description:
            data["description"] = item.description
        if item.updated_at:
            data["updated_at"] = item.updated_at.isoformat()
        return data

    def _dynamodb_to_item(self, data: dict) -> Item:
        """Convert DynamoDB item to Item model."""
        return Item(
            id=data["id"],
            name=data["name"],
            description=data.get("description"),
            created_by=data["created_by"],
            created_at=datetime.fromisoformat(data["created_at"]),
            updated_at=(
                datetime.fromisoformat(data["updated_at"]) if data.get("updated_at") else None
            ),
        )

    def create(self, item: Item) -> Item:
        """Create a new item."""
        self.table.put_item(Item=self._item_to_dynamodb(item))
        return item

    def get(self, item_id: str) -> Item | None:
        """Get an item by ID."""
        response = self.table.get_item(
            Key={
                "PK": f"ITEM#{item_id}",
                "SK": f"ITEM#{item_id}",
            }
        )
        if "Item" not in response:
            return None
        return self._dynamodb_to_item(response["Item"])

    def list_all(self) -> list[Item]:
        """List all items."""
        response = self.table.scan(
            FilterExpression=Key("PK").begins_with("ITEM#"),
        )
        return [self._dynamodb_to_item(item) for item in response.get("Items", [])]

    def update(self, item_id: str, update: ItemUpdate) -> Item | None:
        """Update an item."""
        item = self.get(item_id)
        if not item:
            return None

        # Build update expression
        update_expr_parts = []
        expr_attr_values = {}
        expr_attr_names = {}

        if update.name is not None:
            update_expr_parts.append("#name = :name")
            expr_attr_values[":name"] = update.name
            expr_attr_names["#name"] = "name"

        if update.description is not None:
            update_expr_parts.append("description = :description")
            expr_attr_values[":description"] = update.description

        # Always update updated_at
        update_expr_parts.append("updated_at = :updated_at")
        expr_attr_values[":updated_at"] = datetime.utcnow().isoformat()

        update_expr = "SET " + ", ".join(update_expr_parts)

        self.table.update_item(
            Key={
                "PK": f"ITEM#{item_id}",
                "SK": f"ITEM#{item_id}",
            },
            UpdateExpression=update_expr,
            ExpressionAttributeValues=expr_attr_values,
            ExpressionAttributeNames=expr_attr_names if expr_attr_names else None,
        )

        return self.get(item_id)

    def delete(self, item_id: str) -> bool:
        """Delete an item."""
        self.table.delete_item(
            Key={
                "PK": f"ITEM#{item_id}",
                "SK": f"ITEM#{item_id}",
            }
        )
        return True
