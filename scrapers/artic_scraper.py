"""Art Institute of Chicago — keyless."""
import requests

def fetch_artic(theme: str):
    try:
        r = requests.get("https://api.artic.edu/api/v1/artworks/search",
            params={"q": theme,
                    "fields": "id,title,image_id,artist_title,medium_display,place_of_origin,artwork_type_title,date_display",
                    "limit": 20}, timeout=10)
        out = []
        for d in r.json().get("data", []):
            iid = d.get("image_id")
            if not iid:
                continue
            img = f"https://www.artic.edu/iiif/2/{iid}/full/600,/0/default.jpg"
            artist = d.get("artist_title") or "Unknown artist"
            medium = d.get("medium_display","")
            origin = d.get("place_of_origin","")
            date   = d.get("date_display","")
            atype  = d.get("artwork_type_title","")
            bio    = f"{atype}, {medium}. " if medium else ""
            bio   += f"{origin}, {date}." if origin else (date + "." if date else "")
            bio    = bio.strip() or "From the Art Institute of Chicago permanent collection."
            out.append({
                "name": artist,
                "theme": theme,
                "image_url": img,
                "work_title": d.get("title") or "Untitled",
                "location": origin,
                "short_bio": bio,
                "artverse_score": None,
                "museum": "Art Institute of Chicago",
                "source": "ArtIC Open Access Collection",
                "work_source_url": f"https://www.artic.edu/artworks/{d.get('id','')}",
                "work_source_label": "View at ArtIC",
                "links": {}
            })
        return out
    except Exception:
        return []
