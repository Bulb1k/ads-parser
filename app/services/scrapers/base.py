from abc import ABC, abstractmethod
from typing import Any, List

import httpx
from loguru import logger

from pydantic import BaseModel


class HTMLFetcher:
    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/115.0.0.0 Safari/537.36"
        )
    }

    @classmethod
    async def fetch(cls, url: str) -> str | None:
        try:
            async with httpx.AsyncClient(headers=cls.headers) as client:
                response = await client.get(url)
                response.raise_for_status()
                return response.text
        except httpx.HTTPStatusError as e:
            logger.error(f"HTTP error {e.response.status_code} for {url}")
        except httpx.RequestError as e:
            logger.error(f"Request error for {url}: {e}")


class BaseScraping(ABC):
    BASE_URL: str
    PARSE_URL: str

    def __init__(self, fetcher: HTMLFetcher = None):
        self._fetcher = fetcher or HTMLFetcher()

    async def run(self) -> List[BaseModel]:
        html = await self._fetcher.fetch(self.PARSE_URL)
        if html is None:
            return []
        return self.parse(html)

    @abstractmethod
    def parse(self, html: str) -> List[Any]:
        ...
