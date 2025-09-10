from fastapi import FastAPI
from .routers import health

def get_app() -> FastAPI:
    app = FastAPI(title="Atlas API", version="0.1.0")
    app.include_router(health.router, prefix="/health", tags=["health"])
    return app

app = get_app()