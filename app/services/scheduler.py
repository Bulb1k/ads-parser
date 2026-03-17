from datetime import datetime
from loguru import logger

from apscheduler.schedulers.asyncio import AsyncIOScheduler

from app.core.config import settings
from app.db.session import async_session_maker
from app.services.scrapers import PARSERS
from app.db.crud import ADS_CRUDS
from app.services.email import EmailService
from app.services.sms import SmsService


async def run_parsers():
    logger.info("Starting parsers...")

    async with async_session_maker() as session:
        for key, parser_cls in PARSERS.items():
            try:
                crud = ADS_CRUDS.get(key)
                if not crud:
                    logger.warning(f"No CRUD found for: {key}")
                    continue

                results = await parser_cls().run()

                if results:
                    saved = await crud.mass_create(session, results)
                    logger.success(f"Saved {saved} items from [{key}]")

                    if saved and settings.NOTIFICATION_EMAIL:
                        await EmailService.send_new_ads_notification(
                            ads=results[:saved] if saved < len(results) else results,
                            recipient=settings.NOTIFICATION_EMAIL,
                        )
                    if saved and settings.NOTIFICATION_PHONE:
                        await SmsService.send_new_ads_notification(
                            ads=results[:saved] if saved < len(results) else results,
                            recipient=settings.NOTIFICATION_PHONE,
                        )

            except Exception as e:
                logger.error(f"Parser error {key}: {e}")


def start_scheduler() -> AsyncIOScheduler:
    scheduler = AsyncIOScheduler()
    scheduler.add_job(
        run_parsers,
        "interval",
        minutes=10,
        next_run_time=datetime.now()
    )
    scheduler.start()
    logger.debug(f"Scheduler jobs active: {len(scheduler.get_jobs())}")
    return scheduler

