from tortoise import BaseDBAsyncClient

RUN_IN_TRANSACTION = True


async def upgrade(db: BaseDBAsyncClient) -> str:
    return """
        CREATE TABLE IF NOT EXISTS "users" (
    "created_at" TIMESTAMPTZ NOT NULL,
    "updated_at" TIMESTAMPTZ NOT NULL,
    "id" SERIAL NOT NULL PRIMARY KEY,
    "telegram_id" BIGINT NOT NULL UNIQUE,
    "username" VARCHAR(255),
    "full_name" VARCHAR(255),
    "phone_number" VARCHAR(255)
);
CREATE INDEX IF NOT EXISTS "idx_users_telegra_ab91e9" ON "users" ("telegram_id");
CREATE TABLE IF NOT EXISTS "ideas" (
    "created_at" TIMESTAMPTZ NOT NULL,
    "updated_at" TIMESTAMPTZ NOT NULL,
    "id" SERIAL NOT NULL PRIMARY KEY,
    "text" TEXT NOT NULL,
    "author" VARCHAR(30) NOT NULL,
    "creator_id" INT NOT NULL REFERENCES "users" ("id") ON DELETE CASCADE
);
CREATE TABLE IF NOT EXISTS "aerich" (
    "id" SERIAL NOT NULL PRIMARY KEY,
    "version" VARCHAR(255) NOT NULL,
    "app" VARCHAR(100) NOT NULL,
    "content" JSONB NOT NULL
);"""


async def downgrade(db: BaseDBAsyncClient) -> str:
    return """
        """


MODELS_STATE = (
    "eJztmfFT2jAUx/8Vrj/NO+dhQWH7rSAqU2En3ea52+VCG0rPNqltOuUc//uS0JK2tB146o"
    "Hrb+0375Hk85rkvfCkuMRETnDQNxFUPteeFAxdxB5S+n5NgZ4nVS5QOHaEoc0shALHAfWh"
    "QZk4gU6AmGSiwPBtj9oEMxWHjsNFYjBDG1tSCrF9HyJAiYXoFPms4ecvJtvYRI8oiF+9Oz"
    "CxkWOmxmmbvG+hAzrzhNbH9FQY8t7GwCBO6GJp7M3olOCltY0pVy2EkQ8p4j9P/ZAPn48u"
    "mmY8o8VIpcliiAkfE01g6NDEdMdAagoAg6EORj0dAGUDQAbBHC4baiBmb/EhfFQPm61mu3"
    "HcbDMTMcyl0povupZgFo4Cz0BX5qIdUriwEIwlVMNHnASAdBXuCWuhtovyCac9M6TNyPUg"
    "fshyjymXgY8FSV5+bW+Bnk3QHGJnFoW8hLPev+qNdO3qK+/ODYJ7R/DT9B5vUYU6y6gfjv"
    "e4TthCWiyv5Y/UfvT18xp/rd0OBz2BlwTU8kWP0k6/VfiYYEgJwOQBQDPxdcZqTI1ZyqiH"
    "nvnMqKc9q6hvS9RjRomwR6OXUafoMSfeOlPzYx3bZ6LMaO1gXMvi2LvRUyEcfNeuu+fa9Y"
    "cr7WYvFcbL4eAsNpcxHHQvhx2x0UrYLBBT4q/i7k6hn49berwL4IoLH4GDsEWn7LVRLwlA"
    "jLtRzyyOOBCqaEoDFucP8cFGaUHa6d/pwS5wfoEMgedck7viBCHvQz4lPrItfIFmAnWfDQ"
    "piA+VwjRLMbwHaxe94Hn9DsSrPWB8+LPPUzKfFps8mjehizWujrnbSUwTnMTTuHqBvghRw"
    "3kJUklGWtqtNrupmFYihJfjwifBhJ8HnZPxxQIoz/pBZVBl/lfFXGf82535Vxv8/Rn29jN"
    "9Blg/d3CSpY1uFm2nG8WUSpW3YVj+paqPRUuuN4/ZRs9U6ateX++tqU9lG2+mf8b02Fdl4"
    "800sO3aAiucN6oCkz7MqgQjr1qyvVCGgHh2tUQkwq8JSQLSlMU9Yx2BTzimnCvRaoD0GCQ"
    "EcumO0UW2b9atwF+JeqcWKi4ZkphxdzWe2+Mjt9OIaOVBMcBV+5v5/x07vovJs/poVlYZ8"
    "25gqOTVV1LJfVlVBaVOVVW98/r9aWfWbVcrR+lp3U0y4vMMbv1c5f/ii2oBwZP4O6R7W17"
    "lQZVaFdEVb5kqVYIpwToX4ZTQcFNwJSJdsaWgbtPan5tjBLt6qlsDlMMr/Lsj+M7CfLuz4"
    "D3Q2O+lf/jCb/wUbPzgv"
)
