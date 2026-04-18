from pathlib import Path
import re

p = Path("/home/ima/projects/artverse-v7/artverse-v6-foundation.html")
html = p.read_text(encoding="utf-8")

old_ids = [
    "av-v7-home-nav-fix",
    "av-v7-home-nav-fix-script",
    "av-v7-home-hotfix-style",
    "av-v7-home-hotfix-script",
    "av-v7-home-fix2",
    "av-v7-home-fix2-script",
    "av-v7-home-forcefix",
    "av-v7-home-forcefix-script",
    "av-v7-home-hero-wirefix-style",
    "av-v7-home-hero-wirefix-script",
    "av-v7-home-feedsource-style",
    "av-v7-home-feedsource-script",
    "agd-home-feed-style",
    "agd-home-feed-script",
]

for rid in old_ids:
    html = re.sub(rf'<style id="{re.escape(rid)}">.*?</style>\s*', '', html, flags=re.S)
    html = re.sub(rf'<script id="{re.escape(rid)}">.*?</script>\s*', '', html, flags=re.S)

style = r"""
<style id="agd-home-feed-style">
.agd-home-nav{
  position:fixed !important;
  top:18px !important;
  right:24px !important;
  z-index:99999 !important;
  display:flex !important;
  align-items:stretch !important;
  gap:0 !important;
  background:rgba(10,10,14,.96) !important;
  border:1px solid rgba(255,255,255,.08) !important;
  box-shadow:0 10px 30px rgba(0,0,0,.28) !important;
  overflow:hidden !important;
}
.agd-home-nav a{
  display:flex !important;
  align-items:center !important;
  justify-content:center !important;
  min-height:54px !important;
  padding:0 28px !important;
  border-right:1px solid rgba(255,255,255,.08) !important;
  color:#d8d0c3 !important;
  text-decoration:none !important;
  text-transform:uppercase !important;
  letter-spacing:.18em !important;
  font-size:13px !important;
  background:transparent !important;
}
.agd-home-nav a:last-child{border-right:none !important}
.agd-home-nav a:hover,
.agd-home-nav a.active{
  background:#171411 !important;
  color:#f1e7d8 !important;
}
.agd-hide{display:none !important}

.agd-hero-meta{
  margin-top:18px;
  display:flex;
  flex-wrap:wrap;
  gap:10px;
}
.agd-pill{
  display:inline-flex;
  align-items:center;
  min-height:28px;
  padding:0 12px;
  border:1px solid rgba(255,255,255,.12);
  color:#d8cfbf;
  font-size:11px;
  letter-spacing:.08em;
  text-transform:uppercase;
  background:rgba(255,255,255,.03);
}
.agd-pill.emotion{
  color:#f0c86a;
  border-color:rgba(214,173,71,.35);
}

#agd-home-strip{
  max-width:1280px;
  margin:38px auto 72px;
  padding:0 28px;
}
#agd-home-strip .agd-head{
  display:flex;
  justify-content:space-between;
  align-items:end;
  gap:18px;
  flex-wrap:wrap;
  margin-bottom:20px;
}
#agd-home-strip .agd-kicker{
  margin:0 0 8px;
  color:#b08b53;
  font-size:11px;
  letter-spacing:.18em;
  text-transform:uppercase;
}
#agd-home-strip .agd-title{
  margin:0;
  color:#efe5d8;
  font-size:clamp(26px,3.4vw,40px);
  line-height:1;
}
#agd-home-strip .agd-sub{
  margin:10px 0 0;
  color:#b9aea2;
  max-width:760px;
  line-height:1.6;
}
#agd-home-strip .agd-link{
  display:inline-flex;
  align-items:center;
  justify-content:center;
  min-height:40px;
  padding:0 14px;
  color:#efe5d8;
  text-decoration:none;
  border:1px solid rgba(255,255,255,.1);
  text-transform:uppercase;
  letter-spacing:.1em;
  font-size:11px;
}
#agd-home-grid{
  display:grid;
  grid-template-columns:repeat(auto-fit,minmax(260px,1fr));
  gap:16px;
}
.agd-card{
  background:#141311;
  border:1px solid rgba(255,255,255,.08);
  overflow:hidden;
}
.agd-card .ac-img{
  aspect-ratio:4/3;
  overflow:hidden;
  position:relative;
  background:#1d1b18;
}
.agd-card .ac-img img{
  width:100%;
  height:100%;
  object-fit:cover;
  display:block;
}
.agd-card .score-b{
  position:absolute;
  top:12px;
  left:12px;
  width:32px;
  height:32px;
  border-radius:50%;
  background:rgba(8,8,8,.88);
  display:flex;
  align-items:center;
  justify-content:center;
  font-size:10px;
  font-weight:800;
  color:#f2e8da;
}
.agd-card .ft-tag{
  position:absolute;
  top:12px;
  right:12px;
  display:flex;
  align-items:center;
  gap:3px;
  padding:2px 7px;
  border-radius:999px;
  font-size:8px;
  font-weight:700;
  letter-spacing:.04em;
  backdrop-filter:blur(8px);
}
.agd-card .ft-tag.free{background:rgba(67,122,34,.85);color:#fff}
.agd-card .ft-tag.premium{background:rgba(218,113,1,.9);color:#fff}
.agd-card .em-hook{
  position:absolute;
  bottom:0;
  left:0;
  right:0;
  padding:12px 14px;
  background:linear-gradient(to top,rgba(0,0,0,.92),rgba(0,0,0,.08));
  display:flex;
  flex-direction:column;
  gap:4px;
}
.agd-card .em-label{
  font-size:10px;
  font-weight:700;
  text-transform:uppercase;
  letter-spacing:.12em;
}
.agd-card .em-quote{
  font-size:12px;
  color:rgba(255,255,255,.88);
  font-style:italic;
  line-height:1.45;
  display:-webkit-box;
  -webkit-line-clamp:2;
  -webkit-box-orient:vertical;
  overflow:hidden;
}
.agd-card .ac-body{
  padding:16px;
  display:flex;
  flex-direction:column;
  gap:12px;
}
.agd-card .ac-name{
  font-family:DM Serif Display,Georgia,serif;
  font-size:28px;
  color:#efe5d8;
  line-height:1;
}
.agd-card .ac-work{
  font-size:12px;
  color:#a99d8d;
  font-style:italic;
}
.agd-card .ac-loc{
  font-size:11px;
  color:#a99d8d;
  text-transform:uppercase;
  letter-spacing:.08em;
}
.agd-card .ac-bio{
  font-size:13px;
  color:#c8beb2;
  line-height:1.55;
}
.agd-card .ac-actions{
  display:flex;
  gap:10px;
  flex-wrap:wrap;
  margin-top:2px;
}
.agd-btn,
.agd-source{
  display:inline-flex;
  align-items:center;
  justify-content:center;
  min-height:38px;
  padding:0 13px;
  text-decoration:none;
  text-transform:uppercase;
  letter-spacing:.1em;
  font-size:11px;
}
.agd-btn{
  background:#d6ad47;
  color:#111;
  border:1px solid #d6ad47;
}
.agd-source{
  color:#efe5d8;
  border:1px solid rgba(255,255,255,.1);
}
.agd-empty{
  padding:24px;
  border:1px solid rgba(255,255,255,.08);
  background:#141311;
  color:#c8beb2;
}
</style>
""".strip()

