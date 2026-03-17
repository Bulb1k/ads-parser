from app.services.scrapers.base import BaseScraping
from app.services.scrapers.olx.jobs import OlxJobScraping
from app.services.scrapers.olx.service import OlxServiceScraping

PARSERS: dict[str, type[BaseScraping]] = {
    "olx:jobs": OlxJobScraping,
    "olx:services": OlxServiceScraping,
}
