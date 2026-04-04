import requests, math

THEME_TAGS = {
    "Portrait":  ["portrait","figure","character"],
    "Landscape": ["environment","landscape","scenery"],
    "Abstract":  ["abstract","conceptual","digital-art"],
    "Street":    ["urban","street","city"],
    "all":       ["painting","fine-art","illustration"],
}

def _av_score(p, user):
    likes    = p.get("likes_count", 0)
    views    = p.get("views_count", 1)
    comments = p.get("comments_count", 0)
    followers= user.get("followers_count", 0)
    ratio    = (likes + comments * 3) / max(views, 1) * 100
    f_score  = min(30, math.log1p(followers) * 2.5)
    e_score  = min(50, ratio * 10)
    return min(99, int(20 + f_score + e_score))

def fetch_artstation(theme: str, limit: int = 12):
    tags = THEME_TAGS.get(theme, THEME_TAGS["all"])
    session = requests.Session()
    session.headers.update({
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
        "Referer": "https://www.artstation.com/"
    })
    results, seen = [], set()
    for tag in tags:
        if len(results) >= limit:
            break
        try:
            r = session.get(
                "https://www.artstation.com/api/v2/community/explore/projects/trending.json",
                params={"page": 1, "per_page": 20, "tags": tag},
                timeout=15
            )
            r.raise_for_status()
            for p in r.json().get("data", []):
                if len(results) >= limit:
                    break
                user     = p.get("user") or {}
                name     = user.get("full_name") or user.get("username", "")
                if not name or name in seen:
                    continue
                cover    = p.get("cover") or {}
                img_url  = cover.get("medium_image_url") or cover.get("small_image_url", "")
                if not img_url.startswith("http"):
                    continue
                seen.add(name)
                username = user.get("username", "")
                location = user.get("city") or user.get("country") or ""
                headline = user.get("headline") or ""
                bio      = headline[:280] if headline else "Professional artist on ArtStation."
                results.append({
                    "name": name,
                    "theme": theme,
                    "image_url": img_url,
                    "work_title": p.get("title", "Untitled")[:120],
                    "location": location,
                    "short_bio": bio,
                    "artverse_score": _av_score(p, user),
                    "source": "ArtStation",
                    "work_source_url": "https://www.artstation.com/artwork/" + p.get("hash_id",""),
                    "work_source_label": "View on ArtStation",
                    "links": {"portfolio": "https://www.artstation.com/" + username if username else ""},
                    "likes_count":      p.get("likes_count", 0),
                    "views_count":      p.get("views_count", 0),
                    "comments_count":   p.get("comments_count", 0),
                    "followers_count":  user.get("followers_count", 0),
                })
        except Exception:
            continue
    return results
