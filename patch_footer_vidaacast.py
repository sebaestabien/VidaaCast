p = "/mnt/user/appdata/vidaacast/core/dashboard.html"
h = open(p, encoding="utf-8").read()

# 1. Mettre à jour le texte HTML par défaut du <footer>
h = h.replace(
    '<p class="footer-brand">Small tool. A lot of heart.</p><p>Made by Sidee, after months of trying and nearly giving up.</p>',
    '<p class="footer-brand">VidaaCast — Unraid Edition</p><p>Conçu par Sebee · Basé sur le projet open-source Sidee (Licence MIT).</p>'
)

# 2. Traduire automatiquement le pied de page dans les 5 langues (FR, EN, ES, DE, IT)
footer_i18n_js = r'''  <script>
    (function() {
      const FOOTER_I18N = {
        fr: {
          brand: "VidaaCast — Édition Unraid",
          sub: "Conçu par Sebee · Basé sur le cœur open-source Sidee (Licence MIT)."
        },
        en: {
          brand: "VidaaCast — Unraid Edition",
          sub: "Crafted by Sebee · Built on the open-source Sidee core (MIT License)."
        },
        es: {
          brand: "VidaaCast — Edición Unraid",
          sub: "Creado por Sebee · Basado en el núcleo open-source Sidee (Licencia MIT)."
        },
        de: {
          brand: "VidaaCast — Unraid-Edition",
          sub: "Entwickelt von Sebee · Basierend auf dem Open-Source-Kern Sidee (MIT-Lizenz)."
        },
        it: {
          brand: "VidaaCast — Edizione Unraid",
          sub: "Creato da Sebee · Basato sul cuore open-source Sidee (Licenza MIT)."
        }
      };

      function syncFooterVidaaCast() {
        const lang = window.currentLang || localStorage.getItem("sidee_lang") || "fr";
        const f = FOOTER_I18N[lang] || FOOTER_I18N.fr;
        const bEl = document.querySelector("footer .footer-brand");
        const sEl = document.querySelector("footer p:not(.footer-brand)");
        if (bEl && bEl.textContent !== f.brand) bEl.textContent = f.brand;
        if (sEl && sEl.textContent !== f.sub) sEl.textContent = f.sub;
      }

      syncFooterVidaaCast();
      const selF = document.getElementById("langSelect");
      if (selF) selF.addEventListener("change", () => setTimeout(syncFooterVidaaCast, 60));
    })();
  </script>
</body>'''

if "FOOTER_I18N" not in h:
    h = h.replace("</body>", footer_i18n_js, 1)

open(p, "w", encoding="utf-8").write(h)
print("OK Bandeau du bas (footer) mis à jour pour VidaaCast dans les 5 langues")

h = open(p, encoding="utf-8").read()

footer_css = r'''    /* Habillage dégradé dynamique & centré du pied de page (assorti au bandeau supérieur) */
    footer {
      margin-top: 28px !important;
      padding: 20px 24px !important;
      border-radius: 18px !important;
      background: linear-gradient(155deg, #12151c 0%, #191e2b 45%, color-mix(in srgb, var(--accent, #38bdf8) 28%, #151923) 82%, color-mix(in srgb, var(--accent, #38bdf8) 42%, #0f1115) 100%) !important;
      border: 1.5px solid color-mix(in srgb, var(--accent, #38bdf8) 55%, rgba(255,255,255,0.16)) !important;
      box-shadow: 0 14px 34px -8px color-mix(in srgb, var(--accent, #38bdf8) 26%, rgba(0,0,0,0.75)), inset 0 1px 0 rgba(255,255,255,0.12) !important;
      text-align: center !important;
      display: flex !important;
      flex-direction: column !important;
      align-items: center !important;
      justify-content: center !important;
      gap: 4px !important;
      transition: background 0.3s ease, border-color 0.3s ease, box-shadow 0.3s ease;
    }
    footer > div {
      display: flex !important;
      flex-direction: column !important;
      align-items: center !important;
      justify-content: center !important;
      text-align: center !important;
      width: 100% !important;
    }
    footer .footer-brand {
      font-size: 15px !important;
      font-weight: 700 !important;
      letter-spacing: -0.02em !important;
      color: var(--accent, #38bdf8) !important;
      margin: 0 0 4px 0 !important;
    }
    footer p:not(.footer-brand) {
      font-size: 13px !important;
      color: #d1d5db !important;
      margin: 0 !important;
    }
  </style>'''

if "Habillage dégradé dynamique & centré du pied de page" not in h:
    h = h.replace("  </style>", footer_css, 1)
    open(p, "w", encoding="utf-8").write(h)
print("OK Style dégradé et centrage assortis au bandeau supérieur appliqués au footer !")
