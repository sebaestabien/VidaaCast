import re

p = "/mnt/user/appdata/vidaacast/core/dashboard.html"
h = open(p, encoding="utf-8").read()

guide_css = '''    .guide-dot { display: inline-block; width: 10px; height: 10px; border-radius: 50%; margin-right: 7px; background: #ef4444; border: 1.5px solid #0f1115; box-shadow: 0 0 4px rgba(0,0,0,0.65); transition: background 0.2s, box-shadow 0.2s; vertical-align: middle; }
    .guide-dot.open { background: #10b981; box-shadow: 0 0 6px rgba(16,185,129,0.7); }
    .utilities { display: block !important; width: 100% !important; }
    .utilities #activity { width: 100% !important; max-width: 100% !important; }
    html[data-theme="dark"] #guideContentBox h3,
    html[data-theme="dark"] #guideContentBox b {
      color: var(--accent, #38bdf8) !important;
    }
    html[data-theme="dark"] #guideContentBox code {
      background: #0f1115 !important;
      color: var(--accent, #38bdf8) !important;
      padding: 2px 5px;
      border-radius: 4px;
    }
  </style>'''

if ".guide-dot" not in h:
    h = h.replace("  </style>", guide_css, 1)

h = re.sub(r'<details><summary><svg class="icon" aria-hidden="true"><use href="#i-help"/></svg>.*?</details>\s*', '', h, flags=re.DOTALL)
h = h.replace('<details id="activity">', '<details id="activity" open>')

old_tabs = '<button type="button" class="sidee-tab" id="tabManageBtn" disabled>Gérer mes tuiles</button>\n    </div>'
new_tabs = '''<button type="button" class="sidee-tab" id="tabManageBtn" disabled>Gérer mes tuiles</button>
      <button type="button" class="sidee-tab" id="tabGuideBtn"><span class="guide-dot" id="guideDot"></span><span id="tabGuideLabel">📖 Guide</span></button>
    </div>'''
if 'id="tabGuideBtn"' not in h:
    h = h.replace(old_tabs, new_tabs, 1)
else:
    h = h.replace('<button type="button" class="sidee-tab" id="tabGuideBtn">📖 Guide</button>', '<button type="button" class="sidee-tab" id="tabGuideBtn"><span class="guide-dot" id="guideDot"></span><span id="tabGuideLabel">📖 Guide</span></button>')

guide_panel = '''    <section id="panelGuide" hidden>
      <div class="section-head"><h2 id="guideMainTitle">📖 Guide complet & Aide</h2></div>
      <div id="guideContentBox" style="display:grid;gap:14px;"></div>
    </section>
    <div class="utilities">'''
if 'id="panelGuide"' not in h:
    h = h.replace('    <div class="utilities">', guide_panel, 1)

if "GUIDE_DATA" in h:
    s = h.rindex("  <script>", 0, h.index("GUIDE_DATA"))
    e = h.index("</script>", s) + len("</script>")
    h = h[:s] + h[e:]

open(p, "w", encoding="utf-8").write(h)

