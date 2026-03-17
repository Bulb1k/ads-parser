from fastapi import Header, HTTPException, Request, Security
from fastapi.security import APIKeyHeader
from starlette import status

from app.core.config import settings

api_key_header_scheme = APIKeyHeader(name="X-API-Key")
def verify_api_key(api_key: str = Security(api_key_header_scheme)) -> str:
    if not api_key or api_key != settings.API_KEY:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or missing API key",
            headers={"WWW-Authenticate": "X-API-Key"},
        )
    return api_key


