from pydantic import BaseModel, ConfigDict
from datetime import datetime

class BaseJobAd(BaseModel):
    title: str
    description: str
    price: str | None
    city: str
    url: str


class JobAdDB(BaseJobAd):
    id: int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class JobAdResponse(BaseJobAd):
    id: int