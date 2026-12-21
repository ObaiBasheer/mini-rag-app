from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    APP_NAME: str
    APP_VERSION: str

    FILE_ALLOWED_TYPES: list
    FILE_MAX_SIZE_MB: int
    FILE_UPLOAD_DIR: str
    FILE_DEFAULT_CHUNK_SIZE: int

    MONGODB_URI: str
    MONGODB_DATABASE: str

    GENERATION_BACKEND: str
    EMBEDDING_BACKEND: str
    OPENAI_API_KEY: str | None = None
    COHERE_API_KEY: str | None = None
    OPENAI_API_URL: str | None = None
    GENERATION_MODEL_ID: str | None = None
    EMBEDDING_MODEL_ID: str | None = None
    EMBEDDING_MODEL_SIZE: int | None = None
    DEFAULT_INPUT_MAX_CHARACTERS: int | None = None
    DEFAULT_OUTPUT_MAX_TOKENS: int | None = None
    DEFAULT_GENERATION_TEMPERATURE: float | None = None

    class Config:
        env_file = ".env"



def get_settings() -> Settings:
    return Settings()  # pyright: ignore[reportCallIssue]
