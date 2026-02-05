import asyncio

import aiohttp

from .models import EncarAdInfo

AD_LINK_TEMPLATE = "https://fem.encar.com/cars/detail/{ad_id}"

class EncarAdRepo:
    async def get_ad_links_by_plate_number(self, plate_number: str) -> list[EncarAdInfo]:
        urls = [
            f"https://api.encar.com/search/car/list/general?count=true&q=(And.(And.Hidden.N._.CarType.Y._.Simple.keyword({plate_number}).)_.(Or.ServiceMark.EncarDiagnosisP0._.ServiceMark.EncarDiagnosisP1._.ServiceMark.EncarDiagnosisP2.))&sr=%7CExtendWarranty%7C0%7C4",
            f"https://api.encar.com/search/car/list/premium?count=true&q=(And.(And.Hidden.N._.CarType.Y._.Simple.keyword({plate_number}).)_.AdType.B.)&sr=%7CModifiedDate%7C0%7C8",
            f"https://api.encar.com/search/car/list/general?count=true&q=(And.(And.Hidden.N._.CarType.Y._.Simple.keyword({plate_number}).)_.AdType.A.)&sr=%7CModifiedDate%7C0%7C8",
            f"https://api.encar.com/search/car/list/premium?count=true&q=(And.Hidden.N._.CarType.Y._.Simple.keyword({plate_number}).)&sr=%7CModifiedDate%7C0%7C20",
        ]
        queries_coro = [
            self._get_search_result(url=url)
            for url in urls
        ]
        results: list[list[EncarAdInfo]] = await asyncio.gather(*queries_coro)
        result = []
        existing_links = set()
        for res in results:
            for item in res:
                if item.ad_link not in existing_links:
                    result.append(item)
                    existing_links.add(item.ad_link)
        return result

    async def _get_search_result(self, url: str) -> list[EncarAdInfo]:
        async with aiohttp.ClientSession() as session:
            async with session.get(url) as response:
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
