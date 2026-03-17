from datetime import datetime

from pydantic import BaseModel, ConfigDict


class BaseServiceAd(BaseModel):
    title: str
    description: str
    price: str | None
    city: str
    url: str


class ServiceAdDB(BaseServiceAd):
    id: int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class ServiceAdResponse(BaseServiceAd):
    id: int

    model_config = ConfigDict(from_attributes=True)
