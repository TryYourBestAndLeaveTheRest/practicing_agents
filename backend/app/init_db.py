"""
Database initialization script
Run this to create all tables in the database
"""
import asyncio
from app.core.database import engine, Base
from app.models.post import Post
from app.models.settings import AppSettings


async def init_db():
    """Create all tables"""
    async with engine.begin() as conn:
        # Drop all tables (use cautiously!)
        # await conn.run_sync(Base.metadata.drop_all)
        
        # Create all tables
        await conn.run_sync(Base.metadata.create_all)
    
    print("Database tables created successfully!")


if __name__ == "__main__":
    asyncio.run(init_db())
