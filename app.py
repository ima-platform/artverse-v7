from flask import request, jsonify, send_file
from datetime import datetime, timezone
from pathlib import Path
from flask import Flask, jsonify, request, redirect, render_template_string, abort
from scrapers.reddit_scraper import fetch_reddit
from scrapers.rss_scraper import fetch_rss
from scrapers.flickr_scraper import fetch_flickr
from scrapers.artstation_scraper import fetch_artstation
from scrapers.artsy_scraper import fetch_artsy
from scrapers.deviantart_scraper import fetch_deviantart
import json, os, random, logging

logger = logging.getLogger(__name__)

app = Flask(__name__, static_folder='.', static_url_path='', template_folder='.')
DATA_FILE = os.path.join('data', 'emerging_artists.json')

THEMES = {
    "Portrait":    {"emotion": "Intimacy & Identity",   "hook": "Every face tells a story only the brave choose to see.",        "color": "#c4894a"},
    "Landscape":   {"emotion": "Wonder & Solitude",     "hook": "Some places exist only when an artist shows you where to look.", "color": "#4a8fc4"},
    "Abstract":    {"emotion": "Transcendence",         "hook": "What cannot be said is what the canvas speaks.",                "color": "#9b4ac4"},
    "Street":      {"emotion": "Raw Energy",            "hook": "The city is always speaking. These artists translate.",         "color": "#c44a4a"},
    "Still Life":  {"emotion": "Quiet Presence",        "hook": "Everything ordinary becomes extraordinary when you truly look.", "color": "#4ac47a"},
    "Photography": {"emotion": "Frozen Moment",         "hook": "A single frame can hold a lifetime.",                           "color": "#c4c44a"},
    "Mixed Media": {"emotion": "Boundless Form",        "hook": "Some truths need more than one language to be told.",           "color": "#4ac4c4"},
    "Sculpture":   {"emotion": "Physical Presence",     "hook": "Space is not empty — it waits for the sculptor's hand.",       "color": "#a44ac4"},
}

LIVE_EVENTS = [
    {"type": "studio",    "artist": "Nova Reyes",  "message": "shared a work-in-progress from her Brooklyn studio",            "time": "2 min ago",  "icon": "🎨"},
    {"type": "milestone", "artist": "Aria Chen",   "message": "just reached 500 followers on ArtVerse",                        "time": "15 min ago", "icon": "✨"},
    {"type": "gallery",   "artist": "Kofi Adjei",  "message": "is now being watched by Blue Room Gallery, NYC",                "time": "1 hr ago",   "icon": "🏛"},
    {"type": "community", "artist": "Lena Ortiz",  "message": "a Santa Fe collector just expressed interest in Desert Signals", "time": "2 hrs ago",  "icon": "💫"},
    {"type": "studio",    "artist": "Mika Tanaka", "message": "posted a dispatch — new Osaka series beginning",                "time": "3 hrs ago",  "icon": "🌅"},
    {"type": "milestone", "artist": "Nova Reyes",  "message": "City Echoes has been viewed 1,200 times this week",             "time": "5 hrs ago",  "icon": "👁"},
    {"type": "community", "artist": "Aria Chen",   "message": "3 collectors added Neon Silence to their watchlists today",    "time": "6 hrs ago",  "icon": "♥"},
]


def load_artists():
    with open(DATA_FILE, 'r', encoding='utf-8') as f:
        return json.load(f)

def save_artists(data):
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2)


# ── Page routes ────────────────────────────────────────────────────────────────

@app.route('/')
def index():
    return app.send_static_file('artverse-v6-foundation.html')

@app.route('/feeds')
def feeds_page():
    return app.send_static_file('artverse-v6-feeds.html')


# ── Read API ───────────────────────────────────────────────────────────────────

@app.route('/api/themes')
def get_themes():
    return jsonify({"themes": list(THEMES.keys()), "detail": THEMES})

@app.route('/api/artists')
def get_artists():
    theme = request.args.get('theme')
    data = load_artists()
    artists = data['artists']
    if theme:
        artists = [a for a in artists if a.get('theme') == theme]
    return jsonify({"artists": artists, "count": len(artists)})

@app.route('/api/artist/<slug>')
def get_artist(slug):
    data = load_artists()
    for a in data['artists']:
        if a.get('slug', '').lower() == slug.lower() or \
           a['name'].lower().replace(' ', '-') == slug.lower():
            return jsonify(a)
    abort(404)

@app.route('/api/feed/live')
def live_feed():
    return jsonify({"events": LIVE_EVENTS})

@app.route('/api/stats')
def stats():
    data = load_artists()
    return jsonify({
        "total_artists":     len(data['artists']),
        "themes":            len(set(a['theme'] for a in data['artists'])),
        "live_viewers":      random.randint(28, 142),
        "dispatches_today":  7,
        "following_tonight": random.randint(84, 310)
    })

