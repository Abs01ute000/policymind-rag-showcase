from __future__ import annotations

import chromadb
from chromadb.api.models.Collection import Collection
from sentence_transformers import SentenceTransformer

from app.core.config import settings
from app.services.chunker import Chunk


class VectorStore:
    def __init__(self) -> None:
        self.client = chromadb.PersistentClient(path=str(settings.chroma_path))
        self.collection: Collection = self.client.get_or_create_collection(
            name=settings.collection_name, metadata={'hnsw:space': 'cosine'}
        )
        self._model: SentenceTransformer | None = None

    @property
    def model(self) -> SentenceTransformer:
        if self._model is None:
            self._model = SentenceTransformer(settings.embedding_model)
        return self._model

    def reset_and_index(self, chunks: list[Chunk]) -> int:
        self.client.delete_collection(settings.collection_name)
        self.collection = self.client.get_or_create_collection(
            name=settings.collection_name, metadata={'hnsw:space': 'cosine'}
        )

        if not chunks:
            return 0

        texts = [chunk.text for chunk in chunks]
        embeddings = self.model.encode(texts, normalize_embeddings=True).tolist()
        ids = [chunk.chunk_id for chunk in chunks]
        metadatas = [{'document_name': chunk.document_name} for chunk in chunks]

        self.collection.add(ids=ids, documents=texts, embeddings=embeddings, metadatas=metadatas)
        return len(chunks)

    def count(self) -> int:
        return self.collection.count()

    def query(self, question: str, top_k: int) -> dict:
        query_embedding = self.model.encode([question], normalize_embeddings=True).tolist()
        return self.collection.query(
            query_embeddings=query_embedding,
            n_results=top_k,
            include=['documents', 'metadatas', 'distances'],
        )
