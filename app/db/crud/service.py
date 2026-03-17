from typing import List

from sqlalchemy.dialects.sqlite import insert
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select

from app.db.models.service import ServiceAd
from app.schemas import BaseServiceAd


class CRUDServiceAd:

    @staticmethod
    async def list(session: AsyncSession, skip: int = 0, limit: int = 100) -> list[ServiceAd]:
        query = select(ServiceAd).offset(skip).limit(limit).order_by(ServiceAd.created_at.desc())
        result = await session.execute(query)
        return list(result.scalars().all())

    @staticmethod
    async def get_by_url(session: AsyncSession, url: str) -> ServiceAd | None:
        query = select(ServiceAd).where(ServiceAd.url == url)
        result = await session.execute(query)
        return result.scalars().first()

    @staticmethod
    async def get(session: AsyncSession, *, service_id: int) -> ServiceAd | None:
        query = select(ServiceAd).where(ServiceAd.id == service_id)
        result = await session.execute(query)
        return result.scalars().first()

    @staticmethod
    async def create(session: AsyncSession, service_ad: BaseServiceAd) -> ServiceAd:
        db_obj = ServiceAd(**service_ad.model_dump())
        session.add(db_obj)
        await session.flush()
        await session.refresh(db_obj)
        return db_obj

    @staticmethod
    async def mass_create(session: AsyncSession, service_ads: List[BaseServiceAd]) -> int:
        if not service_ads:
            return 0

        values = [obj.model_dump() for obj in service_ads]

        stmt = insert(ServiceAd).values(values).on_conflict_do_nothing(index_elements=["url"])

        result = await session.execute(stmt)
        await session.commit()

        return result.rowcount
