from __future__ import annotations

from collections import OrderedDict

from app.core.config import settings
from app.schemas.response import AskResponse, DocumentsResponse, ReindexResponse
from app.services.chunker import TextChunker
from app.services.loader import KnowledgeBaseLoader
from app.services.openai_service import OpenAIAnswerService
from app.services.retriever import Retriever
from app.services.vector_store import VectorStore


class RAGService:
    def __init__(self) -> None:
        self.loader = KnowledgeBaseLoader()
        self.chunker = TextChunker()
        self.vector_store = VectorStore()
        self.retriever = Retriever(self.vector_store)

    def list_documents(self) -> DocumentsResponse:
        documents = [p.name for p in sorted(settings.kb_path.iterdir()) if p.is_file()]
        return DocumentsResponse(documents=documents)

    def reindex(self) -> ReindexResponse:
        docs = self.loader.load_documents(settings.kb_path)
        chunks = self.chunker.chunk_documents(docs)
        indexed = self.vector_store.reset_and_index(chunks)
        return ReindexResponse(status='ok', documents_indexed=len(docs), chunks_indexed=indexed)

    def ensure_index(self) -> None:
        if self.vector_store.count() == 0:
            self.reindex()

    def ask(self, question: str, top_k: int | None = None) -> AskResponse:
        self.ensure_index()
        fragments = self.retriever.retrieve(question, top_k or settings.retrieval_top_k)
        if not fragments:
            return AskResponse(
                question=question,
                answer='No relevant fragments were found in the knowledge base.',
                answer_method='fallback',
                retrieved_fragments=[],
                source_documents=[],
                total_fragments=0,
            )

        sources = list(OrderedDict.fromkeys(fragment.document_name for fragment in fragments))
        answer, method = self._generate_answer(question, fragments)

        return AskResponse(
            question=question,
            answer=answer,
            answer_method=method,
            retrieved_fragments=fragments,
            source_documents=sources,
            total_fragments=len(fragments),
        )

    def _generate_answer(self, question: str, fragments):
        contexts = [fragment.excerpt for fragment in fragments]

        if settings.enable_openai_rag and settings.openai_api_key:
            service = OpenAIAnswerService()
            return service.generate_answer(question, contexts), 'openai_rag'

        bullet_points = []
        for fragment in fragments[:3]:
            compact = fragment.excerpt.strip()
            if len(compact) > 280:
                compact = compact[:277] + '...'
            bullet_points.append(f'- {compact} ({fragment.document_name})')

        answer = (
            'Grounded answer generated from retrieved fragments. '
            'Below are the most relevant points found in the knowledge base:\n\n'
            + '\n'.join(bullet_points)
        )
        return answer, 'local_grounded_summary'


rag_service = RAGService()
