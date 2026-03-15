from __future__ import annotations

from app.schemas.response import RetrievedFragment
from app.services.vector_store import VectorStore


class Retriever:
    def __init__(self, vector_store: VectorStore) -> None:
        self.vector_store = vector_store

    def retrieve(self, question: str, top_k: int) -> list[RetrievedFragment]:
        raw = self.vector_store.query(question=question, top_k=top_k)

        docs = raw.get('documents', [[]])[0]
        metas = raw.get('metadatas', [[]])[0]
        distances = raw.get('distances', [[]])[0]

        fragments: list[RetrievedFragment] = []
        for idx, excerpt in enumerate(docs):
            meta = metas[idx] if idx < len(metas) else {}
            score = 1 - float(distances[idx]) if idx < len(distances) else 0.0
            fragments.append(
                RetrievedFragment(
                    document_name=str(meta.get('document_name', 'unknown')),
                    chunk_id=f"{meta.get('document_name', 'unknown')}::result_{idx}",
                    score=round(score, 4),
                    excerpt=str(excerpt),
                )
            )
        return fragments
