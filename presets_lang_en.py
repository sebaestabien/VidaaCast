import re

p = "/mnt/user/appdata/vidaacast/core/dashboard.html"
h = open(p, encoding="utf-8").read()

h = h.replace(
    '<h2>💡 Catalogue d\'idées Docker compatibles (1 clic pour pré-remplir)</h2>',
    '<h2 id="presetsMainTitle">💡 Catalogue d\'idées Docker compatibles (1 clic pour pré-remplir)</h2>'
)
h = re.sub(r'\s*<script>\s*\(function\(\)\s*\{\s*const box = document\.getElementById\("dockerPresetsContainer"\);.*?</script>', '', h, flags=re.DOTALL)

part1 = r'''  <script>
    (function() {
      const box = document.getElementById("dockerPresetsContainer");
      if (!box) return;
      const baseHost = window.location.hostname || "192.168.1.19";
      const CDN = "https://jsdelivr.net";

      window.PRESETS_I18N = {
        fr: {
          heading: "💡 Catalogue d'idées Docker compatibles (1 clic pour pré-remplir)",
          siteBtn: "🌐 Site ↗",
          prefilled: "✨ Pré-rempli (cliquez sur Tester)",
          cats: [
            { cat: "🎬 1. Multimédia & Vidéo", subs: [
              { name: "Serveurs Films, Séries & Vidéos", apps: [
                { n: "Emby", u: "http://" + baseHost + ":8096", i: CDN + "emby.png", d: "Serveur multimédia complet et fluide pour diffuser vos films, séries et vidéos personnelles sur TV.", w: "https://emby.media" },
                { n: "Plex", u: "http://" + baseHost + ":32400/web", i: CDN + "plex.png", d: "Plateforme de streaming personnelle avec jaquettes automatiques, profils et lecture directe.", w: "https://plex.tv" },
                { n: "TubeArchivist", u: "http://" + baseHost + ":8000", i: CDN + "tubearchivist.png", d: "Archive localement vos chaînes et vidéos YouTube favorites sur Unraid sans publicité.", w: "https://tubearchivist.com" }
              ]},
              { name: "TV en direct, IPTV & Enregistreur (DVR)", apps: [
                { n: "Threadfin", u: "http://" + baseHost + ":34400", i: CDN + "tvheadend.png", d: "Proxy M3U et guide EPG pour injecter vos chaînes TNT/IPTV dans Jellyfin, Emby ou Plex.", w: "https://github.com" },
                { n: "NextPVR", u: "http://" + baseHost + ":8866", i: CDN + "nextpvr.png", d: "Enregistreur TV numérique avec lecteur web intégré et programmation des émissions.", w: "https://nextpvr.com" }
              ]}
            ]},
            { cat: "🎵 2. Audio, Musique & Podcasts", subs: [
              { name: "Streaming Musical Hi-Fi", apps: [
                { n: "Navidrome", u: "http://" + baseHost + ":4533", i: CDN + "navidrome.png", d: "Serveur musical ultra-léger pour écouter toute votre collection MP3/FLAC sur votre TV.", w: "https://navidrome.org" },
                { n: "Swing Music", u: "http://" + baseHost + ":1970", i: CDN + "airsonic.png", d: "Lecteur audio moderne avec pochettes grand format et paroles synchronisées à l'écran.", w: "https://vercel.app" }
              ]},
              { name: "Livres Audio, Podcasts & Radio", apps: [
                { n: "Audiobookshelf", u: "http://" + baseHost + ":13378", i: CDN + "audiobookshelf.png", d: "Gestionnaire de livres audio et podcasts avec sauvegarde de la position de lecture.", w: "https://audiobookshelf.org" },
                { n: "AzuraCast", u: "http://" + baseHost + ":8080", i: CDN + "azuracast.png", d: "Suite complète pour diffuser vos propres webradios et flux musicaux sur le réseau local.", w: "https://azuracast.com" }
              ]}
            ]},
            { cat: "🖼️ 3. Photos & Souvenirs Familiaux", subs: [
              { name: "Galeries & Diaporamas 4K", apps: [
                { n: "Immich", u: "http://" + baseHost + ":2283", i: CDN + "immich.png", d: "Gestionnaire photo/vidéo haute performance idéal pour lancer des diaporamas 4K sur la TV.", w: "https://immich.app" },
                { n: "PhotoPrism", u: "http://" + baseHost + ":2342", i: CDN + "photoprism.png", d: "Galerie photo intelligente classée par lieux, dates et visages avec affichage plein écran.", w: "https://photoprism.app" }
              ]}
            ]},
            { cat: "🏠 4. Maison Connectée & Sécurité", subs: [
              { name: "Domotique & Tableaux de bord", apps: [
                { n: "Home Assistant", u: "http://" + baseHost + ":8123", i: CDN + "home-assistant.png", d: "Pilotez vos lumières, volets, chauffage et capteurs depuis un tableau de bord TV.", w: "https://home-assistant.io" }
              ]},
              { name: "Vidéosurveillance & Caméras IP", apps: [
                { n: "Frigate NVR", u: "http://" + baseHost + ":5000", i: CDN + "frigate.png", d: "Enregistreur NVR avec détection IA et affichage en direct ultra-rapide de vos caméras.", w: "https://frigate.video" },
                { n: "go2rtc", u: "http://" + baseHost + ":1984", i: CDN + "motioneye.png", d: "Passerelle vidéo WebRTC à latence quasi nulle pour afficher une caméra en 1 seconde.", w: "https://github.com" }
              ]}
            ]},
            { cat: "🖥️ 5. Portails d'Accueil & Utilitaires TV", subs: [
              { name: "Lanceurs & Dashboards", apps: [
                { n: "Homarr", u: "http://" + baseHost + ":7575", i: CDN + "homarr.png", d: "Portail d'accueil visuel regroupant tous vos services Unraid sous forme de grandes tuiles.", w: "https://homarr.dev" },
                { n: "Homepage", u: "http://" + baseHost + ":3000", i: CDN + "homepage.png", d: "Tableau de bord épuré avec météo, état du serveur Unraid et raccourcis rapides.", w: "https://gethomepage.dev" }
              ]},
              { name: "Jeux & Rétrogaming Web", apps: [
                { n: "EmulatorJS", u: "http://" + baseHost + ":3001", i: CDN + "retroarch.png", d: "Console rétro dans le navigateur web de la TV compatible avec les manettes Bluetooth.", w: "https://emulatorjs.org" }
              ]}
            ]}
          ]
        },'''

