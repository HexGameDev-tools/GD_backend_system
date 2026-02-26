from fastapi import FastAPI
from app.db.base import Base
from app.db.session import engine
from app.websocket.manager import manager

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Game Backend")

