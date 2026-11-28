import re

p = "/mnt/user/appdata/vidaacast/core/dashboard.html"
h = open(p, encoding="utf-8").read()

# 1. CSS enrichi pour afficher des cartes avec description et lien officiel actif
presets_css = '''    .preset-cat { border: 1px solid rgba(255,255,255,0.12); border-radius: 12px; padding: 14px 16px; background: #141820; display: grid; gap: 12px; }
    .preset-cat-title { font-size: 14px; font-weight: 700; color: var(--accent, #38bdf8); margin: 0; }
    .preset-sub { font-size: 12px; color: #9ca3af; font-weight: 600; margin: 2px 0 6px 0; }
    .preset-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(250px, 1fr)); gap: 10px; }
    .preset-card { display: flex; flex-direction: column; justify-content: space-between; gap: 8px; padding: 11px 13px; border-radius: 12px; border: 1px solid rgba(255,255,255,0.14); background: #222631; color: #f3f4f6; text-align: left; cursor: pointer; transition: border-color 0.15s, transform 0.1s, background 0.15s; }
    .preset-card:hover { border-color: var(--accent, #38bdf8); background: #282d3a; transform: translateY(-1px); }
    .preset-card-head { display: flex; align-items: center; justify-content: space-between; gap: 8px; }
    .preset-card-title { display: inline-flex; align-items: center; gap: 8px; font-size: 13.5px; font-weight: 700; color: #f3f4f6; }
    .preset-card-title img { width: 22px; height: 22px; border-radius: 5px; object-fit: cover; flex-shrink: 0; }
    .preset-card-desc { font-size: 12px; line-height: 1.45; color: #9ca3af; margin: 0; }
    .preset-card-link { display: inline-flex; align-items: center; gap: 4px; font-size: 11.5px; font-weight: 600; color: var(--accent, #38bdf8); text-decoration: none; width: fit-content; }
    .preset-card-link:hover { text-decoration: underline; }
  </style>'''

h = re.sub(r'\s*\.preset-cat \{.*?\.preset-chip img \{[^}]+\}', '\n' + presets_css[:-10], h, flags=re.DOTALL)
if ".preset-card {" not in h:
    h = h.replace("  </style>", presets_css, 1)

# 2. Remplacer l'ancien script PRESETS par la version avec descriptions et liens officiels
h = re.sub(r'\s*<script>\s*\(function\(\)\s*\{\s*const box = document\.getElementById\("dockerPresetsContainer"\);.*?</script>', '', h, flags=re.DOTALL)
h = re.sub(r'\s*<script>\s*\(function\(\)\s*\{\s*const baseHost = window\.location\.hostname.*?</script>', '', h, flags=re.DOTALL)

