from __future__ import annotations

from openai import OpenAI

from app.core.config import settings


class OpenAIAnswerService:
    def __init__(self) -> None:
        self.client = OpenAI(api_key=settings.openai_api_key)

    def generate_answer(self, question: str, contexts: list[str]) -> str:
        context_block = "\n\n".join(
            f"Context {idx + 1}:\n{ctx}" for idx, ctx in enumerate(contexts)
        )
        prompt = (
            "Answer the user question strictly using the provided retrieved fragments. "
            "Do not invent policies or rules that are not present in the context. "
            "If the answer is incomplete, say so clearly.\n\n"
            f"Question:\n{question}\n\nRetrieved fragments:\n{context_block}"
        )

        response = self.client.responses.create(
            model=settings.openai_model,
            input=prompt,
        )
        return getattr(response, 'output_text', '').strip() or 'No answer generated.'
