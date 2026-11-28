p = "/mnt/user/appdata/vidaacast/core/dashboard.html"
h = open(p, encoding="utf-8").read()

guide_de_assign = """      GUIDE_DATA.de = {
        tab: "📖 Anleitung",
        title: "📖 Vollständige Anleitung & FAQ",
        cards: [
          { t: "1. Verbindung mit deinem Hisense-TV (VIDAA)", b: "Im Docker-Bridge-Modus (empfohlen) ist <b>TV suchen</b> gesperrt. Klicke auf <b>TV nicht gefunden? IP-Adresse prüfen</b>, gib die lokale IP deines TVs ein (z. B. <code>192.168.1.50</code>) und klicke auf <b>TV-IP prüfen</b>. Klicke dann auf <b>Code anfordern</b> und gib die 4-stellige PIN vom TV-Bildschirm ein." },
          { t: "2. Nutzung mit dem Smartphone", b: "Scanne den <b>QR-Code</b> oben auf der Seite mit deiner Smartphone-Kamera (im selben WLAN), um Sidee inklusive Zugriffsschlüssel zu öffnen und die PIN direkt vor dem Fernseher einzugeben." },
          { t: "3. Offizieller Katalog & Eigene Web-Apps", b: "Nach der Kopplung werden die Aktions-Tabs freigeschaltet:<br>• <b>Offizieller Katalog:</b> Installiere Nuvio, Stremio (Vollversion für VIDAA TV) oder Jellyfin mit einem Klick.<br>• <b>Eigene App:</b> Füge beliebige Web-Apps per URL hinzu. Verwende für selbst gehostete Server (Plex, Emby, Home Assistant…) immer die <b>lokale IP-Adresse</b> (niemals <code>localhost</code>) und ein direktes <b>HTTPS</b>-Symbol (<code>.png</code> / <code>.jpg</code>). Nutze vorher <b>🔍 Testen</b>." },
          { t: "4. Dauerhafte Favoriten & Kachel-Verwaltung", b: "• <b>⭐ Als Favorit speichern:</b> Speichert eigene Apps auf deinem Unraid-Server zur 1-Klick-Installation von jedem Gerät.<br>• <b>Kacheln verwalten:</b> Zeigt installierte TV-Kacheln zum Starten oder Entfernen aus der Ferne an." },
          { t: "5. Docker-Netzwerkmodus: Bridge vs. Host", b: "Standardmäßig läuft der Container im isolierten <b>Bridge-Modus (sidee_net)</b>, was die manuelle Eingabe der TV-IP erfordert. Durch Wechsel in den <b>Host-Modus</b> in Unraid und Entfernen von <code>patch_disable_find.py</code> wird die automatische TV-Suche wieder aktiviert." },
          { t: "6. Fehlerbehebung & Häufige Fragen", b: "• <b>TV nicht gefunden?</b> Lasse den TV im selben Heimnetzwerk eingeschaltet (kein Gast-WLAN).<br>• <b>Verbindung abgelehnt?</b> Warte nach dem Einschalten des TVs eine Minute und versuche es erneut.<br>• <b>PIN oder Sitzung abgelaufen?</b> Klicke erneut auf <b>Code anfordern</b> und bestätige die neue PIN.<br>• <b>Kachel erscheint nicht?</b> Prüfe die Favoritenleiste auf dem TV-Startbildschirm oder starte den TV neu.<br>• <b>Kann ich Sidee schließen?</b> Nach der Installation starten Apps direkt auf dem TV (selbst gehostete Apps benötigen weiterhin den laufenden Unraid-Server)." },
          { t: "7. Kompatible Fernseher", b: "• <b>Erforderliches System:</b> Smart-TVs mit <b>VIDAA Smart OS</b> (insbesondere <b>VIDAA U6, U7, U8 und U9+</b>) mit Netzwerk-PIN-Kopplung und HTML5-Webkacheln.<br>• <b>Kompatible Hisense-Reihen (2022 – 2026):</b> Mini-LED-, QLED-, OLED- und Laser-TVs mit VIDAA — darunter <b>U7S Pro, U7Q / U7Q Pro, U8Q, UR8S, UR9S, E7 Pro / E7Q Pro, E8S, U7SE, A7S, A85Q, CanvasTV S7, DécoTV S5</b> sowie frühere U6/U7/U8/A6/A7-Modelle.<br>• <b>Weitere VIDAA-Marken:</b> Ausgewählte Modelle von <b>Toshiba</b> (Europa), <b>Loewe / We. by Loewe</b>, <b>Schneider</b>, <b>Nordmende</b>, <b>Element</b> und <b>Akai</b>.<br>• <b>Nicht kompatibel:</b> TVs mit <b>Google TV</b>, <b>Android TV</b>, <b>Fire TV</b> oder <b>Roku TV</b>." }
        ]
      };
      renderGuide();"""