part2 = r'''
        en: {
          heading: "💡 Compatible Docker App Ideas (1-click auto-fill)",
          siteBtn: "🌐 Website ↗",
          prefilled: "✨ Auto-filled (click Test)",
          cats: [
            { cat: "🎬 1. Media & Video", subs: [
              { name: "Movies, TV Shows & Personal Videos", apps: [
                { n: "Emby", u: "http://" + baseHost + ":8096", i: CDN + "emby.png", d: "Smooth, full-featured media server to stream your movies, shows, and home videos on TV.", w: "https://emby.media" },
                { n: "Plex", u: "http://" + baseHost + ":32400/web", i: CDN + "plex.png", d: "Personal streaming platform with automatic metadata, user profiles, and direct playback.", w: "https://plex.tv" },
                { n: "TubeArchivist", u: "http://" + baseHost + ":8000", i: CDN + "tubearchivist.png", d: "Locally archive your favorite YouTube channels and videos on Unraid ad-free.", w: "https://tubearchivist.com" }
              ]},
              { name: "Live TV, IPTV & DVR Recorder", apps: [
                { n: "Threadfin", u: "http://" + baseHost + ":34400", i: CDN + "tvheadend.png", d: "M3U proxy and EPG guide to feed live TV/IPTV channels into Jellyfin, Emby, or Plex.", w: "https://github.com" },
                { n: "NextPVR", u: "http://" + baseHost + ":8866", i: CDN + "nextpvr.png", d: "Digital TV recorder with built-in web player and scheduled show recordings.", w: "https://nextpvr.com" }
              ]}
            ]},
            { cat: "🎵 2. Audio, Music & Podcasts", subs: [
              { name: "Hi-Fi Music Streaming", apps: [
                { n: "Navidrome", u: "http://" + baseHost + ":4533", i: CDN + "navidrome.png", d: "Ultra-lightweight music server to stream your entire MP3/FLAC library on your TV.", w: "https://navidrome.org" },
                { n: "Swing Music", u: "http://" + baseHost + ":1970", i: CDN + "airsonic.png", d: "Modern self-hosted audio player with large album art and synced on-screen lyrics.", w: "https://vercel.app" }
              ]},
              { name: "Audiobooks, Podcasts & Radio", apps: [
                { n: "Audiobookshelf", u: "http://" + baseHost + ":13378", i: CDN + "audiobookshelf.png", d: "Audiobook and podcast manager with automatic playback progress sync.", w: "https://audiobookshelf.org" },
                { n: "AzuraCast", u: "http://" + baseHost + ":8080", i: CDN + "azuracast.png", d: "Complete suite to broadcast your own web radio stations on your local network.", w: "https://azuracast.com" }
              ]}
            ]},
            { cat: "🖼️ 3. Photos & Family Memories", subs: [
              { name: "4K Galleries & Slideshows", apps: [
                { n: "Immich", u: "http://" + baseHost + ":2283", i: CDN + "immich.png", d: "High-performance photo/video manager ideal for running 4K slideshows on your TV.", w: "https://immich.app" },
                { n: "PhotoPrism", u: "http://" + baseHost + ":2342", i: CDN + "photoprism.png", d: "Smart photo gallery organized by places, dates, and faces with fullscreen view.", w: "https://photoprism.app" }
              ]}
            ]},
            { cat: "🏠 4. Smart Home & Security", subs: [
              { name: "Home Automation & Dashboards", apps: [
                { n: "Home Assistant", u: "http://" + baseHost + ":8123", i: CDN + "home-assistant.png", d: "Control lights, blinds, climate, and sensors from a full-screen TV dashboard.", w: "https://home-assistant.io" }
              ]},
              { name: "Video Surveillance & IP Cameras", apps: [
                { n: "Frigate NVR", u: "http://" + baseHost + ":5000", i: CDN + "frigate.png", d: "AI-powered NVR with ultra-fast live viewing of all your security cameras.", w: "https://frigate.video" },
                { n: "go2rtc", u: "http://" + baseHost + ":1984", i: CDN + "motioneye.png", d: "Zero-latency WebRTC video gateway to pull up any camera feed in 1 second.", w: "https://github.com" }
              ]}
            ]},
            { cat: "🖥️ 5. Home Portals & TV Utilities", subs: [
              { name: "Launchers & Dashboards", apps: [
                { n: "Homarr", u: "http://" + baseHost + ":7575", i: CDN + "homarr.png", d: "Visual home portal grouping all your Unraid services into large TV-friendly tiles.", w: "https://homarr.dev" },
                { n: "Homepage", u: "http://" + baseHost + ":3000", i: CDN + "homepage.png", d: "Clean dashboard showing weather, Unraid server status, and quick web bookmarks.", w: "https://gethomepage.dev" }
              ]},
              { name: "Web Retro Gaming", apps: [
                { n: "EmulatorJS", u: "http://" + baseHost + ":3001", i: CDN + "retroarch.png", d: "Browser-based retro console on your TV supporting Bluetooth gamepads.", w: "https://emulatorjs.org" }
              ]}
            ]}
          ]
        }
      };'''