h = open(p, encoding="utf-8").read()
guide_js_part1 = '''  <script>
    (function() {
      const GUIDE_DATA = {
        fr: {
          tab: "📖 Guide",
          title: "📖 Guide complet & Foire aux questions",
          cards: [
            { t: "1. Connexion à votre TV Hisense (VIDAA)", b: "En mode réseau Docker Bridge (recommandé), le bouton <b>Rechercher TV</b> est verrouillé. Cliquez sur <b>TV introuvable ? Saisir son adresse IP</b>, entrez l'IP locale de votre TV (ex : <code>192.168.1.50</code>) puis cliquez sur <b>Vérifier l'IP</b>. Cliquez ensuite sur <b>Demander un code</b> et saisissez le PIN à 4 chiffres affiché sur l'écran de votre téléviseur." },
            { t: "2. Utilisation depuis votre smartphone", b: "Scannez le <b>QR code</b> en haut de la page avec l'appareil photo de votre téléphone (sur le même réseau Wi-Fi) pour ouvrir Sidee avec votre clé d'accès pré-remplie et saisir le PIN directement devant la TV." },
            { t: "3. Catalogue officiel & Applications personnalisées", b: "Une fois la TV connectée, les 3 onglets d'action se déverrouillent :<br>• <b>Catalogue officiel :</b> Installez Nuvio, Stremio (version complète VIDAA TV) ou Jellyfin en un clic.<br>• <b>Application personnalisée :</b> Ajoutez n'importe quelle application web via son URL. Pour les serveurs auto-hébergés (Plex, Emby, Home Assistant…), utilisez toujours l'<b>adresse IP locale</b> du serveur (jamais <code>localhost</code>) et une icône directe en <b>HTTPS</b> (<code>.png</code> / <code>.jpg</code>). Utilisez le bouton <b>🔍 Tester</b> avant installation." },
            { t: "4. Favoris persistants & Gestion des tuiles", b: "• <b>⭐ Sauvegarder en favori :</b> Enregistre vos applications personnalisées sur votre serveur Unraid pour les réinstaller en 1 clic depuis votre PC ou votre téléphone.<br>• <b>Gérer mes tuiles :</b> Liste les applications installées sur la TV pour les lancer à distance ou supprimer une tuile obsolète." },
            { t: "5. Mode réseau Docker : Bridge vs Host", b: "Par défaut, le conteneur fonctionne en réseau isolé <b>Bridge (sidee_net)</b>, ce qui nécessite de saisir l'IP de la TV manuellement. Si vous basculez le conteneur en réseau <b>Host</b> dans Unraid et retirez <code>patch_disable_find.py</code>, la découverte automatique via <b>Rechercher TV</b> redevient active." },
            { t: "6. Dépannage & Questions fréquentes (Aide)", b: "• <b>TV introuvable ?</b> Gardez la TV allumée sur le même réseau local (évitez le Wi-Fi invité). Redémarrez la TV ou saisissez son IP manuellement.<br>• <b>Connexion refusée ?</b> Si la TV vient de s'allumer, attendez une minute puis réessayez.<br>• <b>Code PIN ou session expirée ?</b> Cliquez à nouveau sur <b>Demander un code</b> et validez le nouveau PIN affiché sur la TV.<br>• <b>La tuile n'apparaît pas ?</b> Vérifiez la ligne des favoris sur l'écran d'accueil ou redémarrez la TV.<br>• <b>Peut-on fermer l'installateur ?</b> Une fois l'application installée, Nuvio et Stremio s'ouvrent directement depuis la TV (Jellyfin ou un serveur Plex/Emby nécessitent que votre serveur Unraid reste allumé).<br>• <b>Ancienne icône Nuvio persistante ?</b> Supprimez la tuile depuis <i>Gérer mes tuiles</i> (ou le menu de la TV) puis réinstallez-la." },
            { t: "7. Téléviseurs compatibles avec Sidee", b: "• <b>Système requis :</b> Téléviseurs équipés de <b>VIDAA Smart OS</b> (notamment <b>VIDAA U6, U7, U8 et U9+</b>) prenant en charge l'appairage PIN réseau et les tuiles web HTML5.<br>• <b>Gammes Hisense compatibles (2022 – 2026) :</b> Séries Mini-LED, QLED, OLED et Laser TV sous VIDAA — incluant les gammes <b>U7S Pro, U7Q / U7Q Pro, U8Q, UR8S, UR9S, E7 Pro / E7Q Pro, E8S, U7SE, A7S, A85Q, CanvasTV S7, DécoTV S5</b> ainsi que les séries antérieures U6/U7/U8/A6/A7 sous VIDAA (modèles européens et internationaux).<br>• <b>Autres marques sous VIDAA OS :</b> Certains téléviseurs <b>Toshiba</b> (gammes européennes VIDAA), <b>Loewe / We. by Loewe</b>, <b>Schneider</b>, <b>Nordmende</b>, <b>Element</b> et <b>Akai</b> équipés de VIDAA OS récent.<br>• <b>Non compatibles :</b> Les téléviseurs Hisense ou Toshiba fonctionnant sous <b>Google TV</b>, <b>Android TV</b>, <b>Fire TV</b> ou <b>Roku TV</b> (notamment certaines références nord-américaines comme U88QG ou U65QF) ne sont pas pris en charge par Sidee." }
          ]
        },
        en: {
          tab: "📖 Guide",
          title: "📖 Complete User Guide & FAQ",
          cards: [
            { t: "1. Connecting to your Hisense TV (VIDAA)", b: "In Docker Bridge network mode (recommended), <b>Find TV</b> is locked. Click <b>TV not found? Check its IP address</b>, enter your TV's local IP (e.g. <code>192.168.1.50</code>) and click <b>Check TV IP</b>. Then click <b>Request code</b> and enter the 4-digit PIN displayed on your TV screen." },
            { t: "2. Using your smartphone", b: "Scan the <b>QR code</b> at the top of the page with your phone's camera (on the same Wi-Fi network) to open Sidee with your access key pre-filled and enter the PIN right in front of your TV." },
            { t: "3. Official Catalog & Custom Web Apps", b: "Once paired, the 3 action tabs unlock:<br>• <b>Official Catalog:</b> Install Nuvio, full Stremio for VIDAA TV, or Jellyfin in one click.<br>• <b>Custom App:</b> Add any web app by URL. For self-hosted servers (Plex, Emby, Home Assistant…), always use the server's <b>local IP address</b> (never <code>localhost</code>) and a direct <b>HTTPS</b> icon link (<code>.png</code> / <code>.jpg</code>). Use <b>🔍 Test</b> before installing." },
            { t: "4. Persistent Favorites & Tile Management", b: "• <b>⭐ Save to favorites:</b> Stores your custom apps on your Unraid server to reinstall them in 1 click from any device.<br>• <b>Manage Tiles:</b> Lists installed TV tiles to launch or remove them remotely." },
            { t: "5. Docker Network Mode: Bridge vs Host", b: "By default, the container runs in isolated <b>Bridge (sidee_net)</b> mode, requiring manual TV IP entry. Switching the container to <b>Host</b> mode in Unraid and removing <code>patch_disable_find.py</code> re-enables automatic TV discovery." },
            { t: "6. Troubleshooting & FAQ", b: "• <b>Can't find your TV?</b> Keep the TV on and on the same home network (avoid Guest Wi-Fi).<br>• <b>Connection refused?</b> If the TV just turned on, wait one minute and try again.<br>• <b>PIN or session expired?</b> Click <b>Request code</b> again and confirm the new PIN.<br>• <b>Tile hasn't appeared?</b> Check the favorites row on your TV launcher or restart the TV.<br>• <b>Can I close Sidee?</b> Once installed, apps launch directly from your TV (self-hosted apps still require your Unraid server to be running)." },
            { t: "7. Compatible TVs", b: "• <b>Required OS:</b> Smart TVs running <b>VIDAA OS</b> (specifically <b>VIDAA U6, U7, U8, and U9+</b>) with local network PIN pairing and HTML5 web tile support.<br>• <b>Compatible Hisense Lineups (2022 – 2026):</b> Mini-LED, QLED, OLED, and Laser TVs running VIDAA — including <b>U7S Pro, U7Q / U7Q Pro, U8Q, UR8S, UR9S, E7 Pro / E7Q Pro, E8S, U7SE, A7S, A85Q, CanvasTV S7, DécoTV S5</b>, and earlier U6/U7/U8/A6/A7 VIDAA models.<br>• <b>Other VIDAA Brands:</b> Selected <b>Toshiba</b> (European VIDAA models), <b>Loewe / We. by Loewe</b>, <b>Schneider</b>, <b>Nordmende</b>, <b>Element</b>, and <b>Akai</b> TVs running recent VIDAA OS.<br>• <b>Not Compatible:</b> Hisense or Toshiba TVs running <b>Google TV</b>, <b>Android TV</b>, <b>Fire TV</b>, or <b>Roku TV</b> (such as North American variants like U88QG or U65QF) are not supported." }
          ]
        }
      };'''

