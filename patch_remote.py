p = "/mnt/user/appdata/vidaacast/core/dashboard.html"
h = open(p, encoding="utf-8").read()

# 1. CSS de la télécommande virtuelle (compatible mode sombre 4 couleurs)
remote_css = '''    .remote-shell { max-width: 380px; margin: 0 auto; background: #181b22; border: 1px solid rgba(255,255,255,0.14); border-radius: 28px; padding: 22px 20px; display: grid; gap: 18px; box-shadow: 0 18px 40px rgba(0,0,0,0.45); }
    .remote-row { display: flex; justify-content: space-between; align-items: center; gap: 10px; }
    .r-btn { flex: 1; padding: 12px 10px; border-radius: 14px; border: 1px solid rgba(255,255,255,0.14); background: #222631; color: #f3f4f6; font-size: 13px; font-weight: 600; cursor: pointer; display: inline-flex; flex-direction: column; align-items: center; justify-content: center; gap: 4px; transition: transform 0.1s, border-color 0.15s, background 0.15s; user-select: none; }
    .r-btn:hover { border-color: var(--accent, #38bdf8); background: #282d3a; }
    .r-btn:active { transform: scale(0.94); background: var(--accent, #38bdf8); color: var(--accent-fg, #0f172a); }
    .r-btn.power { color: #f87171; border-color: rgba(248,113,113,0.35); flex: 0 0 54px; height: 46px; border-radius: 50%; }
    .r-btn.power:active { background: #ef4444; color: #fff; }
    .dpad-grid { display: grid; grid-template-columns: repeat(3, 68px); grid-template-rows: repeat(3, 62px); gap: 8px; justify-content: center; margin: 4px auto; }
    .dpad-btn { border-radius: 18px; border: 1px solid rgba(255,255,255,0.16); background: #222631; color: #f3f4f6; font-size: 18px; font-weight: 700; cursor: pointer; display: flex; align-items: center; justify-content: center; transition: transform 0.1s, border-color 0.15s; user-select: none; }
    .dpad-btn:hover { border-color: var(--accent, #38bdf8); }
    .dpad-btn:active { transform: scale(0.93); background: var(--accent, #38bdf8); color: var(--accent-fg, #0f172a); }
    .dpad-ok { border-radius: 50%; background: var(--accent, #38bdf8); color: var(--accent-fg, #0f172a); border: none; font-size: 15px; font-weight: 800; }
    .dpad-ok:active { transform: scale(0.92); filter: brightness(0.9); }
    .rocker { display: flex; flex-direction: column; align-items: center; background: #222631; border: 1px solid rgba(255,255,255,0.14); border-radius: 18px; padding: 4px; width: 68px; }
    .rocker button { width: 100%; padding: 12px 0; border: none; background: transparent; color: #f3f4f6; font-size: 16px; font-weight: 700; cursor: pointer; border-radius: 14px; }
    .rocker button:hover { color: var(--accent, #38bdf8); }
    .rocker button:active { background: var(--accent, #38bdf8); color: var(--accent-fg, #0f172a); }
    .rocker span { font-size: 11px; font-weight: 700; color: #9ca3af; letter-spacing: 0.05em; padding: 2px 0; }
    .numpad-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 8px; margin-top: 2px; }
    .numpad-btn { padding: 11px 0; border-radius: 12px; border: 1px solid rgba(255,255,255,0.14); background: #222631; color: #f3f4f6; font-size: 15px; font-weight: 700; cursor: pointer; transition: transform 0.1s, border-color 0.15s, background 0.15s; user-select: none; }
    .numpad-btn:hover { border-color: var(--accent, #38bdf8); background: #282d3a; }
    .numpad-btn:active { transform: scale(0.94); background: var(--accent, #38bdf8); color: var(--accent-fg, #0f172a); }
  </style>'''

if ".remote-shell" not in h:
    h = h.replace("  </style>", remote_css, 1)

