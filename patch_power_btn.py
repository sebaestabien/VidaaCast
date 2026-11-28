import re

p = "/mnt/user/appdata/vidaacast/core/dashboard.html"
h = open(p, encoding="utf-8").read()

# 1. Passer .r-btn.power de rond (50%) à carré arrondi (14px)
h = h.replace(
    ".r-btn.power { color: #f87171; border-color: rgba(248,113,113,0.35); flex: 0 0 54px; height: 46px; border-radius: 50%; }",
    ".r-btn.power { color: #f87171; border-color: rgba(248,113,113,0.45); flex: 0 0 54px; width: 54px; height: 46px; border-radius: 14px; }"
)

# 2. Remplacer ⏻ par une icône SVG Power nette et légèrement agrandie (22x22)
svg_power = '<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" style="display:block;margin:auto;"><path d="M18.36 6.64a9 9 0 1 1-12.73 0"/><line x1="12" y1="2" x2="12" y2="12"/></svg>'

h = re.sub(
    r'(<button[^>]*data-rkey="KEY_POWER"[^>]*>).*?(</button>)',
    r'\1' + svg_power + r'\2',
    h,
    count=1,
    flags=re.DOTALL
)

open(p, "w", encoding="utf-8").write(h)
print("OK Bouton Extinction passé en forme carrée arrondie avec icône SVG agrandie")
