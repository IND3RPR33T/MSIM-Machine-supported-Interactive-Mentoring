import os
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    app_name: str = "MSIM AI Service"
    openai_api_key: str = os.getenv("OPENAI_API_KEY", "")
    anthropic_api_key: str = os.getenv("ANTHROPIC_API_KEY", "")
    google_api_key: str = os.getenv("GOOGLE_API_KEY", "")
    database_url: str = os.getenv("DATABASE_URL", "sqlite:///./msim-ai.db")
    faiss_store_path: str = os.getenv("FAISS_STORE_PATH", "./app/rag/vectorstore/faiss_index")
    debug: bool = os.getenv("DEBUG", "True").lower() == "true"
    
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


settings = Settings()
