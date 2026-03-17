from typing import Any, Callable, Coroutine, List

from sqlalchemy.dialects.sqlite import insert
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select

from app.db.models.job import JobAd
from app.schemas import BaseJobAd


class CRUDJobAd:

    @staticmethod
    async def list(session: AsyncSession, skip: int = 0, limit: int = 100) -> list[JobAd]:
        query = select(JobAd).offset(skip).limit(limit).order_by(JobAd.created_at.desc())
        result = await session.execute(query)
        return list(result.scalars().all())

    @staticmethod
    async def get_by_url(session: AsyncSession, url: str) -> JobAd | None:
        query = select(JobAd).where(JobAd.url == url)
        result = await session.execute(query)
        return result.scalars().first()

    @staticmethod
    async def get(session: AsyncSession, *, job_id: int) -> JobAd | None:
        query = select(JobAd).where(JobAd.id == job_id)
        result = await session.execute(query)
        return result.scalars().first()

    @staticmethod
    async def create(session: AsyncSession, job_ad: BaseJobAd) -> JobAd:
        db_obj = JobAd(**job_ad.model_dump())
        session.add(db_obj)
        await session.flush()
        await session.refresh(db_obj)
        return db_obj

    @staticmethod
    async def mass_create(session: AsyncSession, job_ad: List[BaseJobAd]) -> int | Callable[[], int]:
        if not job_ad:
            return 0

        values = [obj.model_dump() for obj in job_ad]

        stmt = insert(JobAd).values(values).on_conflict_do_nothing(index_elements=["url"])

        result = await session.execute(stmt)
        await session.commit()

        return result.rowcount

