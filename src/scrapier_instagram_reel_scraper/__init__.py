"""Official Python client for the Scrapier ``instagram-reel-scraper`` endpoint.

Scrape one Instagram reel with its play count and music.

Reads one Instagram reel: the caption, the play count, the music, the
engagement and a window of its latest comments.

::

    from scrapier_instagram_reel_scraper import InstagramReelScraper

    client = InstagramReelScraper(api_key="sk_live_...")   # or $SCRAPIER_API_KEY

    reel = client.reel_scraper("https://www.instagram.com/reel/DXHKcyvEWfr/")
    print(reel["igPlayCount"], reel["likesCount"])
    print(reel["musicInfo"])

For many inputs at once there is ``client.bulk(...)``, which submits a
background job instead of paging.

:class:`AsyncInstagramReelScraper` is the same surface, awaited.

One package per endpoint: this one wraps ``instagram-reel-scraper`` and
nothing else. See the README for the other Scrapier endpoint packages.

Create a key at https://app.scrapier.io/dashboard/api-keys.
"""
from ._endpoints import ENDPOINT, ITEMS_KEY, SLUG, BULK_INPUT_KEY
from ._http import DEFAULT_BASE_URL, ENV_API_KEY, ENV_BASE_URL
from ._version import __version__
from .async_client import AsyncInstagramReelScraper
from .client import InstagramReelScraper
from .errors import (
    APIError,
    AuthenticationError,
    BadRequestError,
    ConfigurationError,
    InsufficientCreditsError,
    JobFailedError,
    NotFoundError,
    RateLimitError,
    ScrapeTimeoutError,
    ScrapierError,
    ServerError,
    ServiceUnavailableError,
    TransportError,
)
from .jobs import AsyncJob, Job
from .models import Page

__all__ = [
    "__version__",
    "InstagramReelScraper",
    "AsyncInstagramReelScraper",
    "Page",
    "Job",
    "AsyncJob",
    "ScrapierError",
    "ConfigurationError",
    "TransportError",
    "APIError",
    "BadRequestError",
    "AuthenticationError",
    "InsufficientCreditsError",
    "NotFoundError",
    "RateLimitError",
    "ServiceUnavailableError",
    "ScrapeTimeoutError",
    "ServerError",
    "JobFailedError",
    "DEFAULT_BASE_URL",
    "ENV_API_KEY",
    "ENV_BASE_URL",
    "ENDPOINT",
    "SLUG",
    "ITEMS_KEY",
    "BULK_INPUT_KEY",
]
