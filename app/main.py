from pathlib import Path

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from app.api.routes.ask import router as ask_router
from app.api.routes.documents import router as documents_router
from app.core.config import settings
from app.services.rag_service import rag_service

app = FastAPI(title=settings.app_name)

app.add_middleware(
    CORSMiddleware,
    allow_origins=['*'],
    allow_credentials=True,
    allow_methods=['*'],
    allow_headers=['*'],
)

app.include_router(documents_router)
app.include_router(ask_router)

static_dir = Path(__file__).parent / 'static'
app.mount('/static', StaticFiles(directory=static_dir), name='static')


@app.on_event('startup')
def startup_reindex() -> None:
    try:
        rag_service.ensure_index()
    except Exception:
        # keep startup resilient for demo environments
        pass


@app.get('/')
def root() -> FileResponse:
    return FileResponse(static_dir / 'index.html')
