import os, requests

API = "https://www.deviantart.com/api/v1/oauth2"
THEME_TAGS = {
    "Portrait":  "portrait",
    "Landscape": "landscape",
    "Abstract":  "abstract",
    "Street":    "street photography",
    "all":       "fine art painting",
}

def _token():
    cid = os.getenv("DEVIANTART_CLIENT_ID", "")
    cs  = os.getenv("DEVIANTART_CLIENT_SECRET", "")
    if not cid or not cs:
        return None
    r = requests.post(API + "/token",
        data={"grant_type": "client_credentials", "client_id": cid, "client_secret": cs},
        timeout=10)
    return r.json().get("access_token")

def fetch_deviantart(theme: str, limit: int = 12):
    token = _token()
    if not token:
        return []
    tag     = THEME_TAGS.get(theme, THEME_TAGS["all"])
    headers = {"Authorization": "Bearer " + token}
    results, seen = [], set()
    try:
        r = requests.get(API + "/browse/tags",
            params={"tag": tag, "limit": min(limit * 2, 24)},
            headers=headers, timeout=15)
        for d in r.json().get("results", []):
            if len(results) >= limit:
                break
            author = d.get("author") or {}
            name   = author.get("username", "")
            if not name or name in seen:
                continue
            content = d.get("content") or d.get("preview") or {}
            img     = content.get("src", "")
            if not img:
                thumbs = d.get("thumbs") or []
                img = thumbs[-1].get("src", "") if thumbs else ""
            if not img or not img.startswith("http"):
                continue
            seen.add(name)
            results.append({
                "name": name, "theme": theme, "image_url": img,
                "work_title": d.get("title", "Untitled")[:120], "location": "",
                "short_bio": d.get("excerpt", "")[:280] or "Artist on DeviantArt.",
                "artverse_score": None, "source": "DeviantArt",
                "work_source_url": d.get("url", ""),
                "work_source_label": "View on DeviantArt",
                "links": {"portfolio": "https://www.deviantart.com/" + name},
                "favorites": d.get("stats", {}).get("favourites", 0),
            })
    except Exception:
        return []
    return results
