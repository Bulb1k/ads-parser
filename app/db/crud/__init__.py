from .job import CRUDJobAd
from .service import CRUDServiceAd


ADS_CRUDS = {
    "olx:jobs": CRUDJobAd,
    "olx:services": CRUDServiceAd,
}