guide_js_part2 = '''
      function setGuideState(isOpen) {
        const pg = document.getElementById("panelGuide");
        const bg = document.getElementById("tabGuideBtn");
        const dot = document.getElementById("guideDot");
        if (pg) pg.hidden = !isOpen;
        if (bg) bg.classList.toggle("active", isOpen);
        if (dot) dot.classList.toggle("open", isOpen);
      }

      function renderGuide() {
        const lang = window.currentLang || localStorage.getItem("sidee_lang") || "fr";
        const g = GUIDE_DATA[lang] || GUIDE_DATA.fr;
        const lbl = document.getElementById("tabGuideLabel");
        if (lbl) lbl.textContent = g.tab;
        const title = document.getElementById("guideMainTitle");
        if (title) title.textContent = g.title;
        const box = document.getElementById("guideContentBox");
        if (box) {
          box.innerHTML = g.cards.map(c =>
            '<article class="panel" style="padding:18px 20px;display:grid;gap:6px;">' +
            '<h3 style="margin:0;font-size:15px;">' + c.t + '</h3>' +
            '<p style="margin:0;font-size:13.5px;line-height:1.55;color:var(--muted);">' + c.b + '</p>' +
            '</article>'
          ).join("");
        }
      }

      const bGuide = document.getElementById("tabGuideBtn");
      if (bGuide) {
        bGuide.onclick = () => {
          const pg = document.getElementById("panelGuide");
          const willOpen = pg ? pg.hidden : true;
          if (willOpen) {
            ["tabCatalogBtn", "tabCustomBtn", "tabManageBtn"].forEach(id => {
              const b = document.getElementById(id);
              if (b) b.classList.remove("active");
            });
            ["panelCatalog", "panelCustom", "panelManage"].forEach(id => {
              const p = document.getElementById(id);
              if (p) p.hidden = true;
            });
            setGuideState(true);
          } else {
            setGuideState(false);
            if (typeof linked !== "undefined" && linked) {
              const bCat = document.getElementById("tabCatalogBtn");
              const pCat = document.getElementById("panelCatalog");
              if (bCat) bCat.classList.add("active");
              if (pCat) pCat.hidden = false;
            }
          }
        };
      }

      ["tabCatalogBtn", "tabCustomBtn", "tabManageBtn"].forEach(id => {
        const b = document.getElementById(id);
        if (b) {
          b.addEventListener("click", () => {
            if (typeof linked !== "undefined" && linked) setGuideState(false);
          });
        }
      });

      renderGuide();
      setGuideState(false);
      const sel = document.getElementById("langSelect");
      if (sel) sel.addEventListener("change", () => setTimeout(renderGuide, 50));
    })();
  </script>
</body>'''

h = h.replace("</body>", guide_js_part1 + guide_js_part2, 1)
open(p, "w", encoding="utf-8").write(h)
print("OK Onglet Guide toggle (vert/rouge) + Fusion FAQ + Activité pleine largeur appliqués")
