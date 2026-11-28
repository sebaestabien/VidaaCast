p = "/mnt/user/appdata/vidaacast/core/dashboard.html"
with open(p, "r", encoding="utf-8") as f:
    h = f.read()

css = '''    .sidee-tabs { display: flex; flex-wrap: wrap; gap: 10px; margin: 22px 0 18px 0; border-bottom: 1px solid var(--line); padding-bottom: 12px; }
    .sidee-tab { padding: 9px 18px; border-radius: 999px; border: 1px solid var(--line); background: rgba(255,255,255,.5); color: var(--muted); font-size: 13px; font-weight: 600; cursor: pointer; }
    .sidee-tab.active { background: var(--ink); color: #fff; border-color: var(--ink); }
    .tile-row { display: flex; align-items: center; justify-content: space-between; gap: 12px; padding: 12px 16px; border: 1px solid var(--line); border-radius: 12px; background: rgba(255,255,255,.55); flex-wrap: wrap; }
    .tile-info { display: flex; flex-direction: column; gap: 3px; flex: 1; }
    .tile-info span { font-size: 11px; color: var(--muted); word-break: break-all; }
    .btn-danger { background: #fee2e2; color: #b91c1c; border: 1px solid #fca5a5; }
  </style>'''
h = h.replace("  </style>", css, 1)

nav = '''    <div class="sidee-tabs">
      <button type="button" class="sidee-tab active" id="tabCatalogBtn">Catalogue officiel</button>
      <button type="button" class="sidee-tab" id="tabCustomBtn">Application personnalisée</button>
      <button type="button" class="sidee-tab" id="tabManageBtn">Gérer mes tuiles</button>
    </div>
    <section class="catalog" id="panelCatalog" aria-labelledby="catalogTitle">'''
h = h.replace('<section class="catalog" aria-labelledby="catalogTitle">', nav, 1)

panels = '''      </div>
    </section>
    <section id="panelCustom" hidden>
      <div class="section-head"><h2>Application Web Personnalisée</h2></div>
      <article class="panel" style="padding:24px;display:grid;gap:16px;">
        <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:16px;">
          <div class="field"><label for="custName">Nom *</label><input id="custName" type="text" maxlength="40" placeholder="Ex: Plex"></div>
          <div class="field"><label for="custUrl">URL *</label><input id="custUrl" type="url" placeholder="https://... ou http://192.168.1.x:32400/web"></div>
          <div class="field"><label for="custIcon">Icône HTTPS (optionnel)</label><input id="custIcon" type="url" placeholder="https://.../icon.png"></div>
        </div>
        <div class="field-error" id="custError" hidden></div>
        <div><button class="button primary" id="btnInstallCustom" disabled><span>Installer l'application</span></button></div>
      </article>
    </section>
    <section id="panelManage" hidden>
      <div class="section-head"><h2>Tuiles sur la TV</h2><button type="button" class="button secondary" id="btnRefreshTiles" disabled><span>Actualiser</span></button></div>
      <article class="panel" style="padding:20px;display:grid;gap:12px;"><div id="tilesListContainer" style="display:grid;gap:10px;"><span class="help-text">Connectez votre TV puis cliquez sur Actualiser.</span></div></article>
    </section>'''

h = h.replace('''      </div>
    </section>
    <div class="utilities">''', panels + '\n    <div class="utilities">', 1)

h = h.replace("function updateInstallButtons() {", """function updateInstallButtons() {
      if (document.getElementById("btnInstallCustom")) document.getElementById("btnInstallCustom").disabled = !linked || installBusy;
      if (document.getElementById("btnRefreshTiles")) document.getElementById("btnRefreshTiles").disabled = !linked;""", 1)

h = h.replace('const buttons = {nuvio: "btnInstall", stremio: "btnInstallStremio", jellyfin: "btnInstallJf"};', 'const buttons = {nuvio: "btnInstall", stremio: "btnInstallStremio", jellyfin: "btnInstallJf", custom: "btnInstallCustom"};')
h = h.replace('const names = {nuvio: "Nuvio", stremio: "Stremio", jellyfin: "Jellyfin"};', 'const names = {nuvio: "Nuvio", stremio: "Stremio", jellyfin: "Jellyfin", custom: (extra && extra.name) ? extra.name : "Custom"};')

js = '''    $("jfsrv").onkeydown = event => { if (event.key === "Enter" && !$("btnInstallJf").disabled) $("btnInstallJf").click(); };
    function switchTab(b, p) {
      ["tabCatalogBtn","tabCustomBtn","tabManageBtn"].forEach(i => $(i).classList.remove("active"));
      ["panelCatalog","panelCustom","panelManage"].forEach(i => $(i).hidden = true);
      $(b).classList.add("active"); $(p).hidden = false;
    }
    $("tabCatalogBtn").onclick = () => switchTab("tabCatalogBtn", "panelCatalog");
    $("tabCustomBtn").onclick = () => switchTab("tabCustomBtn", "panelCustom");
    $("tabManageBtn").onclick = () => { switchTab("tabManageBtn", "panelManage"); if (linked) loadTvTiles(); };
    $("btnInstallCustom").onclick = () => {
      const name = $("custName").value.trim(), url = $("custUrl").value.trim(), image = $("custIcon").value.trim();
      if (!name || !url) { $("custError").textContent = "Nom et URL requis."; $("custError").hidden = false; return; }
      $("custError").hidden = true; installApp("custom", {name, url, image});
    };
    async function loadTvTiles() {
      if (!linked) return;
      const box = $("tilesListContainer"); busy("btnRefreshTiles", true, "Chargement…");
      try {
        const res = await request("/api/tiles/list", {});
        box.innerHTML = "";
        (res.tiles || []).forEach(t => {
          const row = document.createElement("div"); row.className = "tile-row";
          const info = document.createElement("div"); info.className = "tile-info";
          info.innerHTML = "<strong>" + t.name + " (" + t.app_id + ")</strong><span>" + (t.url || "App système") + "</span>";
          const act = document.createElement("div"); act.style.cssText = "display:flex;gap:8px;";
          if (t.url) {
            const bL = document.createElement("button"); bL.className = "button secondary"; bL.textContent = "Lancer";
            bL.onclick = async () => { bL.disabled = true; await request("/api/tiles/launch", t); bL.disabled = false; };
            act.appendChild(bL);
          }
          const bD = document.createElement("button"); bD.className = "button btn-danger"; bD.textContent = "Supprimer";
          bD.onclick = async () => { if (!confirm("Supprimer " + t.name + " ?")) return; bD.disabled = true; await request("/api/tiles/delete", t); setTimeout(loadTvTiles, 1500); };
          act.appendChild(bD); row.appendChild(info); row.appendChild(act); box.appendChild(row);
        });
      } catch (e) { box.textContent = e.message; } finally { busy("btnRefreshTiles", false); }
    }
    $("btnRefreshTiles").onclick = loadTvTiles;'''
h = h.replace('$("jfsrv").onkeydown = event => { if (event.key === "Enter" && !$("btnInstallJf").disabled) $("btnInstallJf").click(); };', js, 1)

with open(p, "w", encoding="utf-8") as f:
    f.write(h)
print("OK Bloc 1")
