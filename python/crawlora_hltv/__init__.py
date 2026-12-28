"""Typed HLTV client for the Crawlora hosted API."""

from .platform import HLTVClient, AsyncHLTVClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = HLTVClient
AsyncClient = AsyncHLTVClient
__version__ = '0.2.0'
DISPLAY_NAME = 'HLTV'
PLATFORM = 'hltv'
CONTRACT_REVISION = 'sha256:9c5262a806e8420857987b434c2413c02faeaef727edbc260fdf52d1ddffd446'

__all__ = [
    "HLTVClient", "AsyncHLTVClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
