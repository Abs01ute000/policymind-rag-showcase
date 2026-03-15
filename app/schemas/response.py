from pydantic import BaseModel


class RetrievedFragment(BaseModel):
    document_name: str
    chunk_id: str
    score: float
    excerpt: str


class AskResponse(BaseModel):
    question: str
    answer: str
    answer_method: str
    retrieved_fragments: list[RetrievedFragment]
    source_documents: list[str]
    total_fragments: int


class ReindexResponse(BaseModel):
    status: str
    documents_indexed: int
    chunks_indexed: int


class DocumentsResponse(BaseModel):
    documents: list[str]


class HealthResponse(BaseModel):
    status: str
    app: str
