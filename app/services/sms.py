from typing import List

import httpx
from loguru import logger

from app.core.config import settings


class SmsService:
    BASE_URL = "https://api.turbosms.ua"

    @classmethod
    def _get_headers(cls) -> dict:
        return {
            "Authorization": f"Bearer {settings.TURBOSMS_API_KEY}",
            "Content-Type": "application/json",
        }

    @classmethod
    async def send_sms(cls, phone: str, text: str) -> bool:
        if not settings.TURBOSMS_API_KEY:
            logger.warning(f"TurboSMS API key not set, skipping SMS to {phone}: {text}")
            return True

        payload = {
            "recipients": [phone],
            "sms": {
                "sender": settings.TURBOSMS_SENDER,
                "text": text,
            },
        }

        try:
            async with httpx.AsyncClient(timeout=30.0) as client:
                response = await client.post(
                    f"{cls.BASE_URL}/message/send.json",
                    json=payload,
                    headers=cls._get_headers(),
                )

            data = response.json()
            response_code = data.get("response_code", -1)

            if response_code in (0, 800):
                logger.info(f"SMS sent to {phone}")
                return True
            else:
                logger.error(
                    f"TurboSMS error: code={response_code}, "
                    f"status={data.get('response_status')}"
                )
                return False

        except httpx.HTTPError as e:
            logger.error(f"TurboSMS HTTP error: {e}")
            return False

    @classmethod
    async def send_new_ads_notification(
        cls,
        ads: List,
        recipient: str,
    ) -> None:
        if not ads or not recipient:
            return

        text = f"Знайдено {len(ads)} нових оголошень."

        await cls.send_sms(recipient, text)

