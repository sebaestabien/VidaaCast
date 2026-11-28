p = "/mnt/user/appdata/vidaacast/core/dashboard.html"
h = open(p, encoding="utf-8").read()

es_part1 = r'''      window.PRESETS_I18N.es = {
        heading: "💡 Catálogo de ideas Docker compatibles (1 clic para rellenar)",
        siteBtn: "🌐 Web ↗",
        prefilled: "✨ Rellenado (pulsa Probar)",
        cats: [
          { cat: "🎬 1. Multimedia y Vídeo", subs: [
            { name: "Servidores de Películas, Series y Vídeos", apps: [
              { n: "Emby", u: "http://" + baseHost + ":8096", i: CDN + "emby.png", d: "Servidor multimedia completo y fluido para ver tus películas, series y vídeos en la TV.", w: "https://emby.media" },
              { n: "Plex", u: "http://" + baseHost + ":32400/web", i: CDN + "plex.png", d: "Plataforma de streaming personal con carátulas automáticas, perfiles y reproducción directa.", w: "https://plex.tv" },
              { n: "TubeArchivist", u: "http://" + baseHost + ":8000", i: CDN + "tubearchivist.png", d: "Archiva localmente tus canales y vídeos favoritos de YouTube en Unraid sin anuncios.", w: "https://tubearchivist.com" }
            ]},
            { name: "TV en directo, IPTV y Grabador (DVR)", apps: [
              { n: "Threadfin", u: "http://" + baseHost + ":34400", i: CDN + "tvheadend.png", d: "Proxy M3U y guía EPG para integrar canales TDT/IPTV en Jellyfin, Emby o Plex.", w: "https://github.com" },
              { n: "NextPVR", u: "http://" + baseHost + ":8866", i: CDN + "nextpvr.png", d: "Grabador de TV digital con reproductor web integrado y programación de emisiones.", w: "https://nextpvr.com" }
            ]}
          ]},
          { cat: "🎵 2. Audio, Música y Podcasts", subs: [
            { name: "Streaming Musical Hi-Fi", apps: [
              { n: "Navidrome", u: "http://" + baseHost + ":4533", i: CDN + "navidrome.png", d: "Servidor musical ultraligero para escuchar toda tu colección MP3/FLAC en tu TV.", w: "https://navidrome.org" },
              { n: "Swing Music", u: "http://" + baseHost + ":1970", i: CDN + "airsonic.png", d: "Reproductor de audio moderno con carátulas grandes y letras sincronizadas en pantalla.", w: "https://vercel.app" }
            ]},
            { name: "Audiolibros, Podcasts y Radio", apps: [
              { n: "Audiobookshelf", u: "http://" + baseHost + ":13378", i: CDN + "audiobookshelf.png", d: "Gestor de audiolibros y podcasts con guardado automático de la posición de lectura.", w: "https://audiobookshelf.org" },
              { n: "AzuraCast", u: "http://" + baseHost + ":8080", i: CDN + "azuracast.png", d: "Suite completa para emitir tus propias radios web y música en la red local.", w: "https://azuracast.com" }
            ]}
          ]},
          { cat: "🖼️ 3. Fotos y Recuerdos Familiares", subs: [
            { name: "Galerías y Diapositivas 4K", apps: [
              { n: "Immich", u: "http://" + baseHost + ":2283", i: CDN + "immich.png", d: "Gestor de fotos y vídeos de alto rendimiento ideal para diapositivas 4K en la TV.", w: "https://immich.app" },
              { n: "PhotoPrism", u: "http://" + baseHost + ":2342", i: CDN + "photoprism.png", d: "Galería inteligente organizada por lugares, fechas y rostros a pantalla completa.", w: "https://photoprism.app" }
            ]}
          ]},'''

es_part2 = r'''
          { cat: "🏠 4. Hogar Conectado y Seguridad", subs: [
            { name: "Domótica y Paneles de Control", apps: [
              { n: "Home Assistant", u: "http://" + baseHost + ":8123", i: CDN + "home-assistant.png", d: "Controla luces, persianas, climatización y sensores desde un panel en tu TV.", w: "https://home-assistant.io" }
            ]},
            { name: "Videovigilancia y Cámaras IP", apps: [
              { n: "Frigate NVR", u: "http://" + baseHost + ":5000", i: CDN + "frigate.png", d: "Grabador NVR con detección por IA y vista en directo ultrarrápida de tus cámaras.", w: "https://frigate.video" },
              { n: "go2rtc", u: "http://" + baseHost + ":1984", i: CDN + "motioneye.png", d: "Pasarela de vídeo WebRTC de latencia casi nula para ver una cámara en 1 segundo.", w: "https://github.com" }
            ]}
          ]},
          { cat: "🖥️ 5. Portales de Inicio y Utilidades TV", subs: [
            { name: "Lanzadores y Dashboards", apps: [
              { n: "Homarr", u: "http://" + baseHost + ":7575", i: CDN + "homarr.png", d: "Portal visual que agrupa todos tus servicios Unraid en grandes mosaicos para TV.", w: "https://homarr.dev" },
              { n: "Homepage", u: "http://" + baseHost + ":3000", i: CDN + "homepage.png", d: "Panel limpio con el clima, el estado de tu servidor Unraid y accesos directos.", w: "https://gethomepage.dev" }
            ]},
            { name: "Juegos y Retro Gaming Web", apps: [
              { n: "EmulatorJS", u: "http://" + baseHost + ":3001", i: CDN + "retroarch.png", d: "Consola retro en el navegador de la TV compatible con mandos Bluetooth.", w: "https://emulatorjs.org" }
            ]}
          ]}
        ]
      };
      window.renderPresetsCatalog();'''

if "window.PRESETS_I18N.es =" not in h:
    h = h.replace("      window.renderPresetsCatalog();", es_part1 + es_part2, 1)
    open(p, "w", encoding="utf-8").write(h)
    print("OK Espagnol (es) ajouté pour le Catalogue")
