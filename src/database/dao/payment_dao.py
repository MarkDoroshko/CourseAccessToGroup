from tortoise.timezone import now

from src.database import User, Payment, PaymentStatus, Tariff


class PaymentDao:
    @staticmethod
    async def get_by_id(payment_id: int) -> Payment | None:
        return await Payment.filter(id=payment_id).select_related("user", "tariff").first()

    @staticmethod
    async def get_pending_for_user(user: User) -> Payment | None:
        return await Payment.filter(user=user, status=PaymentStatus.PENDING).order_by("-created_at").first()

    @staticmethod
    async def create_pending(user: User, tariff: Tariff, receipt_file_id: str) -> Payment:
        return await Payment.create(
            user=user,
            tariff=tariff,
            receipt_file_id=receipt_file_id,
            status=PaymentStatus.PENDING,
        )

    @staticmethod
    async def confirm(payment: Payment, admin_telegram_id: int) -> None:
        await Payment.filter(id=payment.id, status=PaymentStatus.PENDING).update(
            status=PaymentStatus.CONFIRMED,
            confirmed_by_telegram_id=admin_telegram_id,
            confirmed_at=now()
        )

    @staticmethod
    async def reject(payment: Payment, admin_telegram_id: int) -> None:
        await Payment.filter(id=payment.id, status=PaymentStatus.PENDING).update(
            status=PaymentStatus.REJECTED,
            confirmed_by_telegram_id=admin_telegram_id,
            confirmed_at=now()
        )
