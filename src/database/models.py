from tortoise import Model
from tortoise.fields import DatetimeField, IntField, BigIntField, CharField, TextField, ForeignKeyRelation, \
    ForeignKeyField


class TimestampMixin:
    created_at = DatetimeField(auto_now_add=True)
    updated_at = DatetimeField(auto_now=True)


class User(Model, TimestampMixin):
    id = IntField(pk=True)
    telegram_id = BigIntField(unique=True, index=True, null=False)
    username = CharField(max_length=255, null=True)
    full_name = CharField(max_length=255, null=True)

    class Meta:
        table = "users"


class Idea(Model, TimestampMixin):
    id = IntField(pk=True)
    text = TextField(null=False)
    author = CharField(max_length=30, null=False)
    creator: ForeignKeyRelation["User"] = ForeignKeyField("models.User", related_name="ideas")

    class Meta:
        table = "ideas"