script = r"""
<script id="agd-home-feed-script">
(function () {
  const THEME_EMOTIONS = {
    Portrait: { emotion: "Intimacy & Identity", hook: "Every face tells a story only the brave choose to see.", color: "#c4894a" },
    Landscape: { emotion: "Wonder & Solitude", hook: "Some places exist only when an artist shows you where to look.", color: "#4a8fc4" },
    Abstract: { emotion: "Transcendence", hook: "What cannot be said is what the canvas speaks.", color: "#9b4ac4" },
    Street: { emotion: "Raw Energy", hook: "The city is always speaking. These artists translate.", color: "#c44a4a" },
    "Still Life": { emotion: "Quiet Presence", hook: "Everything ordinary becomes extraordinary when you truly look.", color: "#4ac47a" },
    Photography: { emotion: "Frozen Moment", hook: "A single frame can hold a lifetime.", color: "#c4c44a" },
    "Mixed Media": { emotion: "Boundless Form", hook: "Some truths need more than one language to be told.", color: "#4ac4c4" },
    Sculpture: { emotion: "Physical Presence", hook: "Space is not empty. It waits for the sculptor's hand.", color: "#a44ac4" },
    Contemporary: { emotion: "Now & Next", hook: "The present becomes visible when an artist gives it form.", color: "#4f98a3" }
  };

  function esc(v){
    return String(v == null ? "" : v)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;")
      .replace(/'/g, "&#39;");
  }

  function num(v){
    const n = Number(v);
    return Number.isFinite(n) ? n : 0;
  }

  function asArtists(payload){
    if (Array.isArray(payload)) return payload;
    if (payload && Array.isArray(payload.artists)) return payload.artists;
    if (payload && Array.isArray(payload.data)) return payload.data;
    if (payload && Array.isArray(payload.results)) return payload.results;
    if (payload && Array.isArray(payload.items)) return payload.items;
    return [];
  }

  function validHttp(v){
    return typeof v === "string" && /^https?:\/\//i.test(v) && !/example\.com/i.test(v);
  }

  function normalizeArtist(a, i){
    a = a || {};
    const links = a.links || {};
    const theme = a.theme || a.primaryTheme || a.category || "Portrait";
    const hasImg = validHttp(a.imageurl || a.image || a.img || a.photo);
    const image = a.imageurl || a.image || a.img || a.photo || "";
    const score = num(a.score || a.artversescore || a.rankscore || 75);
    return {
      id: a.id || ("feed-" + (i + 1)),
      name: a.name || a.artist || "Unknown Artist",
      workTitle: a.workTitle || a.worktitle || a.title || "Untitled",
      theme: theme,
      location: a.location || a.region || "",
      bio: a.bio || a.shortbio || a.description || "",
      score: score,
      source: a.source || a.feedName || a.feed || "Live Feed",
      feedType: (a.feedType || a.tier || "free").toLowerCase(),
      imageurl: hasImg ? image : "",
      links: links,
      worksourceurl: a.worksourceurl || a.sourceurl || a.url || "",
      portfoliourl: a.portfoliourl || links.portfolio || "",
      instagramurl: a.instagramurl || links.instagram || ""
    };
  }

  function emotionFor(theme){
    return THEME_EMOTIONS[theme] || {
      emotion: "Emotional Connection",
      hook: "Art speaks where words fail.",
      color: "#888888"
    };
  }

  function bestLink(a, kind){
    const slug = encodeURIComponent(a.name || "artist");
    if (kind === "follow") return "/feeds?view=artists&artist=" + slug;
    return a.portfoliourl || a.worksourceurl || "/feeds?view=artists&artist=" + slug;
  }
    }
    return "/feeds?view=artists";
  }

  async function logInterest(a, href, page){
    try{
      await fetch("/api/express-interest", {
        method: "POST",
        headers: {"Content-Type":"application/json"},
        body: JSON.stringify({
          artist: a.name || "",
          theme: a.theme || "",
          source: a.source || "",
          location: a.location || "",
          worktitle: a.workTitle || "",
          contact: href || "",
          page: page || "home"
        })
      });
    }catch(e){}
  }

  function exactTextNode(selector, text){
    const target = String(text || "").trim().toUpperCase();
    const nodes = document.querySelectorAll(selector);
    for (const el of nodes) {
      const t = (el.textContent || "").replace(/\s+/g, " ").trim().toUpperCase();
      if (t === target) return el;
    }
    return null;
  }

  function installHomeNav(){
    let nav = document.querySelector(".agd-home-nav");
    if (nav) nav.remove();

    nav = document.createElement("nav");
    nav.className = "agd-home-nav";
    nav.innerHTML =
      '<a href="/" class="active">DISCOVER</a>' +
      '<a href="/feeds?view=artists">ALL ARTISTS</a>' +
      '<a href="/feeds?view=feeds">FEEDS</a>';
    document.body.appendChild(nav);

    document.querySelectorAll("header a, header button, nav a, nav button").forEach(function(el){
      if (nav.contains(el)) return;
      const t = (el.textContent || "").replace(/\s+/g, " ").trim().toUpperCase();
      if (["DISCOVER","ALL ARTISTS","FEEDS","METRICS","CURATORS"].includes(t)) {
        el.classList.add("agd-hide");
      }
    });
  }

  function removeOldInjectedPanels(){
    ["avx-home-feed","av7-home-feed","avf-home-feed-strip","agd-home-strip"].forEach(function(id){
      const el = document.getElementById(id);
      if (el) el.remove();
    });
  }

  function titleNode(){
    const heads = document.querySelectorAll("h1, h2, h3");
    for (const h of heads) {
      const t = (h.textContent || "").replace(/\s+/g, " ").trim().toUpperCase();
      if (t === "FEATURED ARTIST") return h;
    }
    return null;
  }

  function latestWorkValueNode(){
    const nodes = document.querySelectorAll("p, div, span, em, i");
    for (const el of nodes) {
      const t = (el.textContent || "").replace(/\s+/g, " ").trim().toUpperCase();
      if (t === "LATEST WORK" && el.nextElementSibling) return el.nextElementSibling;
    }
    return null;
  }

  function statementNode(){
    const nodes = document.querySelectorAll("p, div, span, em, i, blockquote");
    for (const el of nodes) {
      const t = (el.textContent || "").trim();
      if (/artist statement/i.test(t) || /loading/i.test(t)) return el;
    }
    return null;
  }

  function heroRoot(){
    const enter = exactTextNode("button, a", "ENTER THEIR WORLD");
    return enter ? (enter.closest("section, article, div") || document.body) : document.body;
  }

  function installHeroMeta(artist){
    const root = heroRoot();
    const old = root.querySelector(".agd-hero-meta");
    if (old) old.remove();
    const em = emotionFor(artist.theme);
    const wrap = document.createElement("div");
    wrap.className = "agd-hero-meta";
    wrap.innerHTML =
      '<span class="agd-pill emotion">' + esc(em.emotion) + '</span>' +
      '<span class="agd-pill">' + esc(artist.theme) + '</span>' +
      (artist.location ? '<span class="agd-pill">' + esc(artist.location) + '</span>' : '') +
      '<span class="agd-pill">AV Score ' + esc(artist.score) + '</span>' +
      '<span class="agd-pill">' + esc(artist.source) + '</span>';
    root.appendChild(wrap);
  }

  function wireAction(el, href, artist, pageName){
    if (!el) return;
    const go = async function(ev){
      if (ev) ev.preventDefault();
      await logInterest(artist, href, pageName);
      if (href.startsWith("/")) window.location.href = href;
      else window.open(href, "_blank", "noopener");
      return false;
    };
    if (el.tagName === "A") {
      el.href = href;
      if (!href.startsWith("/")) {
        el.target = "_blank";
        el.rel = "noopener";
      }
    } else {
      el.type = "button";
    }
    el.onclick = go;
  }


  function deadHookForArtist(a){
    const theme = (a.theme || "Art").toLowerCase();
    const work = a.workTitle || "this work";
    const bio = a.bio || "";
    if (theme.includes("portrait")) {
      return (`A human signal comes through in ${work} — memory, identity, and presence all pushing at the same edge. ${bio}`).trim();
    }
    if (theme.includes("landscape")) {
      return (`In ${work}, the road opens outward — place becomes feeling, and feeling becomes motion. ${bio}`).trim();
    }
    if (theme.includes("abstract")) {
      return (`In ${work}, the form slips loose and the feeling gets louder — less explanation, more surrender. ${bio}`).trim();
    }
    return (`In ${work}, the image carries its own weather — part invitation, part transmission. ${bio}`).trim();
  }

  function heroImageUrl(artist){
    if (validHttp(artist.imageurl)) return artist.imageurl;
    return "https://picsum.photos/seed/" + encodeURIComponent((artist.name || "artist").toLowerCase()) + "/1200/900";
  }

  function applyHeroArtist(artist){
    const em = emotionFor(artist.theme);
    const root = heroRoot();

    root.querySelectorAll(".agd-stage-card-wrap").forEach(function(el){ el.remove(); });

    const title = titleNode();
    if (title) title.textContent = "On Stage Tonight";

    const work = latestWorkValueNode();
    if (work) work.textContent = artist.workTitle || "Featured Work";

    const statement = statementNode();
    if (statement) statement.textContent = deadHookForArtist(artist);

    const oldMeta = root.querySelector(".agd-hero-meta");
    if (oldMeta) oldMeta.remove();

    const oldButtons = [];
    const enter = exactTextNode("button, a", "ENTER THEIR WORLD");
    const follow = exactTextNode("button, a", "FOLLOW THIS ARTIST");
    if (enter) oldButtons.push(enter);
    if (follow) oldButtons.push(follow);
    oldButtons.forEach(function(el){
      const wrap = el.closest("div");
      if (wrap && !wrap.querySelector(".agd-stage-card-wrap")) wrap.style.display = "none";
      else el.style.display = "none";
    });

    const seed = encodeURIComponent((artist.name || "artist").toLowerCase());
    const img = artist.imageurl && artist.imageurl.trim()
      ? artist.imageurl
      : ("https://picsum.photos/seed/" + seed + "/1200/900");

    const stage = document.createElement("section");
    stage.className = "agd-stage-card-wrap";
    stage.innerHTML =
      '<article class="agd-stage-card">' +
        '<div class="agd-stage-media">' +
          '<img src="' + esc(img) + '" alt="' + esc(artist.name || "Emerging artist") + '" onerror="this.onerror=null;this.src=\'https://picsum.photos/seed/' + seed + '-fb/1200/900\';">' +
          '<div class="agd-stage-overlay"></div>' +
          '<div class="agd-stage-top">' +
            '<div class="agd-stage-tags">' +
              '<span class="agd-chip">' + esc(artist.theme || "Emerging") + '</span>' +
              '<span class="agd-chip">' + esc((artist.location || "Unknown").split(",")[0]) + '</span>' +
              '<span class="agd-chip emotion">' + esc(em.emotion) + '</span>' +
            '</div>' +
            '<div class="agd-stage-live">artist right now</div>' +
          '</div>' +
        '</div>' +
        '<div class="agd-stage-body">' +
          '<div class="agd-stage-head">' +
            '<div class="agd-stage-loc">' + esc(artist.location || "") + '</div>' +
            '<div class="agd-stage-score">AV ' + esc(artist.score || 0) + '</div>' +
          '</div>' +
          '<div class="agd-stage-name">' + esc(artist.name || "Unknown Artist") + '</div>' +
          '<div class="agd-stage-work">' + esc(artist.workTitle || "Untitled") + '</div>' +
          '<div class="agd-stage-quote">"' + esc(deadHookForArtist(artist)) + '"</div>' +
          '<div class="agd-stage-divider"></div>' +
          '<div class="agd-stage-stats">' +
            '<span>' + esc(String((artist.score || 75) * 3 + 66)) + ' followers</span>' +
            '<span>•</span>' +
            '<span>' + esc(String(Math.max(12, Math.round((artist.score || 75) / 3)))) + ' gallery watches</span>' +
          '</div>' +
          '<div class="agd-stage-actions">' +
            '<a class="agd-stage-btn primary" href="' + esc(bestLink(artist, "enter")) + '">ENTER WORLD</a>' +
            '<a class="agd-stage-btn secondary" href="' + esc(bestLink(artist, "follow")) + '">FOLLOW THE ARTIST</a>' +
          '</div>' +
          '<div class="agd-stage-note">No prices shown here — that comes later.</div>' +
        '</div>' +
      '</article>';

    root.appendChild(stage);

    stage.querySelectorAll("a.agd-stage-btn").forEach(function(aEl){
      const txt = (aEl.textContent || "").toUpperCase();
      const kind = txt.includes("FOLLOW") ? "follow" : "enter";
      const href = bestLink(artist, kind);
      if (!href.startsWith("/")) {
        aEl.target = "_blank";
        aEl.rel = "noopener";
      }
      aEl.addEventListener("click", async function(ev){
        ev.preventDefault();
        await logInterest(artist, href, kind === "follow" ? "stage-follow" : "stage-enter");
        if (href.startsWith("/")) window.location.href = href;
        else window.open(href, "_blank", "noopener");
      });
    });
  }

  function ensureStrip(){
    let sec = document.getElementById("agd-home-strip");
    if (!sec) {
      sec = document.createElement("section");
      sec.id = "agd-home-strip";
      sec.innerHTML =
        '<div class="agd-head">' +
          '<div>' +
            '<p class="agd-kicker">Emotional connection</p>' +
            '<h2 class="agd-title">More Emerging Artists From Feeds</h2>' +
            '<p class="agd-sub">Every artist below is pulled from the same feed layer as the stage feature and carries the same emotional-connection treatment.</p>' +
          '</div>' +
          '<a class="agd-link" href="/feeds?view=artists">All Artists</a>' +
        '</div>' +
        '<div id="agd-home-grid"></div>';
      (document.querySelector("main") || document.body).appendChild(sec);
    }
    return document.getElementById("agd-home-grid");
  }

  function cardHtml(a, i){
    const em = emotionFor(a.theme);
    const img = validHttp(a.imageurl)
      ? a.imageurl
      : "https://picsum.photos/seed/" + encodeURIComponent((a.name || "artist").toLowerCase()) + "/900/700";
    const tier = a.feedType === "premium" ? "premium" : "free";
    const payload = encodeURIComponent(JSON.stringify(a));
    return '' +
      '<article class="agd-card">' +
        '<div class="ac-img">' +
          '<img src="' + esc(img) + '" alt="' + esc(a.name) + '" loading="lazy" onerror="this.onerror=null;this.src=\'https://picsum.photos/seed/fallback-feed-' + i + '/900/700\';">' +
          '<div class="score-b">' + esc(a.score) + '</div>' +
          '<div class="ft-tag ' + tier + '">' + (tier === "premium" ? "PREMIUM" : "FREE") + '</div>' +
          '<div class="em-hook" style="border-top:2px solid ' + esc(em.color) + '40;">' +
            '<span class="em-label" style="color:' + esc(em.color) + ';">' + esc(em.emotion) + '</span>' +
            '<span class="em-quote">' + esc(em.hook) + '</span>' +
          '</div>' +
        '</div>' +
        '<div class="ac-body">' +
          '<div>' +
            '<div class="ac-name">' + esc(a.name) + '</div>' +
            '<div class="ac-work">' + esc(a.workTitle) + '</div>' +
          '</div>' +
          '<div class="ac-loc">' + esc(a.theme + (a.location ? " • " + a.location : "")) + '</div>' +
          '<div class="ac-bio">' + esc(a.bio || "") + '</div>' +
          '<div class="ac-actions">' +
            '<button class="agd-btn" onclick="window.agdOpenFeedArtist(\'' + payload + '\', \'enter\')">Enter Their World</button>' +
            '<a class="agd-source" href="' + esc(bestLink(a, "follow")) + '" target="' + (bestLink(a, "follow").startsWith("/") ? "_self" : "_blank") + '" rel="noopener" onclick="return window.agdOpenFeedArtist(\'' + payload + '\', \'follow\', true)">Follow the Artist</a>' +
          '</div>' +
        '</div>' +
      '</article>';
  }

  window.agdOpenFeedArtist = async function(payload, kind, fromAnchor){
    const a = JSON.parse(decodeURIComponent(payload));
    const href = bestLink(a, kind === "follow" ? "follow" : "enter");
    await logInterest(a, href, kind === "follow" ? "home-grid-follow" : "home-grid-enter");
    if (href.startsWith("/")) {
      window.location.href = href;
      return false;
    }
    if (!fromAnchor) window.open(href, "_blank", "noopener");
    return false;
  };

  function renderStrip(artists){
    const grid = ensureStrip();
    const items = artists.slice(1, 7);
    if (!items.length) {
      grid.className = "agd-empty";
      grid.textContent = "No feed artists are available yet.";
      return;
    }
    grid.className = "";
    grid.id = "agd-home-grid";
    grid.innerHTML = items.map(cardHtml).join("");
  }

  function hasRealStageArt(a){
    const img = a.imageurl || a.image_url || "";
    return typeof img === "string"
      && /^https?:\/\//i.test(img)
      && !/example\.com/i.test(img)
      && !/picsum\.photos/i.test(img);
  }

  function hasStageFields(a){
    return a && a.name && a.workTitle && hasRealStageArt(a);
  }

  async function fetchStageArtist(){
    try{
      const r = await fetch("/api/artists", {cache: "no-store"});
      if (!r.ok) return null;
      const raw = await r.json();
      const list = asArtists(raw).map(normalizeArtist).filter(function(a){
        return a && a.name && a.workTitle && a.imageurl;
      });
      if (!list.length) return null;
      list.sort(function(a,b){ return num(b.score) - num(a.score); });
      return list[0];
    }catch(e){
      return null;
    }
  }
      }catch(e){}
    }
    return null;
  }

  async function fetchFeedArtists(){
    const urls = [
      "/api/feed-artists?limit=12",
      "/api/feed-artists",
      "/api/artists"
    ];
    for (const url of urls) {
      try{
        const r = await fetch(url, {cache: "no-store"});
        if (!r.ok) continue;
        const raw = await r.json();
        const list = asArtists(raw).map(normalizeArtist).filter(function(a){ return a && a.name; });
        if (list.length) {
          list.sort(function(a,b){ return num(b.score) - num(a.score); });
          return list;
        }
      }catch(e){}
    }
    return [];
  }

  async function run(){
    installHomeNav();
    removeOldInjectedPanels();
    const stageArtist = await fetchStageArtist();
    const artists = await fetchFeedArtists();
    if (stageArtist) {
      applyHeroArtist(stageArtist);
    } else {
      const t = titleNode(); if (t) t.textContent = "No Feed Artist Ready";
      const work = latestWorkValueNode(); if (work) work.textContent = "Add an emerging artist image";
      const statement = statementNode(); if (statement) statement.textContent = "No emerging artist in the current feed has enough stage-ready data yet.";
      const enter = exactTextNode("button, a", "ENTER THEIR WORLD");
      const follow = exactTextNode("button, a", "FOLLOW THIS ARTIST");
      wireAction(enter, "/feeds?view=artists", {name:"Feed Artists",theme:"",source:"ArtVerse"}, "home-empty-enter");
      wireAction(follow, "/feeds?view=artists", {name:"Feed Artists",theme:"",source:"ArtVerse"}, "home-empty-follow");
    }
    if (artists.length) renderStrip(artists);
  }

  let tries = 0;
  async function runWithRetry(){
    tries += 1;
    await run();
    const t = titleNode();
    const okay = t && (t.textContent || "").replace(/\s+/g, " ").trim().toUpperCase() !== "FEATURED ARTIST";
    if (!okay && tries < 8) setTimeout(runWithRetry, 900);
  }

  document.addEventListener("DOMContentLoaded", runWithRetry);
  window.addEventListener("load", runWithRetry);
  setTimeout(runWithRetry, 300);
})();
</script>
""".strip()

if "</head>" not in html:
    raise SystemExit("No </head> tag found")
if "</body>" not in html:
    raise SystemExit("No </body> tag found")

html = html.replace("</head>", style + "\n</head>", 1)
html = html.replace("</body>", script + "\n</body>", 1)

p.write_text(html, encoding="utf-8")
print(f"rebuilt {p}")