@app.route('/api/metrics')
def av5_metrics():
    data = load_artists()
    artists = data.get('artists', [])
    if not artists:
        return jsonify({"av_score": "—", "price_velocity": "—",
                        "gallery_watchers": "—", "live_signal": "—"})
    scores = [a.get('artverse_score') for a in artists
              if isinstance(a.get('artverse_score'), (int, float))]
    av_score = round(sum(scores) / len(scores), 1) if scores else 0
    with_history = [a for a in artists if a.get('price_history')]
    rising = sum(
        1 for a in with_history
        if len(a['price_history']) >= 2 and
           a['price_history'][-1].get('price', 0) > a['price_history'][0].get('price', 0)
    )
    if with_history:
        pvel = f"+{round(rising / len(with_history) * 100)}% trending up"
    else:
        high = len([a for a in artists if isinstance(a.get('artverse_score'), (int, float))
                    and a['artverse_score'] >= 80])
        pvel = f"+{min(99, round(high / max(len(artists), 1) * 100))}% momentum"
    represented = len([a for a in artists
                       if a.get('gallery_representation', '').lower()
                       not in ('', 'independent', 'none')])
    watching = len([a for a in artists if a.get('community', {}).get('watchers', 0) > 0])
    return jsonify({
        "av_score":         f"{av_score}/100",
        "price_velocity":   pvel,
        "gallery_watchers": f"{represented + watching} institutions",
        "live_signal":      f"{random.randint(28, 142)} people here now"
    })

@app.route('/api/feed-artists')
def av5_feed_artists():
    source = request.args.get('source', 'curated')
    theme  = request.args.get('theme', 'all')
    DISPATCH = {
        'reddit':     fetch_reddit,
        'rss':        fetch_rss,
        'flickr':     fetch_flickr,
        'artstation': fetch_artstation,
        'artsy':      fetch_artsy,
        'deviantart': fetch_deviantart,
    }
    if source == 'curated':
        data = load_artists()
        artists = data.get('artists', [])
        if theme != 'all':
            artists = [a for a in artists if a.get('theme') == theme]
        return jsonify({"artists": artists, "source": source, "theme": theme, "count": len(artists)})
    fn = DISPATCH.get(source)
    if not fn:
        return jsonify({"artists": [], "source": source, "theme": theme})
    try:
        artists = fn(theme)
    except Exception as e:
        logger.error(f"Feed error [{source}]: {e}")
        return jsonify({"error": str(e)}), 500
    return jsonify({"artists": artists, "source": source, "theme": theme, "count": len(artists)})

@app.route('/api/express-interest', methods=['POST'])
def express_interest():
    payload = request.get_json(silent=True) or {}
    logger.info(f"Collector interest: {payload.get('artist')} at {payload.get('timestamp')}")
    return jsonify({"status": "recorded"})


# ── v6 Write API ───────────────────────────────────────────────────────────────

@app.route('/api/artists/add', methods=['POST'])
def api_add_artist():
    payload = request.get_json(force=True, silent=True) or {}
    required = ['name', 'theme', 'location', 'work_title', 'short_bio']
    missing = [k for k in required if not str(payload.get(k, '')).strip()]
    if missing:
        return jsonify({'ok': False, 'error': f"Missing: {', '.join(missing)}"}), 400
    data = load_artists()
    theme = payload['theme']
    artist = {
        'name':             payload['name'].strip(),
        'slug':             payload['name'].strip().lower().replace(' ', '-'),
        'theme':            theme,
        'location':         payload.get('location', '').strip(),
        'image_url':        payload.get('image_url', '').strip(),
        'work_title':       payload.get('work_title', '').strip(),
        'short_bio':        payload.get('short_bio', '').strip(),
        'artverse_score':   int(payload.get('artverse_score') or 75),
        'rank':             len([a for a in data['artists'] if a.get('theme') == theme]) + 1,
        'emotional_tags':   payload.get('emotional_tags', []),
        'artist_statement': payload.get('artist_statement', ''),
        'story': '', 'studio_dispatch': {'message': '', 'time': ''},
        'journey_milestones': [],
        'community':        {'followers': 0, 'watchers': 0, 'live_signal': '', 'testimonials': []},
        'price_history':    [],
        'price_velocity':   {'current': 0, 'projected_next': 0, 'trend': '', 'label': ''},
        'gallery_status':   'Independent',
        'source':           'Added via ArtVerse Feeds admin',
        'links': {
            'portfolio': payload.get('portfolio_url', ''),
            'instagram': payload.get('instagram_url', ''),
        }
    }
    data['artists'].append(artist)
    save_artists(data)
    return jsonify({'ok': True, 'artist': artist})

