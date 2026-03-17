from typing import List

from bs4 import BeautifulSoup
from loguru import logger

from app.schemas import BaseJobAd
from app.services.scrapers.base import BaseScraping


class OlxJobScraping(BaseScraping):
    BASE_URL = "https://www.olx.ua"
    PARSE_URL = BASE_URL + "/uk/rabota/"

    def parse(self, html: str) -> list[BaseJobAd]:
        soup = BeautifulSoup(html, "html.parser")
        ads = []

        cards = soup.find_all("div", class_="jobs-ad-card")

        for card in cards:
            try:
                h4 = card.find("h4", {"data-nx-name": "H4"})
                if not h4:
                    continue
                title = h4.get_text(strip=True)

                a_tag = h4.find_parent("a")
                if not a_tag:
                    continue
                url = a_tag.get("href", "")
                if url.startswith("/"):
                    url = self.BASE_URL + url

                price = None
                for p in card.find_all("p", {"data-nx-name": "NexusText"}):
                    text = p.get_text(strip=True)
                    if any(c in text for c in ("грн", "€", "$")):
                        price = text
                        break

                city = "Не вказано"
                p3_tags = card.find_all("p", {"data-nx-name": "P3"})
                if p3_tags:
                    city = p3_tags[0].get_text(strip=True)

                chips = card.find_all("button", {"data-nx-name": "Chip"})
                description = " | ".join(
                    chip.get_text(strip=True) for chip in chips
                ) or "Більше деталей на сторінці оголошення"

                ads.append(BaseJobAd(
                    title=title,
                    description=description,
                    price=price,
                    city=city,
                    url=url,
                ))

            except Exception as e:
                logger.warning(f"Error processing card: {e}")
                continue

        return ads
