from pathlib import Path

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = Field(default='PolicyMind RAG Showcase', alias='APP_NAME')
    debug: bool = Field(default=True, alias='DEBUG')
    kb_dir: str = Field(default='data/knowledge_base', alias='KB_DIR')
    chroma_dir: str = Field(default='data/chroma', alias='CHROMA_DIR')
    collection_name: str = Field(default='policymind_kb', alias='COLLECTION_NAME')
    embedding_model: str = Field(default='sentence-transformers/all-MiniLM-L6-v2', alias='EMBEDDING_MODEL')
    retrieval_top_k: int = Field(default=4, alias='RETRIEVAL_TOP_K')
    enable_openai_rag: bool = Field(default=False, alias='ENABLE_OPENAI_RAG')
    openai_api_key: str = Field(default='', alias='OPENAI_API_KEY')
    openai_model: str = Field(default='gpt-4o', alias='OPENAI_MODEL')

    model_config = SettingsConfigDict(env_file='.env', env_file_encoding='utf-8', extra='ignore')

    @property
    def kb_path(self) -> Path:
        return Path(self.kb_dir)

    @property
    def chroma_path(self) -> Path:
        return Path(self.chroma_dir)


settings = Settings()
settings.kb_path.mkdir(parents=True, exist_ok=True)
settings.chroma_path.mkdir(parents=True, exist_ok=True)
