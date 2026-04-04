import os, requests

API = "https://api.artsy.net/api"
GENE_MAP = {
    "Portrait":  "portraiture",
    "Landscape": "landscape",
    "Abstract":  "abstract-art",
    "Street":    "street-art",
    "all":       "contemporary-art",
}

def _token():
    cid = os.getenv("ARTSY_CLIENT_ID", "")
    cs  = os.getenv("ARTSY_CLIENT_SECRET", "")
    if not cid or not cs:
        return None
    r = requests.post(API + "/tokens/xapp_token",
        data={"client_id": cid, "client_secret": cs}, timeout=10)
    return r.json().get("token")

def fetch_artsy(theme: str, limit: int = 12):
    token = _token()
    if not token:
        return []
    headers = {"X-XAPP-Token": token}
    gene    = GENE_MAP.get(theme, GENE_MAP["all"])
    results, seen = [], set()
    try:
        gr     = requests.get(API + "/genes", params={"term": gene}, headers=headers, timeout=10)
        genes  = gr.json().get("_embedded", {}).get("genes", [])
        if not genes:
            return []
        gene_id = genes[0]["id"]
        ar = requests.get(API + "/artists",
            params={"gene_id": gene_id, "size": limit * 2, "published_artworks": "true"},
            headers=headers, timeout=15)
        for a in ar.json().get("_embedded", {}).get("artists", []):
            if len(results) >= limit:
                break
            if a.get("deathday"):
                continue
            name = a.get("name", "")
            if not name or name in seen:
                continue
            links = a.get("_links", {})
            img   = (links.get("thumbnail") or {}).get("href", "")
            if not img or "missing" in img:
                continue
            seen.add(name)
            bio       = a.get("biography", "")[:280] or "Contemporary artist on Artsy."
            location  = a.get("location", "") or a.get("hometown", "")
            permalink = (links.get("permalink") or {}).get("href", "")
            results.append({
                "name": name, "theme": theme, "image_url": img,
                "work_title": "Contemporary Work", "location": location,
                "short_bio": bio, "artverse_score": 72 if a.get("target_supply") else 60,
                "source": "Artsy", "work_source_url": permalink,
                "work_source_label": "View on Artsy",
                "links": {"portfolio": permalink},
                "nationality": a.get("nationality", ""),
            })
    except Exception:
        return []
    return results
