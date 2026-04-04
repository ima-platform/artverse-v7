# ArtVerse v7 — Architecture Overview
*Last updated: April 2026*

## What ArtVerse Is
ArtVerse is a web platform that creates emotional connections between emerging artists
and collectors, curators, and art lovers. It is NOT a marketplace — it is a discovery
engine built on the principle that art finds its people through story, signal, and
authentic community presence.

## Core Philosophy
- **Light-weight lens**: ArtVerse does not own or host artist work. It acts as a curated
  window onto external feeds, portfolios, and social signals.
- **Feed-driven**: All artist data flows through a single normalized JSON feed
  (`data/emerging_artists.json`), not hardwired APIs.
- **Emotionally indexed**: Every theme (Portrait, Landscape, etc.) carries an emotional
  hook and color — not just a category label.

---

## Technology Stack

| Layer        | Technology                          | Role                              |
|-------------|-------------------------------------|-----------------------------------|
| Backend      | Python 3 / Flask                   | API server, page routing          |
| Data Store   | `data/emerging_artists.json`        | Artist feed (read/write)          |
| Scrapers     | 6 modules in `scrapers/`            | Live data ingestion from web      |
| Frontend     | Vanilla HTML/CSS/JS (no framework)  | Two-page SPA feel                 |
| Fonts        | DM Serif Display + Satoshi/Inter    | Editorial typography              |
| Icons        | Lucide (CDN)                        | UI iconography                    |

---

## File Structure (v7)

```
artverse-v7/
├── app.py                          ← Flask server (single entry point)
├── artverse-v6-foundation.html     ← Homepage / Discovery page
├── artverse-v6-feeds.html          ← Live Feeds explorer page
├── data/
│   └── emerging_artists.json       ← Master artist data feed
└── scrapers/
    ├── reddit_scraper.py
    ├── rss_scraper.py
    ├── flickr_scraper.py
    ├── artstation_scraper.py
    ├── artsy_scraper.py
    └── deviantart_scraper.py
```

---

## Page Routes

| URL       | Serves                              | Purpose                        |
|-----------|-------------------------------------|--------------------------------|
| `/`       | `artverse-v6-foundation.html`       | Homepage / artist spotlight    |
| `/feeds`  | `artverse-v6-feeds.html`            | Live feed explorer             |
| `/admin`  | Inline Flask template               | Curator admin panel            |

---

## API Endpoints

| Endpoint               | Method | Description                             |
|-----------------------|--------|-----------------------------------------|
| `/api/artists`         | GET    | All artists, optionally filtered by theme |
| `/api/artist/<slug>`   | GET    | Single artist by slug                   |
| `/api/themes`          | GET    | All themes with emotion + color data    |
| `/api/stats`           | GET    | Platform statistics                     |
| `/api/metrics`         | GET    | AV Score, price velocity, gallery watchers |
| `/api/feed/live`       | GET    | Live event ticker data                  |
| `/api/feed-artists`    | GET    | Artists from any feed source            |
| `/api/artists/add`     | POST   | Add artist to JSON feed                 |
| `/api/artists/remove`  | POST   | Remove artist from JSON feed            |
| `/api/express-interest`| POST   | Collector interest signal               |

---

## Themes & Emotional Index

| Theme       | Emotion               | Hook                                                         |
|------------|----------------------|--------------------------------------------------------------|
| Portrait    | Intimacy & Identity  | Every face tells a story only the brave choose to see.       |
| Landscape   | Wonder & Solitude    | Some places exist only when an artist shows you where to look.|
| Abstract    | Transcendence        | What cannot be said is what the canvas speaks.               |
| Street      | Raw Energy           | The city is always speaking. These artists translate.        |
| Still Life  | Quiet Presence       | Everything ordinary becomes extraordinary when you truly look.|
| Photography | Frozen Moment        | A single frame can hold a lifetime.                          |
| Mixed Media | Boundless Form       | Some truths need more than one language to be told.          |
| Sculpture   | Physical Presence    | Space is not empty — it waits for the sculptor's hand.       |

---

## Running Locally

```bash
cd /home/ima/projects/artverse-v7
python app.py
# Open http://127.0.0.1:8082
```

## GitHub
```bash
cd /home/ima/projects/artverse-v7
git init && git add . && git commit -m "ArtVerse v7 — clean baseline"
git remote add origin https://github.com/YOUR_USERNAME/artverse-v7.git
git push -u origin main
```
