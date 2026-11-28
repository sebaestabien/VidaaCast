p = "/mnt/user/appdata/vidaacast/core/dashboard.html"
h = open(p, encoding="utf-8").read()

# Ajouter un ID au titre "⭐ Mes Favoris enregistrés"
h = h.replace(
    '<h2>⭐ Mes Favoris enregistrés</h2>',
    '<h2 id="favMainTitle">⭐ Mes Favoris enregistrés</h2>'
)

fav_i18n_js = r'''  <script>
    (function() {
      const FAV_I18N = {
        fr: {
          saveBtn: "⭐ Sauvegarder en favori",
          heading: "⭐ Mes Favoris enregistrés",
          empty: "Aucun favori enregistré pour le moment.",
          loadBtn: "Charger",
          delBtn: "Supprimer"
        },
        en: {
          saveBtn: "⭐ Save to favorites",
          heading: "⭐ My Saved Favorites",
          empty: "No favorites saved yet.",
          loadBtn: "Load",
          delBtn: "Delete"
        },
        es: {
          saveBtn: "⭐ Guardar en favoritos",
          heading: "⭐ Mis Favoritos guardados",
          empty: "No hay favoritos guardados por el momento.",
          loadBtn: "Cargar",
          delBtn: "Eliminar"
        },
        de: {
          saveBtn: "⭐ Als Favorit speichern",
          heading: "⭐ Meine gespeicherten Favoriten",
          empty: "Noch keine Favoriten gespeichert.",
          loadBtn: "Laden",
          delBtn: "Löschen"
        },
        it: {
          saveBtn: "⭐ Salva nei preferiti",
          heading: "⭐ I miei Preferiti salvati",
          empty: "Nessun preferito salvato al momento.",
          loadBtn: "Carica",
          delBtn: "Elimina"
        }
      };

      function translateFavoritesUI() {
        const lang = window.currentLang || localStorage.getItem("sidee_lang") || "fr";
        const t = FAV_I18N[lang] || FAV_I18N.fr;
        const btnSave = document.getElementById("btnSaveFav");
        if (btnSave) btnSave.textContent = t.saveBtn;
        const h2 = document.getElementById("favMainTitle");
        if (h2) h2.textContent = t.heading;

        const box = document.getElementById("favListContainer");
        if (!box) return;
        const emptySpan = box.querySelector(".help-text");
        if (emptySpan) emptySpan.textContent = t.empty;
        box.querySelectorAll("[data-fav-fill]").forEach(b => b.textContent = t.loadBtn);
        box.querySelectorAll("[data-fav-del]").forEach(b => b.textContent = t.delBtn);
      }

      setInterval(translateFavoritesUI, 400);
      translateFavoritesUI();
    })();
  </script>
</body>'''

if "FAV_I18N" not in h:
    h = h.replace("</body>", fav_i18n_js, 1)

open(p, "w", encoding="utf-8").write(h)
print("OK Traduction des favoris ajoutée (FR, EN, ES, DE, IT)")
