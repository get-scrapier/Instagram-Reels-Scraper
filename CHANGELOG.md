# Changelog

All notable changes to `scrapier-instagram-reel-scraper` are recorded
here. This project follows [Semantic
Versioning](https://semver.org/spec/v2.0.0.html).

## [0.1.0] - 2026-10-28

First release. Wraps the `instagram-reel-scraper` endpoint.

### Added

- `InstagramReelScraper` and `AsyncInstagramReelScraper`, with identical surfaces.
- `reel_scraper` and `reel_scraper_page`.
- `bulk()` and `job()` for the v1 background job form, with `Job`/`AsyncJob` handles that poll, wait and reattach by id.
- A typed error hierarchy under `ScrapierError`, including `InsufficientCreditsError` carrying `.balance` and `.required`, and `RateLimitError` carrying `.retry_after`. 429/503/5xx and transport failures retry with jittered backoff; 400/401/404 and a 402 about the balance do not.
- `scrapier-instagram-reel-scraper` command-line tool, JSON-only on stdout.
- `fetch()` as an escape hatch for parameters not yet wrapped.
- `py.typed`, so type checkers see the annotations.

### Renamed parameters

The wire name is kept in `_params.py` and nowhere else:

- `url` for the wire's `urls`.

### Notes on the API

Measured against the live endpoint and documented in the README rather
than smoothed over:

- **Rows are camelCase on this endpoint.** Instagram's payloads are
inconsistent across the family and this client passes rows through
untouched rather than renaming keys, so what you see is what the
upstream returned.

- **``igPlayCount`` is the reason to use this over the post endpoint.**
``scrapier-instagram-post-scraper`` accepts a reel URL too but does not
report plays.

- ``include_shares_count`` is best-effort: Instagram does not reliably
expose reshares, so expect it to be absent sometimes even with the flag
on.

[0.1.0]: https://github.com/devscraper-007/scrapier-instagram-reel-scraper/releases/tag/v0.1.0
