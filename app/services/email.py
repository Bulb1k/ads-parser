from typing import List


from fastapi_mail import FastMail, MessageSchema, ConnectionConfig, MessageType
from loguru import logger

from app.core.config import settings
from app.utils.template_engine import render_template


class EmailService:

    @classmethod
    def _get_client(cls) -> FastMail:
        config = ConnectionConfig(
            MAIL_USERNAME=settings.MAIL_USERNAME,
            MAIL_PASSWORD=settings.MAIL_PASSWORD,
            MAIL_FROM=settings.MAIL_FROM,
            MAIL_PORT=settings.MAIL_PORT,
            MAIL_SERVER=settings.MAIL_SERVER,
            MAIL_STARTTLS=settings.MAIL_STARTTLS,
            MAIL_SSL_TLS=settings.MAIL_SSL_TLS,
            USE_CREDENTIALS=True,
        )
        return FastMail(config)

    @classmethod
    async def send_new_ads_notification(
        cls,
        ads: List,
        recipient: str,
    ) -> None:
        if not ads or not recipient:
            return

        subject = f"Нові оголошення ({len(ads)} шт.)"
        body = render_template(
            "email/new_ads.html",
            subject=subject,
            title=f"Нові оголошення",
            count=len(ads),
            ads=ads,
        )

        message = MessageSchema(
            subject=subject,
            recipients=[recipient],
            body=body,
            subtype=MessageType.html,
        )

        try:
            await cls._get_client().send_message(message)
            logger.info(f"Email sent: {subject} → {recipient}")
        except Exception as e:
            logger.error(f"Failed to send email notification: {e}")
