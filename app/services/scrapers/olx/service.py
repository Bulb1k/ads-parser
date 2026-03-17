from typing import List

from bs4 import BeautifulSoup
from loguru import logger

from app.schemas import BaseServiceAd
from ..base import HTMLFetcher, BaseScraping


class OlxServiceScraping(BaseScraping):
    BASE_URL = "https://www.olx.ua"
    PARSE_URL = BASE_URL + "/uk/uslugi/remont-i-obsluzhivanie-tehniki/"

    def parse(self, html: str) -> List[BaseServiceAd]:
        soup = BeautifulSoup(html, "html.parser")
        ads = []

        cards = soup.find_all("div", {"data-cy": "l-card"})

        for card in cards:
            if not card.get("id"):
                continue

            try:
                a_tag = card.find("a")
                if not a_tag:
                    continue
                url = a_tag.get("href", "")
                if url.startswith("/"):
                    url = self.BASE_URL + url

                texts = [t.strip() for t in card.stripped_strings if t.strip()]
                if len(texts) < 3:
                    continue

                title = texts[0]
                price = None
                city = "Не вказано"
                description = "More details on the listing page"

                for text in texts[1:5]:
                    if any(c in text for c in ("грн", "€", "$")):
                        price = text
                        break

                location_tag = card.find("p", {"data-testid": "location-date"})
                if location_tag:
                    raw = location_tag.get_text(strip=True)
                    city = raw.split(" - ")[0].strip()

                ads.append(BaseServiceAd(
                    title=title,
                    description=description,
                    price=price,
                    city=city,
                    url=url,
                ))

            except Exception as e:
                logger.warning(f"Error processing service card: {e}")
                continue

        return ads