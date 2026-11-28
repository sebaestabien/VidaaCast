p = "/mnt/user/appdata/vidaacast/core/dashboard.html"
h = open(p, encoding="utf-8").read()

guide_it_assign = """      GUIDE_DATA.it = {
        tab: "📖 Guida",
        title: "📖 Guida completa e Domande frequenti",
        cards: [
          { t: "1. Connessione alla TV Hisense (VIDAA)", b: "In modalità rete Docker Bridge (consigliata), <b>Cerca TV</b> è bloccato. Clicca su <b>TV non trovata? Verifica indirizzo IP</b>, inserisci l'IP locale della TV (es. <code>192.168.1.50</code>) e clicca su <b>Verifica IP</b>. Poi clicca su <b>Richiedi codice</b> e inserisci il PIN a 4 cifre mostrato sullo schermo della TV." },
          { t: "2. Utilizzo dallo smartphone", b: "Scansiona il <b>codice QR</b> in alto con la fotocamera del telefono (sulla stessa rete Wi-Fi) per aprire Sidee con la chiave di accesso già inclusa e inserire il PIN davanti alla TV." },
          { t: "3. Catalogo ufficiale e App web personalizzate", b: "Una volta abbinata la TV, si sbloccano le schede:<br>• <b>Catalogo ufficiale:</b> Installa Nuvio, Stremio (versione completa VIDAA TV) o Jellyfin in un clic.<br>• <b>App personalizzata:</b> Aggiungi qualsiasi app web tramite URL. Per server self-hosted (Plex, Emby, Home Assistant…), usa sempre l'<b>indirizzo IP locale</b> del server (mai <code>localhost</code>) e un'icona diretta in <b>HTTPS</b> (<code>.png</code> / <code>.jpg</code>). Usa <b>🔍 Testa</b> prima di installare." },
          { t: "4. Preferiti persistenti e Gestione riquadri", b: "• <b>⭐ Salva nei preferiti:</b> Salva le tue app personalizzate sul server Unraid per reinstallarle in 1 clic da qualsiasi dispositivo.<br>• <b>Gestisci riquadri:</b> Elenca le app installate sulla TV per avviarle o rimuoverle da remoto." },
          { t: "5. Modalità rete Docker: Bridge vs Host", b: "Per impostazione predefinita, il container usa la rete isolata <b>Bridge (sidee_net)</b>, richiedendo l'inserimento manuale dell'IP della TV. Passando alla modalità <b>Host</b> in Unraid e rimuovendo <code>patch_disable_find.py</code> si riattiva la ricerca automatica." },
          { t: "6. Risoluzione problemi e Domande frequenti", b: "• <b>TV non trovata?</b> Tieni la TV accesa sulla stessa rete locale (evita il Wi-Fi ospite).<br>• <b>Connessione rifiutata?</b> Se la TV è appena stata accesa, attendi un minuto e riprova.<br>• <b>PIN o sessione scaduti?</b> Clicca di nuovo su <b>Richiedi codice</b> e conferma il nuovo PIN.<br>• <b>Il riquadro non appare?</b> Controlla la riga dei preferiti nella schermata home o riavvia la TV.<br>• <b>Posso chiudere Sidee?</b> Una volta installate, le app si avviano direttamente dalla TV (i server self-hosted richiedono che Unraid resti acceso)." },
          { t: "7. Televisori compatibili con Sidee", b: "• <b>Sistema richiesto:</b> Smart TV con <b>VIDAA Smart OS</b> (in particolare <b>VIDAA U6, U7, U8 e U9+</b>) con abbinamento PIN di rete e riquadri web HTML5.<br>• <b>Serie Hisense compatibili (2022 – 2026):</b> Mini-LED, QLED, OLED e Laser TV con VIDAA — inclusi <b>U7S Pro, U7Q / U7Q Pro, U8Q, UR8S, UR9S, E7 Pro / E7Q Pro, E8S, U7SE, A7S, A85Q, CanvasTV S7, DécoTV S5</b> e serie precedenti U6/U7/U8/A6/A7.<br>• <b>Altri marchi VIDAA:</b> Modelli selezionati di <b>Toshiba</b> (Europa), <b>Loewe / We. by Loewe</b>, <b>Schneider</b>, <b>Nordmende</b>, <b>Element</b> e <b>Akai</b>.<br>• <b>Non compatibili:</b> TV con <b>Google TV</b>, <b>Android TV</b>, <b>Fire TV</b> o <b>Roku TV</b>." }
        ]
      };
      renderGuide();"""

about_it_assign = """      ABOUT_DATA.it = {
        tab: "ℹ️ Info",
        title: "ℹ️ Informazioni su Sidee e l'Edizione Unraid di Sebee",
        cards: [
          { t: "💙 Il progetto originale: Sidee (Empi9245 — Licenza MIT)", b: "<b>Sidee</b> è un software open-source creato da <b>Empi9245</b> e dai collaboratori Sidee con una filosofia chiara: <i>«La tua TV, la tua libertà»</i>.<br>• <b>Controllo 100 % locale:</b> Rilevamento sulla rete locale, abbinamento sicuro tramite PIN e dialogo diretto MQTT/TLS con i televisori <b>Hisense / VIDAA OS</b> senza dipendenza dal cloud.<br>• <b>Installazione semplice:</b> Permette di aggiungere riquadri di app web HTML5 direttamente sulla schermata home della TV." },
          { t: "🚀 Novità di questa Edizione Unraid — Sviluppata da Sebee", b: "Basata sul cuore open-source di <b>Sidee</b> (licenza MIT), questa edizione è stata adattata e arricchita da <b>Sebee</b> come soluzione completa per server <b>Unraid</b>:<br>• <b>Container Docker nativo Unraid:</b> Rete isolata (<code>sidee_net</code>), variabili <code>SIDEE_KEY</code> e <code>SIDEE_HOST</code>, codice QR locale e script automatici di aggiornamento e ripristino.<br>• <b>Modalità Scura permanente e Temi:</b> Interfaccia scura riposante con <b>4 temi colore dinamici</b>, intestazione sfumata e registro attività armonizzato.<br>• <b>Traduzione multilingue completa:</b> Interfaccia tradotta in <b>5 lingue</b> (Francese, Inglese, Spagnolo, Tedesco, Italiano).<br>• <b>App personalizzate e Preferiti:</b> Salvataggio persistente sul server, test URL in tempo reale (<code>🔍 Testa</code>) e anteprima istantanea delle icone HTTPS.<br>• <b>Gestione completa dei riquadri:</b> Elenco delle app installate sulla TV con avvio e rimozione da remoto.<br>• <b>Telecomando Virtuale VIDAA:</b> Controllo completo della TV (frecce direzionali, volume, canali, controlli multimediali e tastierino numerico 0–9) da PC o smartphone.<br>• <b>Guida interattiva integrata:</b> Documentazione completa, risoluzione problemi ed elenco dei televisori compatibili." },
          { t: "📜 Licenza e Attribuzione", b: "Questa edizione rispetta integralmente i termini della <b>licenza MIT</b> originale (<i>Copyright © 2026 Sidee contributors</i>). Il credito del progetto originale e il link ufficiale di supporto dell'autore restano preservati nel piè di pagina." }
        ]
      };
      renderAbout();"""

if "GUIDE_DATA.it =" not in h:
    h = h.replace("      renderGuide();", guide_it_assign, 1)
if "ABOUT_DATA.it =" not in h:
    h = h.replace("      renderAbout();", about_it_assign, 1)

open(p, "w", encoding="utf-8").write(h)
print("OK Langue Italienne (it) ajoutée pour Guide et À propos")
