import re

p = "/mnt/user/appdata/vidaacast/core/dashboard.html"
h = open(p, encoding="utf-8").read()

# 1. Masquer le bouton d'onglet séparé tabCustomBtn (tout en gardant l'élément dans le DOM pour compatibilité JS)
h = h.replace(
    '<button type="button" class="sidee-tab" id="tabCustomBtn" disabled>',
    '<button type="button" class="sidee-tab" id="tabCustomBtn" disabled hidden style="display:none !important;">'
)

# 2. Ajouter le script de fusion intelligente qui affiche #panelCustom juste sous #panelCatalog dès que #panelCatalog est ouvert
merge_js = r'''  <script>
    (function() {
      const APP_TAB_I18N = {
        fr: "📦 Applications",
        en: "📦 Apps",
        es: "📦 Aplicaciones",
        de: "📦 Apps",
        it: "📦 App"
      };

      function syncMergedAppsTab() {
        const bCat = document.getElementById("tabCatalogBtn");
        const pCat = document.getElementById("panelCatalog");
        const pCust = document.getElementById("panelCustom");
        if (!bCat || !pCat || !pCust) return;

        // Traduire le libellé de l onglet unifié "📦 Applications"
        const lang = window.currentLang || localStorage.getItem("sidee_lang") || "fr";
        const label = APP_TAB_I18N[lang] || APP_TAB_I18N.fr;
        const span = bCat.querySelector("span") || bCat;
        if (span.textContent.trim() !== label) {
          span.textContent = label;
        }

        // Synchroniser l affichage de #panelCustom avec #panelCatalog (si TV connectée)
        const isLinked = (typeof linked !== "undefined" && linked);
        if (isLinked && !pCat.hidden) {
          pCust.hidden = false;
          pCust.style.marginTop = "26px";
        } else {
          pCust.hidden = true;
        }
      }

      // Lorsque l utilisateur clique sur une pastille du catalogue Docker, scroller vers le formulaire dans le même onglet
      document.addEventListener("click", (e) => {
        const card = e.target.closest(".preset-card");
        if (card && !e.target.closest("a")) {
          setTimeout(() => {
            document.getElementById("panelCustom")?.scrollIntoView({ behavior: "smooth", block: "start" });
          }, 50);
        }
      });

      setInterval(syncMergedAppsTab, 250);
      syncMergedAppsTab();
    })();
  </script>
</body>'''

if "APP_TAB_I18N" not in h:
    h = h.replace("</body>", merge_js, 1)

open(p, "w", encoding="utf-8").write(h)
print("OK Onglets Catalogue officiel et Application personnalisée fusionnés en 📦 Applications")
