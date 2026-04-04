"""Cleveland Museum of Art — keyless open access."""
import requests

def fetch_cleveland(theme: str):
    try:
        r = requests.get("https://openaccess-api.clevelandart.org/api/artworks/",
            params={"q": theme, "has_image": "1", "limit": 20}, timeout=10)
        out = []
        for d in r.json().get("data", []):
            img = (d.get("images") or {}).get("web", {}).get("url","")
            if not img:
                continue
            creators = d.get("creators") or [{}]
            artist   = creators[0].get("description","Unknown artist")
            medium   = d.get("technique","") or d.get("type","")
            dept     = d.get("department","")
            culture  = d.get("culture","")
            date     = d.get("creation_date","")
            bio      = f"{medium}. " if medium else ""
            bio     += f"{culture}, {date}." if culture else (date+"." if date else "")
            bio      = bio.strip() or f"From the Cleveland Museum of Art {dept} collection."
            out.append({
                "name": artist,
                "theme": theme,
                "image_url": img,
                "work_title": d.get("title") or "Untitled",
                "location": culture,
                "short_bio": bio,
                "artverse_score": None,
                "museum": "Cleveland Museum of Art",
                "source": "Cleveland Open Access Collection",
                "work_source_url": d.get("url",""),
                "work_source_label": "View at CMA",
                "links": {}
            })
        return out
    except Exception:
        return []
