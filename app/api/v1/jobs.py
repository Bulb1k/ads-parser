from typing import List

from fastapi import APIRouter, Depends, HTTPException, Request
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_session
from app.schemas import JobAdResponse

from app.db.crud import CRUDJobAd

router = APIRouter()


@router.get("", response_model=List[JobAdResponse])
async def get_jobs(
        request: Request,
        skip: int = 0, limit: int = 100,
        session: AsyncSession = Depends(get_session)
):
    jobs = await CRUDJobAd.list(session, skip=skip, limit=limit)

    return jobs


@router.get("/{job_id}", response_model=JobAdResponse)
async def get_job(
        request: Request,
        job_id: int,
        session: AsyncSession = Depends(get_session)
):
    job = await CRUDJobAd.get(session, job_id=job_id)
    if job is None:
        raise HTTPException(status_code=404, detail="Job not found")

    return job


