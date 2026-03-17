from typing import List

from fastapi import APIRouter, Depends, HTTPException, Request
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_session
from app.schemas import ServiceAdResponse

from app.db.crud import CRUDServiceAd

router = APIRouter()


@router.get("", response_model=List[ServiceAdResponse])
async def get_services(
        request: Request,
        skip: int = 0, limit: int = 100,
        session: AsyncSession = Depends(get_session)
):
    services = await CRUDServiceAd.list(session, skip=skip, limit=limit)
    return services


@router.get("/{service_id}", response_model=ServiceAdResponse)
async def get_service(
        request: Request,
        service_id: int,
        session: AsyncSession = Depends(get_session)
):
    service = await CRUDServiceAd.get(session, service_id=service_id)
    if service is None:
        raise HTTPException(status_code=404, detail="Service ad not found")

    return service
