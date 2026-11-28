p = "/mnt/user/appdata/vidaacast/core/dashboard.html"
h = open(p, encoding="utf-8").read()

svg_back = '<svg viewBox="0 0 24 24" width="18" height="18" fill="currentColor" style="display:block;margin:auto;"><path d="M11 18V6l-8.5 6 8.5 6zm.5-6l8.5 6V6l-8.5 6z"/></svg>'
svg_play = '<svg viewBox="0 0 24 24" width="18" height="18" fill="currentColor" style="display:block;margin:auto;"><path d="M8 5v14l11-7z"/></svg>'
svg_pause = '<svg viewBox="0 0 24 24" width="18" height="18" fill="currentColor" style="display:block;margin:auto;"><path d="M6 19h4V5H6v14zm8-14v14h4V5h-4z"/></svg>'
svg_stop = '<svg viewBox="0 0 24 24" width="18" height="18" fill="currentColor" style="display:block;margin:auto;"><path d="M6 6h12v12H6z"/></svg>'
svg_fwd = '<svg viewBox="0 0 24 24" width="18" height="18" fill="currentColor" style="display:block;margin:auto;"><path d="M4 18l8.5-6L4 6v12zm9-12v12l8.5-6L13 6z"/></svg>'

h = h.replace('>⏪</button>', '>' + svg_back + '</button>')
h = h.replace('>▶️</button>', '>' + svg_play + '</button>')
h = h.replace('>⏸️</button>', '>' + svg_pause + '</button>')
h = h.replace('>⏹️</button>', '>' + svg_stop + '</button>')
h = h.replace('>⏩</button>', '>' + svg_fwd + '</button>')

open(p, "w", encoding="utf-8").write(h)
print("OK Icônes SVG vectorielles appliquées aux 5 touches multimédias")
