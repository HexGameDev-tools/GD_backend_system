from fastapi import FastAPI
from app.db.base import Base
from app.db.session import engine
from app.modules.auth.router import router as auth_router
from app.modules.marketplace.router import router as marketplace_router
from app.modules.currency.router import router as currency_router
from app.core.logging import setup_logging

setup_logging()

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Game Backend")

app.include_router(auth_router)
app.include_router(currency_router)
app.include_router(marketplace_router)