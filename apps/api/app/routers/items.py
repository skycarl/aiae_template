"""Items CRUD endpoints."""

import logging
from uuid import uuid4

from fastapi import APIRouter, Depends, HTTPException

from app.core.dependencies import require_auth
from app.models.item import Item, ItemCreate, ItemUpdate
from app.repositories.item_repository import ItemRepository

router = APIRouter()
logger = logging.getLogger(__name__)


def get_item_repository() -> ItemRepository:
    """Dependency to get item repository."""
    return ItemRepository()


@router.get("/items", response_model=list[Item])
async def list_items(
    repo: ItemRepository = Depends(get_item_repository),
):
    """List all items."""
    return repo.list_all()


@router.post("/items", response_model=Item, status_code=201)
async def create_item(
    item: ItemCreate,
    current_user: dict = Depends(require_auth),
    repo: ItemRepository = Depends(get_item_repository),
):
    """Create a new item."""
    item_id = str(uuid4())
    new_item = Item(
        id=item_id,
        name=item.name,
        description=item.description,
        created_by=current_user["user_id"],
    )
    repo.create(new_item)
    logger.info(f"Created item {item_id} by user {current_user['user_id']}")
    return new_item


@router.get("/items/{item_id}", response_model=Item)
async def get_item(
    item_id: str,
    repo: ItemRepository = Depends(get_item_repository),
):
    """Get an item by ID."""
    item = repo.get(item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    return item


@router.put("/items/{item_id}", response_model=Item)
async def update_item(
    item_id: str,
    update: ItemUpdate,
    current_user: dict = Depends(require_auth),
    repo: ItemRepository = Depends(get_item_repository),
):
    """Update an item."""
    item = repo.get(item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")

    updated_item = repo.update(item_id, update)
    logger.info(f"Updated item {item_id} by user {current_user['user_id']}")
    return updated_item


@router.delete("/items/{item_id}", status_code=204)
async def delete_item(
    item_id: str,
    current_user: dict = Depends(require_auth),
    repo: ItemRepository = Depends(get_item_repository),
):
    """Delete an item."""
    item = repo.get(item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")

    repo.delete(item_id)
    logger.info(f"Deleted item {item_id} by user {current_user['user_id']}")
