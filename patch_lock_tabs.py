p = "/mnt/user/appdata/vidaacast/core/dashboard.html"
with open(p, "r", encoding="utf-8") as f:
    h = f.read()

# 1. CSS : cadenas devant les onglets verrouillés + curseur de souris en cadenas au survol
lock_css = '''    .sidee-tab:disabled {
      opacity: 0.5;
      cursor: url("data:image/svg+xml;utf8,<svg xmlns='http://w3.org' width='22' height='22' viewBox='0 0 24 24'><text y='18' font-size='18'>🔒</text></svg>") 11 11, not-allowed;
    }
    .sidee-tab:disabled::before {
      content: "🔒 ";
      font-size: 12px;
    }
  </style>'''

if ".sidee-tab:disabled {" in h:
    start = h.index("    .sidee-tab:disabled")
    end = h.index("  </style>", start)
    h = h[:start] + lock_css + h[end + len("  </style>"):]
else:
    h = h.replace("  </style>", lock_css, 1)

# 2. Désactiver les 3 onglets et masquer le catalogue par défaut tant que non connecté
h = h.replace('<button type="button" class="sidee-tab active" id="tabCatalogBtn">', '<button type="button" class="sidee-tab" id="tabCatalogBtn" disabled>')
h = h.replace('<button type="button" class="sidee-tab" id="tabCustomBtn">', '<button type="button" class="sidee-tab" id="tabCustomBtn" disabled>')
h = h.replace('<button type="button" class="sidee-tab" id="tabManageBtn">', '<button type="button" class="sidee-tab" id="tabManageBtn" disabled>')
h = h.replace('<section class="catalog" id="panelCatalog"', '<section class="catalog" id="panelCatalog" hidden')

# 3. Gérer l'affichage et le déverrouillage des 3 onglets selon l'état de connexion (linked)
old_block = '''if (document.getElementById("btnRefreshTiles")) document.getElementById("btnRefreshTiles").disabled = !linked;
      ["tabCatalogBtn", "tabCustomBtn", "tabManageBtn"].forEach(id => {
        if (document.getElementById(id)) document.getElementById(id).disabled = !linked;
      });
      if (!linked) {
        ["tabCatalogBtn", "tabCustomBtn", "tabManageBtn"].forEach(id => {
          if (document.getElementById(id)) document.getElementById(id).classList.remove("active");
        });
        ["panelCatalog", "panelCustom", "panelManage"].forEach(id => {
          if (document.getElementById(id)) document.getElementById(id).hidden = true;
        });
      } else {
        const anyOpen = ["panelCatalog", "panelCustom", "panelManage"].some(id => document.getElementById(id) && !document.getElementById(id).hidden);
        if (!anyOpen && typeof switchTab === "function") switchTab("tabCatalogBtn", "panelCatalog");
      }'''

new_block = '''if (document.getElementById("btnRefreshTiles")) document.getElementById("btnRefreshTiles").disabled = !linked;
      ["tabCatalogBtn", "tabCustomBtn", "tabManageBtn"].forEach(id => {
        const el = document.getElementById(id);
        if (el) {
          el.disabled = !linked;
          el.title = !linked ? "Connectez d'abord votre TV" : "";
        }
      });
      if (!linked) {
        ["tabCatalogBtn", "tabCustomBtn", "tabManageBtn"].forEach(id => {
          if (document.getElementById(id)) document.getElementById(id).classList.remove("active");
        });
        ["panelCatalog", "panelCustom", "panelManage"].forEach(id => {
          if (document.getElementById(id)) document.getElementById(id).hidden = true;
        });
      } else {
        const anyOpen = ["panelCatalog", "panelCustom", "panelManage"].some(id => document.getElementById(id) && !document.getElementById(id).hidden);
        if (!anyOpen && typeof switchTab === "function") switchTab("tabCatalogBtn", "panelCatalog");
      }'''

if old_block in h:
    h = h.replace(old_block, new_block, 1)
elif 'if (document.getElementById("btnRefreshTiles")) document.getElementById("btnRefreshTiles").disabled = !linked;' in h:
    h = h.replace('if (document.getElementById("btnRefreshTiles")) document.getElementById("btnRefreshTiles").disabled = !linked;', new_block, 1)

# 4. Sécuriser le clic sur les 3 onglets
h = h.replace('$("tabCatalogBtn").onclick = () => switchTab("tabCatalogBtn", "panelCatalog");', '$("tabCatalogBtn").onclick = () => { if (linked) switchTab("tabCatalogBtn", "panelCatalog"); };')
h = h.replace('$("tabCustomBtn").onclick = () => switchTab("tabCustomBtn", "panelCustom");', '$("tabCustomBtn").onclick = () => { if (linked) switchTab("tabCustomBtn", "panelCustom"); };')
h = h.replace('$("tabManageBtn").onclick = () => { switchTab("tabManageBtn", "panelManage"); if (linked) loadTvTiles(); };', '$("tabManageBtn").onclick = () => { if (linked) { switchTab("tabManageBtn", "panelManage"); loadTvTiles(); } };')

with open(p, "w", encoding="utf-8") as f:
    f.write(h)
print("OK Curseur et icône cadenas ajoutés")
