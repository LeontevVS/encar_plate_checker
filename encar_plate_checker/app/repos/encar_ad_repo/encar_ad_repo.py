import asyncio
import random
from urllib.parse import urlparse

import aiohttp
from playwright.async_api import async_playwright

from config import ProxiesConfig
from .models import EncarAdInfo

AD_LINK_TEMPLATE = "https://fem.encar.com/cars/detail/{ad_id}"


class ProxyAuthError(Exception):
    pass


class EncarAdRepo:
    def __init__(self, proxies_config: ProxiesConfig) -> None:
        self._proxies = proxies_config.proxies

    async def get_ad_links_by_plate_number(self, plate_number: str) -> list[EncarAdInfo]:
        results = await self._get_search_result(plate_number=plate_number)
        result = []
        existing_links = set()
        for res in results:
            for item in res:
                if item.ad_link not in existing_links:
                    result.append(item)
                    existing_links.add(item.ad_link)
        return result

    async def _get_search_result(self, plate_number: str) -> list[list[EncarAdInfo]]:
        urls = [
            f"https://api.encar.com/search/car/list/general?count=true&q=(And.(And.Hidden.N._.CarType.Y._.Simple.keyword({plate_number}).)_.(Or.ServiceMark.EncarDiagnosisP0._.ServiceMark.EncarDiagnosisP1._.ServiceMark.EncarDiagnosisP2.))&sr=%7CExtendWarranty%7C0%7C4",
            f"https://api.encar.com/search/car/list/premium?count=true&q=(And.(And.Hidden.N._.CarType.Y._.Simple.keyword({plate_number}).)_.AdType.B.)&sr=%7CModifiedDate%7C0%7C8",
            f"https://api.encar.com/search/car/list/general?count=true&q=(And.(And.Hidden.N._.CarType.Y._.Simple.keyword({plate_number}).)_.AdType.A.)&sr=%7CModifiedDate%7C0%7C8",
            f"https://api.encar.com/search/car/list/premium?count=true&q=(And.Hidden.N._.CarType.Y._.Simple.keyword({plate_number}).)&sr=%7CModifiedDate%7C0%7C20",
        ]
        while True:
            proxy = random.choice(self._proxies)
            try:
                queries_coro = [self._do_search_request(url=url, proxy=proxy) for url in urls]
                results: list[list[EncarAdInfo]] = await asyncio.gather(*queries_coro)
                return results
            except ProxyAuthError:
                await self._proxy_auth(proxy=proxy)

    async def _do_search_request(self, url: str, proxy: str) -> list[EncarAdInfo]:
        async with aiohttp.ClientSession(proxy=proxy) as session:
            async with session.get(url) as response:
                if response.status == 407:
                    raise ProxyAuthError()
                data = await response.json()
        res = []
        for item in data["SearchResults"]:
            ad_link = AD_LINK_TEMPLATE.format(ad_id=item["Id"])
            is_contract = item.get("SalesStatus") == "CONTRACT"
            res.append(
                EncarAdInfo(
                    ad_link=ad_link,
                    is_contract=is_contract,
                )
            )
        return res

    def _parse_proxy(self, proxy_url: str) -> dict:
        parsed = urlparse(proxy_url)

        return {
            "server": f"{parsed.scheme}://{parsed.hostname}:{parsed.port}",
            "username": parsed.username,
            "password": parsed.password,
        }

    async def _proxy_auth(self, proxy: str) -> None:
        url_main = "https://www.encar.com"
        async with async_playwright() as session:
            browser = await session.chromium.launch(
                headless=True,
                proxy=self._parse_proxy(proxy),
            )
            context = await browser.new_context()
            page = await context.new_page()
            await page.goto(url_main)
            await page.wait_for_timeout(timeout=5000)
            await browser.close()
