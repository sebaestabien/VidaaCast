p = "/mnt/user/appdata/vidaacast/core/dashboard.html"
h = open(p, encoding="utf-8").read()

it_part1 = r'''      window.PRESETS_I18N.it = {
        heading: "💡 Catalogo idee Docker compatibili (1 clic per precompilare)",
        siteBtn: "🌐 Sito ↗",
        prefilled: "✨ Precompilato (clicca su Testa)",
        cats: [
          { cat: "🎬 1. Multimedia e Video", subs: [
            { name: "Server Film, Serie e Video Personali", apps: [
              { n: "Emby", u: "http://" + baseHost + ":8096", i: CDN + "emby.png", d: "Server multimediale completo e fluido per trasmettere film, serie e video sulla TV.", w: "https://emby.media" },
              { n: "Plex", u: "http://" + baseHost + ":32400/web", i: CDN + "plex.png", d: "Piattaforma di streaming personale con copertine automatiche, profili e riproduzione diretta.", w: "https://plex.tv" },
              { n: "TubeArchivist", u: "http://" + baseHost + ":8000", i: CDN + "tubearchivist.png", d: "Archivia localmente i tuoi canali e video YouTube preferiti su Unraid senza pubblicità.", w: "https://tubearchivist.com" }
            ]},
            { name: "TV in diretta, IPTV e Registratore (DVR)", apps: [
              { n: "Threadfin", u: "http://" + baseHost + ":34400", i: CDN + "tvheadend.png", d: "Proxy M3U e guida EPG per integrare i canali TV/IPTV in Jellyfin, Emby o Plex.", w: "https://github.com" },
              { n: "NextPVR", u: "http://" + baseHost + ":8866", i: CDN + "nextpvr.png", d: "Registratore TV digitale con lettore web integrato e programmazione dei programmi.", w: "https://nextpvr.com" }
            ]}
          ]},
          { cat: "🎵 2. Audio, Musica e Podcast", subs: [
            { name: "Streaming Musicale Hi-Fi", apps: [
              { n: "Navidrome", u: "http://" + baseHost + ":4533", i: CDN + "navidrome.png", d: "Server musicale ultraleggero per ascoltare tutta la tua libreria MP3/FLAC sulla TV.", w: "https://navidrome.org" },
              { n: "Swing Music", u: "http://" + baseHost + ":1970", i: CDN + "airsonic.png", d: "Lettore audio moderno con copertine grandi e testi sincronizzati sullo schermo.", w: "https://vercel.app" }
            ]},
            { name: "Audiolibri, Podcast e Radio", apps: [
              { n: "Audiobookshelf", u: "http://" + baseHost + ":13378", i: CDN + "audiobookshelf.png", d: "Gestore di audiolibri e podcast con salvataggio automatico della posizione di ascolto.", w: "https://audiobookshelf.org" },
              { n: "AzuraCast", u: "http://" + baseHost + ":8080", i: CDN + "azuracast.png", d: "Suite completa per trasmettere le tue web radio e flussi musicali sulla rete locale.", w: "https://azuracast.com" }
            ]}
          ]},
          { cat: "🖼️ 3. Foto e Ricordi di Famiglia", subs: [
            { name: "Gallerie e Presentazioni 4K", apps: [
              { n: "Immich", u: "http://" + baseHost + ":2283", i: CDN + "immich.png", d: "Gestore foto e video ad alte prestazioni ideale per presentazioni 4K sulla TV.", w: "https://immich.app" },
              { n: "PhotoPrism", u: "http://" + baseHost + ":2342", i: CDN + "photoprism.png", d: "Galleria intelligente ordinata per luoghi, date e volti con visualizzazione a schermo intero.", w: "https://photoprism.app" }
            ]}
          ]},'''

it_part2 = r'''
          { cat: "🏠 4. Casa Connessa e Sicurezza", subs: [
            { name: "Domotica e Pannelli di Controllo", apps: [
              { n: "Home Assistant", u: "http://" + baseHost + ":8123", i: CDN + "home-assistant.png", d: "Controlla luci, tapparelle, riscaldamento e sensori da una dashboard sulla TV.", w: "https://home-assistant.io" }
            ]},
            { name: "Videosorveglianza e Telecamere IP", apps: [
              { n: "Frigate NVR", u: "http://" + baseHost + ":5000", i: CDN + "frigate.png", d: "Registratore NVR con rilevamento IA e visione in diretta ultrarapida delle telecamere.", w: "https://frigate.video" },
              { n: "go2rtc", u: "http://" + baseHost + ":1984", i: CDN + "motioneye.png", d: "Gateway video WebRTC a latenza quasi zero per aprire una telecamera in 1 secondo.", w: "https://github.com" }
            ]}
          ]},
          { cat: "🖥️ 5. Portali Home e Utilità TV", subs: [
            { name: "Launcher e Dashboard", apps: [
              { n: "Homarr", u: "http://" + baseHost + ":7575", i: CDN + "homarr.png", d: "Portale visivo che raggruppa tutti i tuoi servizi Unraid in grandi riquadri per TV.", w: "https://homarr.dev" },
              { n: "Homepage", u: "http://" + baseHost + ":3000", i: CDN + "homepage.png", d: "Dashboard pulita con meteo, stato del server Unraid e collegamenti rapidi.", w: "https://gethomepage.dev" }
            ]},
            { name: "Giochi e Retro Gaming Web", apps: [
              { n: "EmulatorJS", u: "http://" + baseHost + ":3001", i: CDN + "retroarch.png", d: "Console retrò nel browser della TV compatibile con controller Bluetooth.", w: "https://emulatorjs.org" }
            ]}
          ]}
        ]
      };
      window.renderPresetsCatalog();'''

if "window.PRESETS_I18N.it =" not in h:
    h = h.replace("      window.renderPresetsCatalog();", it_part1 + it_part2, 1)
    open(p, "w", encoding="utf-8").write(h)
    print("OK Italien (it) ajouté pour le Catalogue")
