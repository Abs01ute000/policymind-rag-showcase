from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import fitz


@dataclass
class LoadedDocument:
    name: str
    text: str


class KnowledgeBaseLoader:
    def load_documents(self, kb_path: Path) -> list[LoadedDocument]:
        docs: list[LoadedDocument] = []

        for file_path in sorted(kb_path.iterdir()):
            if not file_path.is_file():
                continue
            suffix = file_path.suffix.lower()
            if suffix == '.txt':
                text = file_path.read_text(encoding='utf-8')
                docs.append(LoadedDocument(name=file_path.name, text=text))
            elif suffix == '.pdf':
                docs.append(LoadedDocument(name=file_path.name, text=self._read_pdf(file_path)))

        return [doc for doc in docs if doc.text.strip()]

    def _read_pdf(self, file_path: Path) -> str:
        parts: list[str] = []
        with fitz.open(file_path) as doc:
            for page in doc:
                parts.append(page.get_text('text'))
        return "\n".join(parts)
