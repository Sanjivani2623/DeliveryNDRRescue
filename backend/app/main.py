from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from sqlalchemy import text

from .config import database_url
from .db import make_engine

@asynccontextmanager
async def lifespan(app: FastAPI):
    app.state.engine = make_engine(database_url())
    yield
    app.state.engine.dispose()

app = FastAPI(title="Dellivery NDR Rescue", lifespan=lifespan)

@app.get("/health")
def health():
    with app.state.engine.connect() as c:
        c.execute(text("select 1"))
    return {"status": "ok", "database": "ok"}

@app.get("/", response_class=HTMLResponse)
def home():
    return "<h1>Dellivery NDR Rescue</h1><p>Foundation is live. <a href='/health'>Health</a></p>"
