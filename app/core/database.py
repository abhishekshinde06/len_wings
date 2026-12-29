from sqlalchemy.ext.asyncio import (create_async_engine,AsyncSession,async_sessionmaker)
import os
import asyncio
from dotenv import load_dotenv
load_dotenv()
from sqlalchemy.orm import DeclarativeBase
db_link = os.getenv("DATABASE_LINK")

print("here is the db = ",db_link)

# Create async database engine
engine = create_async_engine(
    db_link,
    echo=True
)

# Create async session factory
AsyncSessionLocal = async_sessionmaker(
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False
)

# Base class for database models
class Base(DeclarativeBase):
    pass


# Database dependency for FastAPI
async def get_db():
    async with AsyncSessionLocal() as session:
        yield session
