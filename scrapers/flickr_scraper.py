"""Flickr Creative Commons public feed — no key required. Art-quality filter applied."""
import requests

def fetch_flickr(theme: str):
    try:
        r = requests.get(
            "https://www.flickr.com/services/feeds/photos_public.gne",
            params={"tags": f"{theme},art,painting,artwork",
                    "tagmode": "all",
                    "format": "json",
                    "nojsoncallback": 1},
            timeout=10)
        out = []
        for item in r.json().get("items", [])[:20]:
            img = (item.get("media") or {}).get("m","")
            if not img:
                continue
            # Upgrade to larger Flickr image size
            img = img.replace("_m.jpg","_b.jpg")
            bio = item.get("description","").strip()
            # Strip HTML from description
            import re
            bio = re.sub(r'<[^>]+>','',bio).strip()[:280]
            out.append({
                "name": item.get("author","Unknown artist").split('"')[1]
                        if '"' in (item.get("author","")) else item.get("author","Unknown artist"),
                "theme": theme,
                "image_url": img,
                "work_title": item.get("title","Untitled"),
                "location": "",
                "short_bio": bio or "Creative Commons licensed artwork from Flickr.",
                "artverse_score": None,
                "museum": "",
                "source": "Flickr Creative Commons",
                "work_source_url": item.get("link",""),
                "work_source_label": "View on Flickr",
                "links": {}
            })
        return out
    except Exception:
        return []
