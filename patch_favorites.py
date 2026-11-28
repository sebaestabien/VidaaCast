p = "/mnt/user/appdata/vidaacast/core/dashboard.html"
h = open(p, encoding="utf-8").read()

# 1. CSS des pastilles de modèles et des cartes favoris
fav_css = '''    .preset-chips { display: flex; flex-wrap: wrap; gap: 8px; margin-bottom: 6px; }
    .preset-chip { padding: 6px 12px; border-radius: 999px; border: 1px solid var(--line); background: rgba(255,255,255,.65); font-size: 12px; font-weight: 600; color: var(--ink); cursor: pointer; display: inline-flex; align-items: center; gap: 6px; }
    .preset-chip:hover { border-color: var(--accent, #38bdf8); }
    html[data-theme="dark"] .preset-chip { background: #222631 !important; color: #f3f4f6 !important; border-color: rgba(255,255,255,0.18) !important; }
    html[data-theme="dark"] .preset-chip:hover { border-color: var(--accent) !important; color: var(--accent) !important; }
    .fav-icon { width: 32px; height: 32px; border-radius: 8px; object-fit: cover; background: #222631; }
  </style>'''
if ".preset-chips" not in h:
    h = h.replace("  </style>", fav_css, 1)

# 2. Ajout des modèles 1-clic, du bouton Sauvegarder et de la liste des Favoris dans #panelCustom
old_custom_btn = '<div><button class="button primary" id="btnInstallCustom" disabled><span>Installer l\'application</span></button></div>'
new_custom_ui = '''<div style="display:flex;flex-wrap:wrap;gap:10px;align-items:center;">
          <button class="button primary" id="btnInstallCustom" disabled><span>Installer l'application</span></button>
          <button type="button" class="button secondary" id="btnSaveFav"><span>⭐ Sauvegarder en favori</span></button>
        </div>
        <div style="border-top:1px solid var(--line);padding-top:14px;margin-top:4px;">
          <small class="help-text" style="display:block;margin-bottom:8px;font-weight:600;">Modèles rapides (pré-remplissage en 1 clic) :</small>
          <div class="preset-chips" id="presetChips"></div>
        </div>
      </article>
      <div class="section-head" style="margin-top:22px;"><h2>⭐ Mes Favoris enregistrés</h2></div>
      <article class="panel" style="padding:20px;display:grid;gap:10px;">
        <div id="favListContainer" style="display:grid;gap:10px;"><span class="help-text">Chargement des favoris…</span></div>'''

if 'id="btnSaveFav"' not in h:
    h = h.replace(old_custom_btn, new_custom_ui, 1)

open(p, "w", encoding="utf-8").write(h)
print("OK HTML Favoris ajouté")

# 3. Ajout du JS des modèles et favoris
h = open(p, encoding="utf-8").read()

fav_js = '''  <script>
    (function() {
      const PRESET_APPS = [
        { name: "Plex", url: "http://192.168.1", image: "https://githubusercontent.com" },
        { name: "Home Assistant", url: "http://192.168.1.19:8123", image: "https://githubusercontent.com" },
        { name: "Emby", url: "http://192.168.1.19:8096", image: "https://githubusercontent.com" },
        { name: "Audiobookshelf", url: "http://192.168.1.19:13378", image: "https://githubusercontent.com" },
        { name: "Immich", url: "http://192.168.1.19:2283", image: "https://githubusercontent.com" }
      ];
      const chipsBox = document.getElementById("presetChips");
      if (chipsBox) {
        PRESET_APPS.forEach(p => {
          const b = document.createElement("button");
          b.type = "button"; b.className = "preset-chip";
          b.textContent = "+ " + p.name;
          b.onclick = () => {
            document.getElementById("custName").value = p.name;
            document.getElementById("custUrl").value = p.url;
            document.getElementById("custIcon").value = p.image;
          };
          chipsBox.appendChild(b);
        });
      }
      async function loadFavorites() {
        const box = document.getElementById("favListContainer");
        if (!box) return;
        try {
          const res = await request("/api/favorites/list", {});
          const favs = res.favorites || [];
          if (!favs.length) {
            box.innerHTML = '<span class="help-text">Aucun favori enregistré. Remplissez le formulaire ci-dessus puis cliquez sur « Sauvegarder en favori ».</span>';
            return;
          }
          box.innerHTML = "";
          favs.forEach(f => {
            const row = document.createElement("div"); row.className = "tile-row";
            const img = document.createElement("img"); img.className = "fav-icon";
            img.src = f.image || "https://githubusercontent.com";
            const info = document.createElement("div"); info.className = "tile-info";
            info.innerHTML = "<strong>" + f.name + "</strong><span>" + f.url + "</span>";
            const act = document.createElement("div"); act.style.cssText = "display:flex;gap:8px;";
            const bInst = document.createElement("button"); bInst.className = "button primary"; bInst.textContent = "Installer";
            bInst.onclick = () => installApp("custom", { name: f.name, url: f.url, image: f.image });
            const bDel = document.createElement("button"); bDel.className = "button btn-danger"; bDel.textContent = "Supprimer";
            bDel.onclick = async () => { await request("/api/favorites/delete", { name: f.name }); loadFavorites(); };
            act.appendChild(bInst); act.appendChild(bDel);
            row.appendChild(img); row.appendChild(info); row.appendChild(act);
            box.appendChild(row);
          });
        } catch (e) { box.textContent = e.message; }
      }
      const btnSave = document.getElementById("btnSaveFav");
      if (btnSave) {
        btnSave.onclick = async () => {
          const name = document.getElementById("custName").value.trim();
          const url = document.getElementById("custUrl").value.trim();
          const image = document.getElementById("custIcon").value.trim();
          if (!name || !url) { alert("Renseignez au moins le Nom et l'URL."); return; }
          btnSave.disabled = true;
          await request("/api/favorites/save", { name, url, image });
          btnSave.disabled = false;
          loadFavorites();
        };
      }
      document.addEventListener("DOMContentLoaded", loadFavorites);
      setTimeout(loadFavorites, 500);
    })();
  </script>
</body>'''

if "PRESET_APPS" not in h:
    h = h.replace("</body>", fav_js, 1)
    open(p, "w", encoding="utf-8").write(h)
print("OK JS Favoris ajouté")
