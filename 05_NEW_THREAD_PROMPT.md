# ArtVerse v7 — New Thread Context Prompt
*Paste this entire document at the start of a new Perplexity thread*

---

## Project: ArtVerse v7
**Location**: `\\wsl.localhost\Ubuntu\home\ima\projects\artverse-v7`
**Stack**: Python 3 / Flask / Vanilla HTML+CSS+JS / No frameworks
**Running on**: `http://127.0.0.1:8082`
**GitHub**: (to be configured)

---

## What ArtVerse Is
ArtVerse is a web-based artist discovery platform — NOT a marketplace. It connects
emerging artists with collectors, curators, and art lovers through emotional
storytelling, live signal, and curated feeds. The tagline is:
**"Where art finds its people."**

---

## Current Working State (as of April 2026)
The application has two pages:

1. **Homepage** (`/`) → serves `artverse-v6-foundation.html`
   - Features a full-screen artist spotlight ("On Stage Tonight")
   - Nav: DISCOVER | ALL ARTISTS | FEEDS | METRICS | CURATORS
   - FEEDS nav button links to `/feeds`

2. **Feeds Page** (`/feeds`) → serves `artverse-v6-feeds.html`
   - Left sidebar: feed sources (curated, reddit, flickr, artstation, artsy, rss, deviantart)
   - Artist cards grid with filtering by theme, score, source
   - Admin panel (slide-in) to add/remove artists
   - Live scrape status indicator

3. **Admin** (`/admin`) → inline Flask template
   - Table of current artists with remove buttons
   - Add artist form

---

## File Structure
```
artverse-v7/
├── app.py                          ← Flask server (SINGLE entry point)
├── artverse-v6-foundation.html     ← Homepage
├── artverse-v6-feeds.html          ← Feeds explorer
├── data/
│   └── emerging_artists.json       ← Master artist data (read/write)
└── scrapers/
    ├── reddit_scraper.py
    ├── rss_scraper.py
    ├── flickr_scraper.py
    ├── artstation_scraper.py
    ├── artsy_scraper.py
    └── deviantart_scraper.py
```

---

## Key Design Principles

### The Grateful Dead Model
The platform is built on emotional connection, not transactional logic:
- **Live Signal**: Always something happening — ticker events, studio dispatches
- **Artist Journey**: Statement, milestones, dispatch — the backstory
- **Collector as Community**: "Express Interest" not "Buy Now" — belonging first
- **Price Velocity**: Directional momentum ("+62% trending up") not price tags
- **Themed Experiences**: Each theme has an emotion + poetic hook, not just a label

### Feed-Driven Architecture
- All artist data flows through `data/emerging_artists.json`
- 6 live scrapers (reddit, rss, flickr, artstation, artsy, deviantart) plug into
  a dispatch router in `app.py`
- Adding a new source = 1 new scraper file + 1 line in DISPATCH dict
- Frontend is source-agnostic — all scrapers return the same normalized schema

---

## Themes & Emotional Index
| Theme       | Emotion               |
|------------|----------------------|
| Portrait    | Intimacy & Identity  |
| Landscape   | Wonder & Solitude    |
| Abstract    | Transcendence        |
| Street      | Raw Energy           |
| Still Life  | Quiet Presence       |
| Photography | Frozen Moment        |
| Mixed Media | Boundless Form       |
| Sculpture   | Physical Presence    |

---

## API Endpoints
- `GET /api/artists?theme=Portrait` — filtered artist list
- `GET /api/themes` — all themes with emotion/color/hook
- `GET /api/stats` — platform stats
- `GET /api/metrics` — AV Score, price velocity, gallery watchers
- `GET /api/feed/live` — live event ticker
- `GET /api/feed-artists?source=reddit&theme=Portrait` — scraped artists
- `POST /api/artists/add` — add artist to feed
- `POST /api/artists/remove` — remove artist from feed
- `POST /api/express-interest` — collector interest signal

---

## How to Run
```bash
cd /home/ima/projects/artverse-v7
python app.py
# → http://127.0.0.1:8082
```

---

## What I Need Help With Next
[DESCRIBE YOUR NEXT TASK HERE]

---

## Important Rules for This Thread
- All file updates go directly to `\\wsl.localhost\Ubuntu\home\ima\projects\artverse-v7`
- Provide WSL bash commands that can be pasted directly — no file downloads
- Keep app.py as the single backend file
- Keep HTML as self-contained files (no separate CSS/JS files)
- Use `sed -i` or inline Python for targeted patches rather than full rewrites
  unless a full rewrite is explicitly requested
