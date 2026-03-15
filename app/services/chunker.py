from __future__ import annotations

from dataclasses import dataclass

from app.services.loader import LoadedDocument


@dataclass
class Chunk:
    chunk_id: str
    document_name: str
    text: str


class TextChunker:
    def __init__(self, chunk_size: int = 900, overlap: int = 150) -> None:
        self.chunk_size = chunk_size
        self.overlap = overlap

    def chunk_documents(self, docs: list[LoadedDocument]) -> list[Chunk]:
        chunks: list[Chunk] = []
        for doc in docs:
            clean = ' '.join(doc.text.split())
            start = 0
            index = 0
            while start < len(clean):
                end = start + self.chunk_size
                piece = clean[start:end].strip()
                if piece:
                    chunks.append(Chunk(chunk_id=f'{doc.name}::chunk_{index}', document_name=doc.name, text=piece))
                    index += 1
                if end >= len(clean):
                    break
                start = max(0, end - self.overlap)
        return chunks
