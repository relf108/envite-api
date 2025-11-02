"""FastAPI entrypoint."""

from fastapi import FastAPI

from src.endpoints import account, event

app = FastAPI()

app.include_router(event.router)
app.include_router(account.router)
