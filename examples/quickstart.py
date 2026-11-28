"""Instagram Reel Scraper: quickstart.

    export SCRAPIER_API_KEY=sk_live_...
    python examples/quickstart.py
"""
from scrapier_instagram_reel_scraper import InstagramReelScraper

client = InstagramReelScraper()  # reads SCRAPIER_API_KEY

reel = client.reel_scraper("https://www.instagram.com/reel/DXHKcyvEWfr/")
print(reel["igPlayCount"], reel["likesCount"])
print(reel["musicInfo"])
