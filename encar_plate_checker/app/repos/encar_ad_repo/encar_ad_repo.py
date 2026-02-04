import aiohttp

from .models import EncarAdInfo

AD_LINK_TEMPLATE = "https://fem.encar.com/cars/detail/{ad_id}"

class EncarAdRepo:
    async def get_ad_links_by_plate_number(self, plate_number: str) -> list[EncarAdInfo]:
        url = f"https://api.encar.com/search/car/list/general?count=true&q=(And.(And.Hidden.N._.CarType.Y._.Simple.keyword({plate_number}).)_.(Or.ServiceMark.EncarDiagnosisP0._.ServiceMark.EncarDiagnosisP1._.ServiceMark.EncarDiagnosisP2.))&sr=%7CExtendWarranty%7C0%7C4"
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
