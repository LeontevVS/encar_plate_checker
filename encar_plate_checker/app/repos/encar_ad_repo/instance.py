from config import ProxiesConfig
from .encar_ad_repo import EncarAdRepo


def get_encar_ad_repo() -> EncarAdRepo:
    return EncarAdRepo(proxies_config=ProxiesConfig())
