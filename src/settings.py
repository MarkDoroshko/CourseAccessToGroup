from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="forbid",
        env_ignore_empty=True
    )

    # --- Telegram ---
    TOKEN: str
    PROXY: str | None = None

    ADMIN_ID: int | None = None
    LINK_GROUP: str
    ID_GROUP: int

    # --- PostgreSQL ---
    POSTGRES_HOST: str = "database"
    POSTGRES_PORT: int = 5432
    POSTGRES_USER: str = "postgres"
    POSTGRES_PASSWORD: str = "postgres"
    POSTGRES_DB: str = "postgres"
    POSTGRES_HOST_PORT: int = 5432

    # --- Redis (FSM storage). Если не задан — используется MemoryStorage ---
    REDIS_HOST: str | None = None
    REDIS_PORT: int | None = None

    # --- Прочее ---
    THROTTLE_RATE: float = 0.5
    TIMEZONE: str = "UTC"

    PAYMENT_URL: str

    @property
    def database_url(self) -> str:
        return (
            f"postgres://{self.POSTGRES_USER}:{self.POSTGRES_PASSWORD}"
            f"@{self.POSTGRES_HOST}:{self.POSTGRES_PORT}/{self.POSTGRES_DB}"
        )

    @property
    def redis_url(self) -> str | None:
        if not self.REDIS_HOST:
            return None
        return f"redis://{self.REDIS_HOST}:{self.REDIS_PORT}"


settings = Settings()  # type: ignore[call-arg]
