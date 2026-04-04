# ArtVerse — Feeds & Scraper Methodology
*Technical overview — April 2026*

---

## Overview

The ArtVerse Feeds system is built on a **dispatch pattern**: the backend maintains
a registry of scraper functions, and any one of them can be called at runtime to
supply artist cards — without changing the frontend or the API contract.

The frontend sends one query parameter: `source=reddit` (or flickr, rss, etc.).
The backend dispatches to the right scraper and returns a normalized artist array.
Every source speaks the same language.

---

## The Dispatch Architecture

```python
# In app.py — /api/feed-artists endpoint
DISPATCH = {
    'reddit':      fetch_reddit,
    'rss':         fetch_rss,
    'flickr':      fetch_flickr,
    'artstation':  fetch_artstation,
    'artsy':       fetch_artsy,
    'deviantart':  fetch_deviantart,
}

source = request.args.get('source', 'curated')
theme  = request.args.get('theme',  'all')

if source == 'curated':
    # Read from local emerging_artists.json
    ...
else:
    fn = DISPATCH.get(source)
    artists = fn(theme)         # All scrapers accept theme as argument
    return jsonify({"artists": artists, ...})
```

Adding a new source = adding one entry to DISPATCH + one scraper file. Zero other changes.

---

## The 6 Active Scrapers

### 1. Reddit (`scrapers/reddit_scraper.py`)
- **Source**: r/Art, r/ArtificialIntelligence, r/learnart, r/AbstractArt, etc.
- **Method**: Reddit JSON API (`https://www.reddit.com/r/{sub}.json`) — no auth required
- **What it pulls**: Post title, author, image URL (i.redd.it, imgur), score, comment count
- **Theme mapping**: Subreddit names are matched to ArtVerse themes
- **Output**: Normalized artist cards with `source: "reddit"`
- **Rate limit**: 1 request/sec, standard Reddit scraping rules

### 2. RSS (`scrapers/rss_scraper.py`)
- **Source**: Art blogs, gallery RSS feeds, museum announcement feeds
- **Method**: Standard RSS/Atom parsing via `feedparser` or `xml.etree`
- **What it pulls**: Post title, description, author, enclosure image, pub date
- **Theme mapping**: Keyword matching on title/description text
- **Output**: Normalized artist cards with `source: "rss"`
- **Flexibility**: Feed URLs are configurable — swap in any art RSS feed

### 3. Flickr (`scrapers/flickr_scraper.py`)
- **Source**: Flickr public API
- **Method**: `flickr.photos.search` endpoint with relevant art tags
- **What it pulls**: Photo title, owner username, image URL (farm/server/id pattern),
  view count, tags
- **Theme mapping**: Tags matched to ArtVerse themes (e.g., tag "portrait" → Portrait theme)
- **Output**: Normalized artist cards with `source: "flickr"`
- **Note**: Public API, no key required for basic search

### 4. ArtStation (`scrapers/artstation_scraper.py`)
- **Source**: ArtStation public API (`/api/v2/projects.json`)
- **Method**: HTTP GET with theme/medium query params
- **What it pulls**: Project title, artist name, cover image, likes, views, medium tags
- **Theme mapping**: ArtStation categories mapped to ArtVerse theme names
- **Output**: Normalized artist cards with `source: "artstation"`
- **Note**: Public feed endpoints, no auth required

### 5. Artsy (`scrapers/artsy_scraper.py`)
- **Source**: Artsy public API
- **Method**: Artsy v2 API with genre/medium filters
- **What it pulls**: Artist name, artwork title, image, gallery affiliation, price range
- **Theme mapping**: Artsy gene/gene family names mapped to ArtVerse themes
- **Output**: Normalized artist cards with `source: "artsy"`
- **Note**: Richer institutional data — gallery names, auction history when public

### 6. DeviantArt (`scrapers/deviantart_scraper.py`)
- **Source**: DeviantArt public browse API
- **Method**: `/api/v1/oauth2/browse/tags` or `/browse/newest`
- **What it pulls**: Deviation title, artist username, thumbnail URL, favorites, views
- **Theme mapping**: DA tags matched to ArtVerse themes
- **Output**: Normalized artist cards with `source: "deviantart"`
- **Note**: Large volume community source — good for emerging/amateur discovery

---

## Normalized Artist Card Schema

All scrapers must return this shape (minimum viable fields):

```json
{
  "name":           "Artist Name",
  "slug":           "artist-name",
  "theme":          "Portrait",
  "location":       "Brooklyn, NY",
  "image_url":      "https://...",
  "work_title":     "Title of featured work",
  "short_bio":      "2-3 sentence bio...",
  "artverse_score": 75,
  "source":         "reddit",
  "links": {
    "portfolio":  "https://...",
    "instagram":  "https://..."
  },
  "community": {
    "followers": 0,
    "watchers":  0
  },
  "emotional_tags": [],
  "price_history":  [],
  "price_velocity": {"current": 0, "projected_next": 0, "trend": "", "label": ""}
}
```

---

## The Curated Feed (Default Source)

When `source=curated` (default), ArtVerse bypasses all scrapers and reads directly
from `data/emerging_artists.json`. This is the hand-curated, vetted dataset —
the "editorial picks" that represent ArtVerse's curatorial voice.

Curators manage this file via:
- `/admin` — web UI form (add/remove artists)
- `/api/artists/add` — JSON POST
- `/api/artists/remove` — JSON POST
- Direct JSON edit in the file

---

## Adding a New Feed Source

1. Create `scrapers/my_source_scraper.py` with a `fetch_my_source(theme)` function
2. Return a list of normalized artist card dicts (schema above)
3. In `app.py`, add to DISPATCH: `'my_source': fetch_my_source`
4. Import it at the top of `app.py`
5. The frontend sidebar automatically shows new sources from `/api/themes`

---

## Data Flow Diagram

```
Browser (FEEDS page)
    │
    ├── GET /api/feed-artists?source=reddit&theme=Portrait
    │       │
    │       ▼
    │   app.py → DISPATCH['reddit'] → fetch_reddit('Portrait')
    │       │
    │       ▼
    │   Reddit JSON API → raw posts → normalize → artist cards
    │       │
    │       ▼
    │   JSON response [{name, image_url, theme, ...}, ...]
    │
    └── Renders artist cards in feed grid
```

---

## Current Feed Status

| Source     | Auth Required | Data Quality | Volume   | Status  |
|-----------|--------------|-------------|----------|---------|
| curated   | None         | Highest     | ~5-50    | ✅ Live |
| reddit    | None         | Medium      | 25-100   | ✅ Live |
| rss       | None         | High        | 10-50    | ✅ Live |
| flickr    | None (basic) | Medium      | 50-200   | ✅ Live |
| artstation| None         | High        | 20-100   | ✅ Live |
| artsy     | None (public)| Very High   | 10-40    | ✅ Live |
| deviantart| OAuth needed | Medium      | 50-500   | ⚠️ Partial |
