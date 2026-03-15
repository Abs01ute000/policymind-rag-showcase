from fastapi import APIRouter

from app.core.config import settings
from app.schemas.response import DocumentsResponse, HealthResponse, ReindexResponse
from app.services.rag_service import rag_service

router = APIRouter()


@router.get('/health', response_model=HealthResponse)
def health() -> HealthResponse:
    return HealthResponse(status='ok', app=settings.app_name)


@router.get('/documents', response_model=DocumentsResponse)
def documents() -> DocumentsResponse:
    return rag_service.list_documents()


@router.post('/reindex', response_model=ReindexResponse)
def reindex() -> ReindexResponse:
    return rag_service.reindex()