part3 = r'''
      window.renderPresetsCatalog = function() {
        const lang = window.currentLang || localStorage.getItem("sidee_lang") || "fr";
        const data = window.PRESETS_I18N[lang] || window.PRESETS_I18N.fr;
        const h2 = document.getElementById("presetsMainTitle");
        if (h2) h2.textContent = data.heading;

        box.innerHTML = data.cats.map(c =>
          '<div class="preset-cat"><div class="preset-cat-title">' + c.cat + '</div>' +
          c.subs.map(s =>
            '<div><div class="preset-sub">' + s.name + '</div><div class="preset-grid">' +
            s.apps.map(a =>
              '<div class="preset-card" role="button" tabindex="0" data-pn="' + a.n + '" data-pu="' + a.u + '" data-pi="' + a.i + '">' +
                '<div class="preset-card-head">' +
                  '<span class="preset-card-title"><img src="' + a.i + '" alt="" onerror="this.hidden=true"><span>' + a.n + '</span></span>' +
                  '<a class="preset-card-link" href="' + a.w + '" target="_blank" rel="noopener" onclick="event.stopPropagation();">' + data.siteBtn + '</a>' +
                '</div>' +
                '<p class="preset-card-desc">' + a.d + '</p>' +
              '</div>'
            ).join("") +
            '</div></div>'
          ).join("") +
          '</div>'
        ).join("");
      };

      box.addEventListener("click", (e) => {
        if (e.target.closest("a")) return;
        const card = e.target.closest(".preset-card");
        if (!card) return;
        const lang = window.currentLang || localStorage.getItem("sidee_lang") || "fr";
        const data = window.PRESETS_I18N[lang] || window.PRESETS_I18N.fr;
        const inpN = document.getElementById("custName");
        const inpU = document.getElementById("custUrl");
        const inpI = document.getElementById("custIcon");
        if (inpN) inpN.value = card.dataset.pn;
        if (inpU) inpU.value = card.dataset.pu;
        if (inpI) { inpI.value = card.dataset.pi; inpI.dispatchEvent(new Event("input")); }
        const badge = document.getElementById("urlTestBadge");
        if (badge) { badge.textContent = data.prefilled; badge.style.color = "var(--accent, #38bdf8)"; }
        document.getElementById("panelCustom")?.scrollIntoView({ behavior: "smooth", block: "start" });
      });

      window.renderPresetsCatalog();
      const sel = document.getElementById("langSelect");
      if (sel) sel.addEventListener("change", () => setTimeout(window.renderPresetsCatalog, 50));
    })();
  </script>
</body>'''

h = h.replace("</body>", part1 + part2 + part3, 1)
open(p, "w", encoding="utf-8").write(h)
print("OK Anglais (en) ajouté pour le Catalogue")
