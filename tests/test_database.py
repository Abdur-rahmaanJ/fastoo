from typing import Optional

import pytest
from sqlmodel import Field, SQLModel, select

from fastoo.api.database import get_session, init_db


class Item(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str


@pytest.mark.asyncio
async def test_init_and_crud():
    # Initialize the database (creates tables)
    await init_db()

    async for session in get_session():
        # Create a new item
        item = Item(name="test-item")
        session.add(item)
        await session.commit()
        await session.refresh(item)
        assert item.id is not None

        # Query the item back
        result = await session.exec(select(Item).where(Item.name == "test-item"))
        fetched = result.one()
        assert fetched.id == item.id
        assert fetched.name == "test-item"
