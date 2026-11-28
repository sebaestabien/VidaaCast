import re

p = "/mnt/user/appdata/vidaacast/core/dashboard.html"
h = open(p, encoding="utf-8").read()

# Remplacer le style des textes du footer pour appliquer le dégradé sur le texte lui-même
new_footer_text_css = r'''    footer .footer-brand {
      font-size: 16px !important;
      font-weight: 800 !important;
      letter-spacing: -0.025em !important;
      background: linear-gradient(135deg, #ffffff 15%, var(--accent, #38bdf8) 65%, color-mix(in srgb, var(--accent, #38bdf8) 70%, #ffffff) 100%) !important;
      -webkit-background-clip: text !important;
      background-clip: text !important;
      -webkit-text-fill-color: transparent !important;
      color: transparent !important;
      margin: 0 0 6px 0 !important;
    }
    footer p:not(.footer-brand) {
      font-size: 13.5px !important;
      font-weight: 500 !important;
      background: linear-gradient(90deg, #cbd5e1 0%, color-mix(in srgb, var(--accent, #38bdf8) 45%, #f8fafc) 50%, #cbd5e1 100%) !important;
      -webkit-background-clip: text !important;
      background-clip: text !important;
      -webkit-text-fill-color: transparent !important;
      color: transparent !important;
      margin: 0 !important;
    }'''

h = re.sub(
    r'    footer \.footer-brand \{.*?    footer p:not\(\.footer-brand\) \{[^}]+\}',
    new_footer_text_css,
    h,
    count=1,
    flags=re.DOTALL
)

open(p, "w", encoding="utf-8").write(h)
print("OK Effet de texte dégradé appliqué au pied de page !")
