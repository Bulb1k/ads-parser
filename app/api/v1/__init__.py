from fastapi import APIRouter, Depends
from app.core.security import verify_api_key

router = APIRouter(
    prefix="/v1",
)

from app.api.v1 import jobs, services
router.include_router(jobs.router, prefix="/jobs", tags=["jobs"], dependencies=[Depends(verify_api_key)])
router.include_router(services.router, prefix="/services", tags=["services"], dependencies=[Depends(verify_api_key)])
