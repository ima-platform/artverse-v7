"""Met Open Access — keyless. Hard rule: image required. Emotional depth from museum data."""
import requests

def fetch_met(theme: str):
    try:
        r = requests.get(
            "https://collectionapi.metmuseum.org/public/collection/v1/search",
            params={"q": theme, "hasImages": "true"}, timeout=10)
        ids = (r.json().get("objectIDs") or [])[:20]
        out = []
        for oid in ids:
            try:
                d = requests.get(
                    f"https://collectionapi.metmuseum.org/public/collection/v1/objects/{oid}",
                    timeout=8).json()
                img = d.get("primaryImageSmall") or d.get("primaryImage", "")
                if not img or "example.com" in img:
                    continue
                artist = d.get("artistDisplayName") or "Unknown artist"
                era    = d.get("artistBeginDate","") + ("–"+d.get("artistEndDate","") if d.get("artistEndDate") else "")
                medium = d.get("medium","")
                dept   = d.get("department","")
                bio    = f"{artist} ({era}) — {medium}. " if era or medium else ""
                bio   += f"Part of the Met's {dept} collection." if dept else "From the Metropolitan Museum of Art permanent collection."
                out.append({
                    "name": artist,
                    "theme": theme,
                    "image_url": img,
                    "work_title": d.get("title") or "Untitled",
                    "location": d.get("country") or d.get("culture") or "",
                    "short_bio": bio.strip(),
                    "artverse_score": None,
                    "museum": "The Metropolitan Museum of Art",
                    "source": "Met Open Access Collection",
                    "work_source_url": d.get("objectURL",""),
                    "work_source_label": "View at the Met",
                    "links": {}
                })
            except Exception:
                continue
        return out
    except Exception:
        return []
