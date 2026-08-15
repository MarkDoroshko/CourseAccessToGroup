from tortoise import BaseDBAsyncClient

RUN_IN_TRANSACTION = True


async def upgrade(db: BaseDBAsyncClient) -> str:
    return """
        CREATE TABLE IF NOT EXISTS "tariffs" (
    "id" SERIAL NOT NULL PRIMARY KEY,
    "title" VARCHAR(255) NOT NULL,
    "duration_days" INT NOT NULL,
    "cost" INT NOT NULL,
    "is_active" BOOL NOT NULL
);
CREATE TABLE IF NOT EXISTS "users" (
    "created_at" TIMESTAMPTZ NOT NULL,
    "updated_at" TIMESTAMPTZ NOT NULL,
    "id" SERIAL NOT NULL PRIMARY KEY,
    "telegram_id" BIGINT NOT NULL UNIQUE,
    "username" VARCHAR(255),
    "full_name" VARCHAR(255),
    "is_admin" BOOL NOT NULL,
    "is_banned" BOOL NOT NULL,
    "subscription_started_at" TIMESTAMPTZ,
    "subscription_ends_at" TIMESTAMPTZ,
    "in_group" BOOL NOT NULL,
    "active_tariff_id" INT REFERENCES "tariffs" ("id") ON DELETE SET NULL,
    "tariff_selected_id" INT REFERENCES "tariffs" ("id") ON DELETE SET NULL
);
CREATE INDEX IF NOT EXISTS "idx_users_telegra_ab91e9" ON "users" ("telegram_id");
CREATE TABLE IF NOT EXISTS "payments" (
    "created_at" TIMESTAMPTZ NOT NULL,
    "updated_at" TIMESTAMPTZ NOT NULL,
    "id" SERIAL NOT NULL PRIMARY KEY,
    "status" VARCHAR(9) NOT NULL,
    "receipt_file_id" VARCHAR(255) NOT NULL,
    "confirmed_by_telegram_id" BIGINT,
    "confirmed_at" TIMESTAMPTZ,
    "tariff_id" INT NOT NULL REFERENCES "tariffs" ("id") ON DELETE CASCADE,
    "user_id" INT NOT NULL REFERENCES "users" ("id") ON DELETE CASCADE
);
COMMENT ON COLUMN "payments"."status" IS 'PENDING: pending\nCONFIRMED: confirmed\nREJECTED: rejected';
CREATE TABLE IF NOT EXISTS "subscription_history" (
    "id" SERIAL NOT NULL PRIMARY KEY,
    "started_at" TIMESTAMPTZ NOT NULL,
    "ended_at" TIMESTAMPTZ NOT NULL,
    "archived_at" TIMESTAMPTZ NOT NULL,
    "tariff_id" INT REFERENCES "tariffs" ("id") ON DELETE SET NULL,
    "user_id" INT NOT NULL REFERENCES "users" ("id") ON DELETE CASCADE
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
    "eJztnG1z2jgQgP8K40+5mVwnIe/5BoQ0tAlkgNzd9HqjEbYAX2yZynJTppf/fpLwu2WCnY"
    "Qaj76FldaWnpXk3dVOfmq2YyDL/XAPlzbCVLts/NQwtBH7I92039DgYhE1cAGFE0v0Xaw6"
    "CSGcuJRAnT9sCi0XMZGBXJ2YC2o6mEmxZ1lc6Oiso4lnkcjD5jcPAerMEJ0jwhr+/oeJTW"
    "ygH8gNfi4ewdRElpEYrWnwdws5oMuFkPUwvRYd+dsmQHcsz8ZR58WSzh0c9jZXk5whjAik"
    "iD+eEo8Pn4/On2kwo9VIoy6rIcZ0DDSFnkVj052ASKYB0B+Mwag7BkArAEh3MIdrctR89j"
    "M+hN+bh8dnx+dHp8fnrIsYZig5e169OgKzUhR4+mPtWbRDClc9BOMIqk4QJwEgzcK9Yi3U"
    "tJGccFIzRdrwVT8Ef6S5B5TXgQ8EEflotW0DPZugMcDW0jf5Gs7j3l13NG7d3fPX2a77zR"
    "L8WuMub2kK6TIl3Tv9jcsdtpFWOyx8SOPP3vimwX82vgz6XYHXcemMiDdG/cZfND4m6FEH"
    "YOcJQCO2OgNpQI31jKzuLYySVk9qKqtXxeoBo5jZ/dFHVncppJ6btXhnDkkXe7aweI/RgF"
    "hHGctH2imrM3rvZWdtgbDBrVXM2Np9t3/V63+8bPj6X3Fn0L/uDe+6V5cNZvCpSWxkfMXD"
    "7qduZ8yFBP2LdD74zRaJDX8AC+EZnbOfF2vWyB+tYeemNdy7SJm97zc0ectzwkwE6YhNhT"
    "3OQkD20eP2ku9Oier2jPWemzLBu3lysgFx1iuXuWhLUg9XBZgsAUUWmhFoS/G3zVmu27Hu"
    "KS87IxJL+Kd5ZQyxckcums2jo7PmwdHp+cnx2dnJ+UHol2Sb1jko7d5H7qMkzBQ4LTLblH"
    "BTUrpv8MmqmE129wuVdUwoJOZ0Kt12uXsuoVNqk1XuuHsTpz/m7rmIFGMa01BEfaI8MJ0+"
    "SqMojitL99ohyJzhz2iZ8axSUP1A/MF/zI7BfQ5WTyCNzkgCn8JIPr6o2NzZjBFd+TOtUa"
    "d11dUkJ8EbQB2HD6op1sT5JwfLl+4E6o9PkBggsYZ5i9N0UpKwb7bJbtppCcRwJvDwefBR"
    "++RH3iSc+I3pUocsNUn6SdZtf10qyo0pgHlMQ6Wlduk83V+TlmKbmpRLUCQ1a5igqJO7x6"
    "LzUkaO6ykTV9rEkOhz83spK6dUa2joHU02bpJi/jWRXMVCcxXIVZGoCuTqHchV7BB4fRzH"
    "RtDoP9ze/qpAzicvid0im+SHa6t5qcKBekVo1KQWKnI3FSqoG6nNbqQMj/HgKQ4DLiW3tr"
    "krOKOnPvzSOyVXEpCsudhzZUGIYikouIAd6ixUk1yWOo6FIM45a+N6KbITpvheaINzeLuh"
    "e3swuE0Eb+1e6uaz/3DX7g73DsUpwTqZNHYhmvFa832ByDLxqr2UYXzN689DZInzIt/zih"
    "UI7thKz/O9knUxOfnk8sByUtr18FuT6R2xf8HUkYRNRYhtGDHtIiKX+fG8tAhMXrmqasbo"
    "PSMWgUoSrwQI86MVHtuqWKVesYoqcs5HX98MtCpyrpvVNylyLl26+RbVmpU8VrdcrMk/oO"
    "LvDP383FBcp1R6qGI+zxayQ1P2YlCUc0JJgd4INE9SGLaJS+Q2ArUtpjZCyU7lNlK8JxBj"
    "JDu+XwAe6SniBYgn8h+vqLzKf4wquq+Ox5R1lBOGQ9hwX2v82DOU5atseRODGXG8RdGjNq"
    "amTtoCJ62fLS1TGyVTVSVSWcQ+oDDpWqYALaWsML9YN5UCl0Wuqn3k1T6ppZZT9pN7hijQ"
    "L4KWHZyFq6vUjepO3qjuDLz3vAtrIWLqc01yG+a37K+7D4NRH3Uhtktf6/01F2LfEXH97b"
    "Zp6jCmogr4Nssc8k1VgLDfvYZ0Dw8ONqDLeuXSFW2ZfwpB/U9okvCn0aCfV8QXqqTzEqZO"
    "G/81LNPd4W+yDC6HkQheA6Z7d62/0rg7t4N2Os3AH9AuVn729h+z5/8B4WhTHg=="
)