# 2. Ajouter le bouton d'onglet "<svg class="icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="width:16px;height:16px;vertical-align:-3px;margin-right:5px;" aria-hidden="true"><rect x="7" y="2" width="10" height="20" rx="2"/><circle cx="12" cy="8" r="1.5"/><line x1="12" y1="13" x2="12" y2="13.01"/><line x1="10" y1="16" x2="14" y2="16"/></svg>Télécommande" dans la barre d'onglets
old_tab_anchor = '<button type="button" class="sidee-tab" id="tabManageBtn" disabled>Gérer mes tuiles</button>'
new_tab_anchor = '''<button type="button" class="sidee-tab" id="tabManageBtn" disabled>Gérer mes tuiles</button>
      <button type="button" class="sidee-tab" id="tabRemoteBtn" disabled><span class="guide-dot" id="remoteDot"></span><span id="tabRemoteLabel"><svg class="icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="width:16px;height:16px;vertical-align:-3px;margin-right:5px;" aria-hidden="true"><rect x="7" y="2" width="10" height="20" rx="2"/><circle cx="12" cy="8" r="1.5"/><line x1="12" y1="13" x2="12" y2="13.01"/><line x1="10" y1="16" x2="14" y2="16"/></svg>Télécommande</span></button>'''

if 'id="tabRemoteBtn"' not in h:
    h = h.replace(old_tab_anchor, new_tab_anchor, 1)

open(p, "w", encoding="utf-8").write(h)

h = open(p, encoding="utf-8").read()

remote_panel = '''    <section id="panelRemote" hidden>
      <div class="section-head"><h2><svg class="icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="width:16px;height:16px;vertical-align:-3px;margin-right:5px;" aria-hidden="true"><rect x="7" y="2" width="10" height="20" rx="2"/><circle cx="12" cy="8" r="1.5"/><line x1="12" y1="13" x2="12" y2="13.01"/><line x1="10" y1="16" x2="14" y2="16"/></svg>Télécommande Virtuelle VIDAA</h2><span class="section-meta" id="remoteStatus">Prête</span></div>
      <div class="remote-shell">
        <div class="remote-row">
          <button type="button" class="r-btn power" data-rkey="KEY_POWER" title="Marche / Arrêt">⏻</button>
          <button type="button" class="r-btn" data-rkey="KEY_SOURCES" title="Sources HDMI">📺 Sources</button>
          <button type="button" class="r-btn" data-rkey="KEY_MENU" title="Menu TV">⚙️ Menu</button>
        </div>
        <div class="dpad-grid">
          <div></div>
          <button type="button" class="dpad-btn" data-rkey="KEY_UP" aria-label="Haut">▲</button>
          <div></div>
          <button type="button" class="dpad-btn" data-rkey="KEY_LEFT" aria-label="Gauche">◀</button>
          <button type="button" class="dpad-btn dpad-ok" data-rkey="KEY_OK" aria-label="OK">OK</button>
          <button type="button" class="dpad-btn" data-rkey="KEY_RIGHT" aria-label="Droite">▶</button>
          <div></div>
          <button type="button" class="dpad-btn" data-rkey="KEY_DOWN" aria-label="Bas">▼</button>
          <div></div>
        </div>
        <div class="remote-row">
          <button type="button" class="r-btn" data-rkey="KEY_RETURNS">↩️ Retour</button>
          <button type="button" class="r-btn" data-rkey="KEY_HOME">🏠 Accueil</button>
          <button type="button" class="r-btn" data-rkey="KEY_EXIT">✖️ Quitter</button>
        </div>
        <div class="remote-row" style="justify-content:space-around;">
          <div class="rocker">
            <button type="button" data-rkey="KEY_VOLUMEUP">+</button>
            <span>VOL</span>
            <button type="button" data-rkey="KEY_VOLUMEDOWN">−</button>
          </div>
          <div style="display:grid;gap:8px;">
            <button type="button" class="r-btn" data-rkey="KEY_MUTE" style="padding:10px 14px;">🔇 Mute</button>
            <button type="button" class="r-btn" data-rkey="KEY_INFO" style="padding:10px 14px;">ℹ️ Info</button>
          </div>
          <div class="rocker">
            <button type="button" data-rkey="KEY_CHANNELUP">▲</button>
            <span>CH</span>
            <button type="button" class="rocker-btn" data-rkey="KEY_CHANNELDOWN">▼</button>
          </div>
        </div>
        <div class="remote-row">
          <button type="button" class="r-btn" data-rkey="KEY_BACK" title="Reculer">⏪</button>
          <button type="button" class="r-btn" data-rkey="KEY_PLAY" title="Lecture">▶️</button>
          <button type="button" class="r-btn" data-rkey="KEY_PAUSE" title="Pause">⏸️</button>
          <button type="button" class="r-btn" data-rkey="KEY_STOP" title="Stop">⏹️</button>
          <button type="button" class="r-btn" data-rkey="KEY_FORWARDS" title="Avancer">⏩</button>
        </div>
        <div class="numpad-grid">
          <button type="button" class="numpad-btn" data-rkey="KEY_1">1</button>
          <button type="button" class="numpad-btn" data-rkey="KEY_2">2</button>
          <button type="button" class="numpad-btn" data-rkey="KEY_3">3</button>
          <button type="button" class="numpad-btn" data-rkey="KEY_4">4</button>
          <button type="button" class="numpad-btn" data-rkey="KEY_5">5</button>
          <button type="button" class="numpad-btn" data-rkey="KEY_6">6</button>
          <button type="button" class="numpad-btn" data-rkey="KEY_7">7</button>
          <button type="button" class="numpad-btn" data-rkey="KEY_8">8</button>
          <button type="button" class="numpad-btn" data-rkey="KEY_9">9</button>
          <button type="button" class="numpad-btn" data-rkey="KEY_PRECH" title="Chaîne précédente" style="font-size:12px;">↩️ Ch.</button>
          <button type="button" class="numpad-btn" data-rkey="KEY_0">0</button>
          <button type="button" class="numpad-btn" data-rkey="KEY_SUBTITLE" title="Sous-titres" style="font-size:12px;">💬 Sub</button>
        </div>
      </div>
    </section>
    <section id="panelGuide" hidden>'''

