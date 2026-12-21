import os
from collections.abc import AsyncGenerator

from sqlalchemy.ext.asyncio import create_async_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import NullPool
from sqlmodel import SQLModel
from sqlmodel.ext.asyncio.session import AsyncSession

DATABASE_URL = os.environ.get("FASTOO_DATABASE_URL", "sqlite+aiosqlite:///./database.db")

# NullPool: sqlite connection closed on release, aiosqlite worker
# thread exits — pooled connection keeps it alive and deadlocks
# interpreter shutdown (threading._shutdown join hang)
engine = create_async_engine(
    DATABASE_URL,
    echo=os.environ.get("FASTOO_SQL_ECHO", "").lower() in {"1", "true", "yes"},
    future=True,
    poolclass=NullPool,
)

async def init_db():
    async with engine.begin() as conn:
        # await conn.run_sync(SQLModel.metadata.drop_all)
        await conn.run_sync(SQLModel.metadata.create_all)

async def dispose_db():
    await engine.dispose()

async def get_session() -> AsyncGenerator[AsyncSession, None]:
    async_session = sessionmaker(
        engine, class_=AsyncSession, expire_on_commit=False
    )
    async with async_session() as session:
        yield session
