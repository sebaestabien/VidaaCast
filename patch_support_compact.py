import re

p = "/mnt/user/appdata/vidaacast/core/dashboard.html"
h = open(p, encoding="utf-8").read()

# Supprimer l'ancien CSS .support
h = re.sub(r'\s*/\* Rétraction du bloc Soutenir Sidee.*?html\.remote-active \.support summary svg \{[^}]+\}', '', h, flags=re.DOTALL)

coffee_compact_css = r'''    /* Rétraction du bouton flottant Ko-fi (#kofi) en icône ronde en mode Télécommande */
    html.remote-active a.coffee#kofi {
      padding: 6px !important;
      width: 46px !important;
      height: 46px !important;
      min-width: 46px !important;
      border-radius: 50% !important;
      gap: 0 !important;
      justify-content: center !important;
      align-items: center !important;
      transition: all 0.25s ease !important;
    }
    html.remote-active a.coffee#kofi .coffee-copy {
      display: none !important;
    }
    html.remote-active a.coffee#kofi .coffee-mark {
      margin: 0 !important;
    }
  </style>'''

if "a.coffee#kofi" not in h:
    h = h.replace("  </style>", coffee_compact_css, 1)

open(p, "w", encoding="utf-8").write(h)
print("OK Bouton Soutenir Sidee (#kofi) rétracté en icône ronde en mode Télécommande !")