if 'id="panelRemote"' not in h:
    h = h.replace('    <section id="panelGuide" hidden>', remote_panel, 1)

remote_js = '''  <script>
    (function() {
      const bRem = document.getElementById("tabRemoteBtn");
      const pRem = document.getElementById("panelRemote");
      const rStat = document.getElementById("remoteStatus");

      // Synchroniser le verrouillage de l'onglet Télécommande avec les autres onglets
      setInterval(() => {
        if (!bRem) return;
        const isLinked = (typeof linked !== "undefined" && linked);
        bRem.disabled = !isLinked;
        const lbl = bRem.textContent.replace(/^🔒\s*/, "");
        bRem.textContent = isLinked ? lbl : ("🔒 " + lbl);
        if (!isLinked && pRem && !pRem.hidden) {
          pRem.hidden = true;
          bRem.classList.remove("active");
        }
      }, 400);

      if (bRem) {
        bRem.onclick = () => {
          if (typeof linked !== "undefined" && !linked) return;
          ["tabCatalogBtn", "tabCustomBtn", "tabManageBtn", "tabRemoteBtn", "tabGuideBtn"].forEach(id => {
            const b = document.getElementById(id);
            if (b) b.classList.toggle("active", id === "tabRemoteBtn");
          });
          ["panelCatalog", "panelCustom", "panelManage", "panelRemote", "panelGuide"].forEach(id => {
            const p = document.getElementById(id);
            if (p) p.hidden = (id !== "panelRemote");
          });
          const dot = document.getElementById("guideDot");
          if (dot) dot.classList.remove("open");
        };
      }

      // Fermer #panelRemote si on clique sur un autre onglet
      ["tabCatalogBtn", "tabCustomBtn", "tabManageBtn", "tabGuideBtn"].forEach(id => {
        const b = document.getElementById(id);
        if (b) {
          b.addEventListener("click", () => {
            if (pRem) pRem.hidden = true;
            if (bRem) bRem.classList.remove("active");
          });
        }
      });

      // Envoi des touches MQTT à la TV
      document.addEventListener("click", async function(e) {
        const btn = e.target.closest("[data-rkey]");
        if (!btn) return;
        const k = btn.getAttribute("data-rkey");
        if (!k) return;
        if (rStat) rStat.textContent = "Envoi : " + k + "…";
        try {
          const res = await request("/api/remote/key", { key: k });
          if (rStat) rStat.textContent = res.ok ? ("✅ " + k) : ("❌ " + (res.error || "Erreur"));
        } catch (err) {
          if (rStat) rStat.textContent = "❌ Erreur réseau";
        }
      });
    })();
  </script>
</body>'''

if 'id="panelRemote"' in h and "data-rkey" in h and "/api/remote/key" not in h:
    h = h.replace("</body>", remote_js, 1)

open(p, "w", encoding="utf-8").write(h)
print("OK Télécommande virtuelle VIDAA ajoutée")
