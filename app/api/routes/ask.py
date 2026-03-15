from fastapi import APIRouter

from app.schemas.query import AskRequest
from app.schemas.response import AskResponse
from app.services.rag_service import rag_service

router = APIRouter()


@router.post('/ask', response_model=AskResponse)
def ask_question(payload: AskRequest) -> AskResponse:
    return rag_service.ask(question=payload.question, top_k=payload.top_k)
