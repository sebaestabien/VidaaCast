p = "/mnt/user/appdata/vidaacast/core/dashboard.html"
h = open(p, encoding="utf-8").read()

de_part1 = r'''      window.PRESETS_I18N.de = {
        heading: "💡 Kompatible Docker-App-Ideen (1 Klick zum Ausfüllen)",
        siteBtn: "🌐 Webseite ↗",
        prefilled: "✨ Ausgefüllt (Testen klicken)",
        cats: [
          { cat: "🎬 1. Multimedia & Video", subs: [
            { name: "Filme, Serien & Eigene Videos", apps: [
              { n: "Emby", u: "http://" + baseHost + ":8096", i: CDN + "emby.png", d: "Flüssiger Medienserver zum Streamen deiner Filme, Serien und eigenen Videos auf dem TV.", w: "https://emby.media" },
              { n: "Plex", u: "http://" + baseHost + ":32400/web", i: CDN + "plex.png", d: "Persönliche Streaming-Plattform mit automatischen Covern, Profilen und Direktwiedergabe.", w: "https://plex.tv" },
              { n: "TubeArchivist", u: "http://" + baseHost + ":8000", i: CDN + "tubearchivist.png", d: "Archiviert deine Lieblings-YouTube-Kanäle und Videos werbefrei lokal auf Unraid.", w: "https://tubearchivist.com" }
            ]},
            { name: "Live-TV, IPTV & Rekorder (DVR)", apps: [
              { n: "Threadfin", u: "http://" + baseHost + ":34400", i: CDN + "tvheadend.png", d: "M3U-Proxy und EPG-Programmführer für Live-TV/IPTV in Jellyfin, Emby oder Plex.", w: "https://github.com" },
              { n: "NextPVR", u: "http://" + baseHost + ":8866", i: CDN + "nextpvr.png", d: "Digitaler TV-Rekorder mit integriertem Web-Player und Aufnahmeplanung.", w: "https://nextpvr.com" }
            ]}
          ]},
          { cat: "🎵 2. Audio, Musik & Podcasts", subs: [
            { name: "Hi-Fi Musik-Streaming", apps: [
              { n: "Navidrome", u: "http://" + baseHost + ":4533", i: CDN + "navidrome.png", d: "Ultraleichter Musikserver für deine gesamte MP3/FLAC-Sammlung auf dem Fernseher.", w: "https://navidrome.org" },
              { n: "Swing Music", u: "http://" + baseHost + ":1970", i: CDN + "airsonic.png", d: "Moderner Audio-Player mit großen Albumcovern und synchronisierten Songtexten.", w: "https://vercel.app" }
            ]},
            { name: "Hörbücher, Podcasts & Radio", apps: [
              { n: "Audiobookshelf", u: "http://" + baseHost + ":13378", i: CDN + "audiobookshelf.png", d: "Hörbuch- und Podcast-Manager mit automatischer Speicherung der Wiedergabeposition.", w: "https://audiobookshelf.org" },
              { n: "AzuraCast", u: "http://" + baseHost + ":8080", i: CDN + "azuracast.png", d: "Komplettpaket für eigene Webradios und Musik-Streams im lokalen Netzwerk.", w: "https://azuracast.com" }
            ]}
          ]},
          { cat: "🖼️ 3. Fotos & Familienerinnerungen", subs: [
            { name: "4K-Galerien & Diashows", apps: [
              { n: "Immich", u: "http://" + baseHost + ":2283", i: CDN + "immich.png", d: "Leistungsstarker Foto-/Videomanager ideal für 4K-Diashows auf dem Fernseher.", w: "https://immich.app" },
              { n: "PhotoPrism", u: "http://" + baseHost + ":2342", i: CDN + "photoprism.png", d: "Intelligente Fotogalerie sortiert nach Orten, Daten und Gesichtern im Vollbildmodus.", w: "https://photoprism.app" }
            ]}
          ]},'''

de_part2 = r'''
          { cat: "🏠 4. Smart Home & Sicherheit", subs: [
            { name: "Hausautomation & Dashboards", apps: [
              { n: "Home Assistant", u: "http://" + baseHost + ":8123", i: CDN + "home-assistant.png", d: "Steuere Licht, Rollläden, Heizung und Sensoren über ein TV-Dashboard.", w: "https://home-assistant.io" }
            ]},
            { name: "Videoüberwachung & IP-Kameras", apps: [
              { n: "Frigate NVR", u: "http://" + baseHost + ":5000", i: CDN + "frigate.png", d: "NVR-Rekorder mit KI-Erkennung und ultraschneller Live-Ansicht deiner Kameras.", w: "https://frigate.video" },
              { n: "go2rtc", u: "http://" + baseHost + ":1984", i: CDN + "motioneye.png", d: "WebRTC-Video-Gateway ohne Verzögerung für Kamera-Livebilder in 1 Sekunde.", w: "https://github.com" }
            ]}
          ]},
          { cat: "🖥️ 5. Startportale & TV-Dienstprogramme", subs: [
            { name: "Launcher & Dashboards", apps: [
              { n: "Homarr", u: "http://" + baseHost + ":7575", i: CDN + "homarr.png", d: "Visuelles Startportal für alle Unraid-Dienste in großen TV-freundlichen Kacheln.", w: "https://homarr.dev" },
              { n: "Homepage", u: "http://" + baseHost + ":3000", i: CDN + "homepage.png", d: "Aufgeräumtes Dashboard mit Wetter, Unraid-Serverstatus und Schnellzugriffen.", w: "https://gethomepage.dev" }
            ]},
            { name: "Web-Retro-Gaming", apps: [
              { n: "EmulatorJS", u: "http://" + baseHost + ":3001", i: CDN + "retroarch.png", d: "Retro-Konsole im TV-Browser mit Unterstützung für Bluetooth-Controller.", w: "https://emulatorjs.org" }
            ]}
          ]}
        ]
      };
      window.renderPresetsCatalog();'''

if "window.PRESETS_I18N.de =" not in h:
    h = h.replace("      window.renderPresetsCatalog();", de_part1 + de_part2, 1)
    open(p, "w", encoding="utf-8").write(h)
    print("OK Allemand (de) ajouté pour le Catalogue")
