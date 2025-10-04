import asyncio
from app.db.database import engine, Base

async def reset_db():
    print("⚠️ Dropping all tables...")
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)
        await conn.run_sync(Base.metadata.create_all)
    print("✅ Database reset complete.")

if __name__ == "__main__":
    asyncio.run(reset_db())
