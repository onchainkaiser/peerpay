from fastapi import FastAPI
from app.auth.routes import router as auth_router
from app.groups.routes import router as group_router
from app.payments.routes import router as payment_router
from app.db.database import Base, engine

app = FastAPI(title="PeerPay - P2P Payment API")

@app.on_event("startup")
async def on_startup():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

app.include_router(auth_router)
app.include_router(group_router)
app.include_router(payment_router)