presets_js = '''  <script>
    (function() {
      const box = document.getElementById("dockerPresetsContainer");
      if (!box) return;
      const baseHost = window.location.hostname || "192.168.1.19";
      const CDN = "https://jsdelivr.net";
      const PRESETS = [
        {
          cat: "🎬 1. Multimédia & Vidéo",
          subs: [
            { name: "Serveurs Films, Séries & Vidéos", apps: [
              { n: "Emby", u: "http://" + baseHost + ":8096", i: CDN + "emby.png", d: "Serveur multimédia complet et fluide pour diffuser vos films, séries et vidéos personnelles sur TV.", w: "https://emby.media" },
              { n: "Plex", u: "http://" + baseHost + ":32400/web", i: CDN + "plex.png", d: "Plateforme de streaming personnelle avec jaquettes automatiques, profils et lecture directe.", w: "https://plex.tv" },
              { n: "TubeArchivist", u: "http://" + baseHost + ":8000", i: CDN + "tubearchivist.png", d: "Archive localement vos chaînes et vidéos YouTube favorites sur Unraid sans publicité.", w: "https://tubearchivist.com" }
            ]},
            { name: "TV en direct, IPTV & Enregistreur (DVR)", apps: [
              { n: "Threadfin", u: "http://" + baseHost + ":34400", i: CDN + "tvheadend.png", d: "Proxy M3U et guide EPG pour injecter vos chaînes TNT/IPTV dans Jellyfin, Emby ou Plex.", w: "https://github.com" },
              { n: "NextPVR", u: "http://" + baseHost + ":8866", i: CDN + "nextpvr.png", d: "Enregistreur TV numérique avec lecteur web intégré et programmation des émissions.", w: "https://nextpvr.com" }
            ]}
          ]
        },
        {
          cat: "🎵 2. Audio, Musique & Podcasts",
          subs: [
            { name: "Streaming Musical Hi-Fi", apps: [
              { n: "Navidrome", u: "http://" + baseHost + ":4533", i: CDN + "navidrome.png", d: "Serveur musical ultra-léger pour écouter toute votre collection MP3/FLAC sur votre TV.", w: "https://navidrome.org" },
              { n: "Swing Music", u: "http://" + baseHost + ":1970", i: CDN + "airsonic.png", d: "Lecteur audio moderne avec pochettes grand format et paroles synchronisées à l'écran.", w: "https://vercel.app" }
            ]},
            { name: "Livres Audio, Podcasts & Radio", apps: [
              { n: "Audiobookshelf", u: "http://" + baseHost + ":13378", i: CDN + "audiobookshelf.png", d: "Gestionnaire de livres audio et podcasts avec sauvegarde de la position de lecture.", w: "https://audiobookshelf.org" },
              { n: "AzuraCast", u: "http://" + baseHost + ":8080", i: CDN + "azuracast.png", d: "Suite complète pour diffuser vos propres webradios et flux musicaux sur le réseau local.", w: "https://azuracast.com" }
            ]}
          ]
        },
        {
          cat: "🖼️ 3. Photos & Souvenirs Familiaux",
          subs: [
            { name: "Galeries & Diaporamas 4K", apps: [
              { n: "Immich", u: "http://" + baseHost + ":2283", i: CDN + "immich.png", d: "Gestionnaire photo/vidéo haute performance idéal pour lancer des diaporamas 4K sur la TV.", w: "https://immich.app" },
              { n: "PhotoPrism", u: "http://" + baseHost + ":2342", i: CDN + "photoprism.png", d: "Galerie photo intelligente classée par lieux, dates et visages avec affichage plein écran.", w: "https://photoprism.app" }
            ]}
          ]
        },
        {
          cat: "🏠 4. Maison Connectée & Sécurité",
          subs: [
            { name: "Domotique & Tableaux de bord", apps: [
              { n: "Home Assistant", u: "http://" + baseHost + ":8123", i: CDN + "home-assistant.png", d: "Pilotez vos lumières, volets, chauffage et capteurs depuis un tableau de bord TV.", w: "https://home-assistant.io" }
            ]},
            { name: "Vidéosurveillance & Caméras IP", apps: [
              { n: "Frigate NVR", u: "http://" + baseHost + ":5000", i: CDN + "frigate.png", d: "Enregistreur NVR avec détection IA et affichage en direct ultra-rapide de vos caméras.", w: "https://frigate.video" },
              { n: "go2rtc", u: "http://" + baseHost + ":1984", i: CDN + "motioneye.png", d: "Passerelle vidéo WebRTC à latence quasi nulle pour afficher une caméra en 1 seconde.", w: "https://github.com" }
            ]}
          ]
        },
        {
          cat: "🖥️ 5. Portails d'Accueil & Utilitaires TV",
          subs: [
            { name: "Lanceurs & Dashboards", apps: [
              { n: "Homarr", u: "http://" + baseHost + ":7575", i: CDN + "homarr.png", d: "Portail d'accueil visuel regroupant tous vos services Unraid sous forme de grandes tuiles.", w: "https://homarr.dev" },
              { n: "Homepage", u: "http://" + baseHost + ":3000", i: CDN + "homepage.png", d: "Tableau de bord épuré avec météo, état du serveur Unraid et raccourcis rapides.", w: "https://gethomepage.dev" }
            ]},
            { name: "Jeux & Rétrogaming Web", apps: [
              { n: "EmulatorJS", u: "http://" + baseHost + ":3001", i: CDN + "retroarch.png", d: "Console rétro dans le navigateur web de la TV compatible avec les manettes Bluetooth.", w: "https://emulatorjs.org" }
            ]}
          ]
        }
      ];

      box.innerHTML = PRESETS.map(c =>
        '<div class="preset-cat"><div class="preset-cat-title">' + c.cat + '</div>' +
        c.subs.map(s =>
          '<div><div class="preset-sub">' + s.name + '</div><div class="preset-grid">' +
          s.apps.map(a =>
            '<div class="preset-card" role="button" tabindex="0" data-pn="' + a.n + '" data-pu="' + a.u + '" data-pi="' + a.i + '">' +
              '<div class="preset-card-head">' +
                '<span class="preset-card-title"><img src="' + a.i + '" alt="" onerror="this.hidden=true"><span>' + a.n + '</span></span>' +
                '<a class="preset-card-link" href="' + a.w + '" target="_blank" rel="noopener" onclick="event.stopPropagation();">🌐 Site ↗</a>' +
              '</div>' +
              '<p class="preset-card-desc">' + a.d + '</p>' +
            '</div>'
          ).join("") +
          '</div></div>'
        ).join("") +
        '</div>'
      ).join("");

      box.addEventListener("click", (e) => {
        if (e.target.closest("a")) return;
        const card = e.target.closest(".preset-card");
        if (!card) return;
        const inpN = document.getElementById("custName");
        const inpU = document.getElementById("custUrl");
        const inpI = document.getElementById("custIcon");
        if (inpN) inpN.value = card.dataset.pn;
        if (inpU) inpU.value = card.dataset.pu;
        if (inpI) { inpI.value = card.dataset.pi; inpI.dispatchEvent(new Event("input")); }
        const badge = document.getElementById("urlTestBadge");
        if (badge) { badge.textContent = "✨ Pré-rempli (cliquez sur Tester)"; badge.style.color = "var(--accent, #38bdf8)"; }
        document.getElementById("panelCustom")?.scrollIntoView({ behavior: "smooth", block: "start" });
      });
    })();
  </script>
</body>'''

h = h.replace("</body>", presets_js, 1)
open(p, "w", encoding="utf-8").write(h)
print("OK Cartes avec descriptions et liens officiels ajoutées !")
