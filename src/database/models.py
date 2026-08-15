from enum import Enum

from tortoise import Model
from tortoise.fields import DatetimeField, IntField, BigIntField, CharField, ForeignKeyRelation, \
    ForeignKeyField, BooleanField, ForeignKeyNullableRelation, CharEnumField


class TimestampMixin:
    created_at = DatetimeField(auto_now_add=True)
    updated_at = DatetimeField(auto_now=True)


class User(Model, TimestampMixin):
    id = IntField(pk=True)
    telegram_id = BigIntField(unique=True, index=True, null=False)
    username = CharField(max_length=255, null=True)
    full_name = CharField(max_length=255, null=True)

    is_admin = BooleanField(default=False)
    is_banned = BooleanField(default=False)

    tariff_selected: ForeignKeyNullableRelation["Tariff"] = ForeignKeyField(
        "models.Tariff", related_name="selected_by", null=True, on_delete="SET NULL"
    )
    active_tariff: ForeignKeyNullableRelation["Tariff"] = ForeignKeyField(
        "models.Tariff", related_name="active_for", null=True, on_delete="SET NULL"
    )

    subscription_started_at = DatetimeField(null=True)
    subscription_ends_at = DatetimeField(null=True)

    in_group = BooleanField(default=False)

    class Meta:
        table = "users"


class Tariff(Model):
    id = IntField(pk=True)
    title = CharField(max_length=255)
    duration_days = IntField()
    cost = IntField()
    is_active = BooleanField(default=True)

    class Meta:
        table = "tariffs"


class PaymentStatus(str, Enum):
    PENDING = "pending"
    CONFIRMED = "confirmed"
    REJECTED = "rejected"


class Payment(TimestampMixin, Model):
    id = IntField(pk=True)

    user: ForeignKeyRelation["User"] = ForeignKeyField("models.User", related_name="payments")
    tariff: ForeignKeyRelation["Tariff"] = ForeignKeyField("models.Tariff", related_name="payments")
    status = CharEnumField(PaymentStatus, default=PaymentStatus.PENDING)

    receipt_file_id = CharField(max_length=255)

    confirmed_by_telegram_id = BigIntField(null=True)
    confirmed_at = DatetimeField(null=True)

    class Meta:
        table = "payments"


class SubscriptionHistory(Model):
    id = IntField(pk=True)
    user: ForeignKeyRelation["User"] = ForeignKeyField("models.User", related_name="subscription_history")
    tariff: ForeignKeyRelation["Tariff"] | None = ForeignKeyField(
        "models.Tariff", related_name="subscription_history", null=True, on_delete="SET NULL"
    )

    started_at = DatetimeField()
    ended_at = DatetimeField()
    archived_at = DatetimeField(auto_now_add=True)

    class Meta:
        table = "subscription_history"
