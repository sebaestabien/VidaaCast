import re

p = "/mnt/user/appdata/vidaacast/core/dashboard.html"
h = open(p, encoding="utf-8").read()

# 1. Supprimer le bouton bascule Lune/Soleil (#themeToggleBtn)
h = re.sub(r'\s*<button type="button" id="themeToggleBtn"[^>]*>.*?</button>', '', h, flags=re.DOTALL)

# 2. Forcer le mode sombre permanent + colorer le bandeau du haut selon la pastille choisie
dark_header_css = '''    html { --bg: #0f1115; --surface: #181b22; --ink: #f3f4f6; --muted: #9ca3af; --line: rgba(255,255,255,0.12); --positive: #34d399; --danger: #f87171; --accent: #38bdf8; --accent-fg: #0f172a; }
    header, .topbar {
      background: linear-gradient(125deg, #0b0d11 0%, #151923 38%, color-mix(in srgb, var(--accent) 32%, #141822) 72%, color-mix(in srgb, var(--accent) 48%, #0f1115) 100%) !important;
      border-bottom: 1.5px solid color-mix(in srgb, var(--accent) 65%, rgba(255,255,255,0.15)) !important;
      box-shadow: 0 6px 24px -6px color-mix(in srgb, var(--accent) 30%, rgba(0,0,0,0.75)) !important;
      transition: background 0.3s ease, border-color 0.3s ease, box-shadow 0.3s ease;
    }
    .brand-mark, .brand-badge {
      background: var(--accent) !important;
      color: var(--accent-fg) !important;
    }
    .brand-copy strong, header h1, header strong { color: #f3f4f6 !important; }
    header .status {
      background: rgba(15, 17, 21, 0.75) !important;
      border-color: color-mix(in srgb, var(--accent) 45%, rgba(255,255,255,0.15)) !important;
    }
    html[data-theme="dark"] #activity,
    html[data-theme="dark"] #activity summary {
      background: #181b22 !important;
      color: #f3f4f6 !important;
    }
    html[data-theme="dark"] #log {
      background: #0f1115 !important;
      border-top: 1px solid rgba(255,255,255,0.12) !important;
      color: #d1d5db !important;
    }
    html[data-theme="dark"] .log-line.ok { color: #34d399 !important; }
    html[data-theme="dark"] .log-line.err { color: #f87171 !important; }
    html[data-theme="dark"] #notice {
      background: #141820 !important;
      border: 1px solid rgba(255,255,255,0.14) !important;
      color: #e5e7eb !important;
    }
    html[data-theme="dark"] #notice.ok {
      background: rgba(16, 185, 129, 0.14) !important;
      border-color: rgba(52, 211, 153, 0.35) !important;
      color: #a7f3d0 !important;
    }
    html[data-theme="dark"] #notice.err {
      background: rgba(239, 68, 68, 0.14) !important;
      border-color: rgba(248, 113, 113, 0.35) !important;
      color: #fecaca !important;
    }
  </style>'''

if "color-mix(in srgb, var(--accent)" not in h:
    h = h.replace("  </style>", dark_header_css, 1)

# 3. Forcer data-theme="dark" en permanence au chargement (plus de mode jour)
h = h.replace(
    'const savedTheme = localStorage.getItem("sidee_theme") || (window.matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light");',
    'const savedTheme = "dark";'
)
h = h.replace('document.documentElement.setAttribute("data-theme", t);', 'document.documentElement.setAttribute("data-theme", "dark");')

open(p, "w", encoding="utf-8").write(h)
print("OK Mode sombre permanent + Bandeau haut adapté aux 4 couleurs")
