from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    # Core
    app_env: str = "dev"
    base_url: str = "http://localhost:8000"

    # Database
    database_url: str = "sqlite:///./dev.db"

    # Security
    webhook_shared_secret: str = "change-me"

    # OpenAI (used by resume generation and sales automations)
    openai_api_key: str | None = None
    openai_model: str = "gpt-4.1-mini"

settings = Settings()
