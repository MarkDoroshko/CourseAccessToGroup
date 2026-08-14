from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="forbid",
        env_ignore_empty=True
    )

    TOKEN: str
    PROXY: str | None = None


settings = Settings()  # type: ignore[call-arg]