about_de_assign = """      ABOUT_DATA.de = {
        tab: "ℹ️ Über",
        title: "ℹ️ Über Sidee & die Unraid-Edition von Sebee",
        cards: [
          { t: "💙 Das Originalprojekt: Sidee (Empi9245 — MIT-Lizenz)", b: "<b>Sidee</b> ist eine Open-Source-Software von <b>Empi9245</b> und den Sidee-Mitwirkenden mit einem klaren Leitmotiv: <i>„Dein Fernseher, deine Freiheit.“</i><br>• <b>100 % lokale Steuerung:</b> Lokale Netzwerkerkennung, sichere PIN-Kopplung und direkte MQTT/TLS-Kommunikation mit <b>Hisense / VIDAA OS</b>-Fernsehern ohne Cloud-Abhängigkeit.<br>• <b>Einfache Installation:</b> Fügt HTML5-Web-App-Kacheln direkt auf dem TV-Startbildschirm hinzu." },
          { t: "🚀 Erweiterungen dieser Unraid-Edition — Entwickelt von Sebee", b: "Aufbauend auf dem Open-Source-Kern von <b>Sidee</b> (MIT-Lizenz) wurde diese Edition von <b>Sebee</b> speziell für <b>Unraid</b>-Server entwickelt und erweitert:<br>• <b>Nativer Unraid-Docker-Container:</b> Isoliertes Bridge-Netzwerk (<code>sidee_net</code>), <code>SIDEE_KEY</code>- und <code>SIDEE_HOST</code>-Variablen, lokaler QR-Code sowie 1-Klick-Update- und Wiederherstellungsskripte.<br>• <b>Dauerhafter Dunkelmodus & Designs:</b> Augenfreundliche dunkle Oberfläche mit <b>4 dynamischen Farbthemen</b>, Farbverlauf im Header und abgestimmtem Aktivitätsprotokoll.<br>• <b>Vollständige Mehrsprachigkeit:</b> Übersetzt in <b>5 Sprachen</b> (Französisch, Englisch, Spanisch, Deutsch, Italienisch).<br>• <b>Eigene Apps & Favoriten:</b> Serverseitig gespeicherte Favoriten, Live-URL-Prüfung (<code>🔍 Testen</code>) und sofortige HTTPS-Symbolvorschau.<br>• <b>Vollständige Kachel-Verwaltung:</b> Installierte TV-Kacheln aus der Ferne starten oder entfernen.<br>• <b>Virtuelle VIDAA-Fernbedienung:</b> Vollständige TV-Steuerung (Steuerkreuz, Lautstärke, Kanäle, Medien und Ziffernblock 0–9) von PC oder Smartphone.<br>• <b>Integrierte interaktive Anleitung:</b> Vollständige Dokumentation, Fehlerbehebung und Liste kompatibler TVs." },
          { t: "📜 Lizenz & Urheberrecht", b: "Diese Edition hält sich vollständig an die ursprüngliche <b>MIT-Lizenz</b> (<i>Copyright © 2026 Sidee contributors</i>). Der Hinweis auf das Originalprojekt sowie der offizielle Unterstützungs-Link des Autors bleiben in der Fußzeile erhalten." }
        ]
      };
      renderAbout();"""

if "GUIDE_DATA.de =" not in h:
    h = h.replace("      renderGuide();", guide_de_assign, 1)
if "ABOUT_DATA.de =" not in h:
    h = h.replace("      renderAbout();", about_de_assign, 1)

open(p, "w", encoding="utf-8").write(h)
print("OK Langue Allemande (de) ajoutée pour Guide et À propos")