@app.route('/api/artists/remove', methods=['POST'])
def api_remove_artist():
    payload = request.get_json(force=True, silent=True) or {}
    name = str(payload.get('name', '')).strip()
    if not name:
        return jsonify({'ok': False, 'error': 'name is required'}), 400
    data = load_artists()
    before = len(data['artists'])
    data['artists'] = [a for a in data['artists']
                       if a.get('name', '').strip().lower() != name.lower()]
    if before == len(data['artists']):
        return jsonify({'ok': False, 'error': f'Not found: {name}'}), 404
    save_artists(data)
    return jsonify({'ok': True, 'removed': before - len(data['artists'])})


# ── Admin (HTML forms) ─────────────────────────────────────────────────────────

ADMIN_TMPL = """<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><title>ArtVerse Admin</title>
<style>
body{font-family:sans-serif;background:#111;color:#eee;padding:2rem}
table{width:100%;border-collapse:collapse;margin-bottom:2rem}
th,td{padding:.5rem 1rem;border:1px solid #333;text-align:left}
th{background:#222}
form.add{background:#1a1a1a;padding:1.5rem;border-radius:8px;max-width:500px}
input,select,textarea{width:100%;padding:.4rem;background:#222;border:1px solid #444;color:#eee;border-radius:4px;margin-bottom:.75rem}
button{padding:.5rem 1.2rem;background:#4f98a3;color:#000;border:none;border-radius:4px;cursor:pointer;font-weight:700}
a{color:#4f98a3}
</style></head><body>
<p><a href="/">← Back to ArtVerse</a></p>
<h1>ArtVerse Admin</h1>
<table>
<thead><tr><th>Name</th><th>Theme</th><th>Location</th><th>Score</th><th>Action</th></tr></thead>
<tbody>
{% for a in artists %}
<tr>
  <td>{{ a.name }}</td><td>{{ a.theme }}</td>
  <td>{{ a.location }}</td><td>{{ a.artverse_score }}</td>
  <td><form method="POST" action="/admin/remove/{{ a.name }}" style="margin:0">
    <button type="submit">Remove</button></form></td>
</tr>
{% endfor %}
</tbody></table>
<form class="add" method="POST" action="/admin/add">
<h2>Add New Artist</h2>
<label>Name</label><input name="name" required>
<label>Theme</label>
<select name="theme">{% for t in themes %}<option>{{ t }}</option>{% endfor %}</select>
<label>Location</label><input name="location">
<label>Work Title</label><input name="work_title">
<label>Short Bio</label><textarea name="short_bio" rows="3"></textarea>
<label>Artist Statement</label><textarea name="artist_statement" rows="2"></textarea>
<label>Emotional Tags (comma-separated)</label><input name="emotional_tags">
<label>Image URL</label><input name="image_url" type="url">
<label>Portfolio URL</label><input name="portfolio_url" type="url">
<label>Instagram URL</label><input name="instagram_url" type="url">
<label>ArtVerse Score (0-100)</label>
<input name="artverse_score" type="number" min="0" max="100" value="75">
<button type="submit">Add Artist to Feed</button>
</form></body></html>"""

@app.route('/admin')
def admin():
    data = load_artists()
    return render_template_string(ADMIN_TMPL, artists=data['artists'], themes=list(THEMES.keys()))

@app.route('/admin/add', methods=['POST'])
def admin_add():
    data = load_artists()
    tags = [t.strip() for t in request.form.get('emotional_tags', '').split(',') if t.strip()]
    artist = {
        "name":             request.form['name'],
        "slug":             request.form['name'].lower().replace(' ', '-'),
        "theme":            request.form['theme'],
        "location":         request.form.get('location', ''),
        "image_url":        request.form.get('image_url', ''),
        "work_title":       request.form.get('work_title', ''),
        "short_bio":        request.form.get('short_bio', ''),
        "artverse_score":   int(request.form.get('artverse_score', 75)),
        "rank":             len([a for a in data['artists'] if a['theme'] == request.form['theme']]) + 1,
        "emotional_tags":   tags,
        "artist_statement": request.form.get('artist_statement', ''),
        "story": "", "studio_dispatch": {"message": "", "time": ""},
        "journey_milestones": [],
        "community":    {"followers": 0, "watchers": 0, "live_signal": "", "testimonials": []},
        "price_history": [],
        "price_velocity": {"current": 0, "projected_next": 0, "trend": "", "label": ""},
        "gallery_status": "Independent",
        "source": "Added via ArtVerse admin",
        "links": {"portfolio": request.form.get('portfolio_url', ''),
                  "instagram": request.form.get('instagram_url', '')}
    }
    data['artists'].append(artist)
    save_artists(data)
    return redirect('/admin')

@app.route('/admin/remove/<name>', methods=['POST'])
def admin_remove(name):
    data = load_artists()
    data['artists'] = [a for a in data['artists'] if a['name'] != name]
    save_artists(data)
    return redirect('/admin')


# ── Run ────────────────────────────────────────────────────────────────────────

@app.route("/feeds")
def artverse_v7_feeds_page():
    return send_file(str(Path(__file__).resolve().parent / "artverse-v6-feeds.html"))

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=8082, debug=True)