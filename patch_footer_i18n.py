p = "/mnt/user/appdata/vidaacast/core/dashboard.html"
h = open(p, encoding="utf-8").read()

# 1. Correction du fond blanc du badge Support (.coffee) en mode sombre
coffee_css = '''    html[data-theme="dark"] .coffee { background: #1e222d !important; color: #f3f4f6 !important; border-color: rgba(255,255,255,0.18) !important; }
    html[data-theme="dark"] .coffee:hover { border-color: var(--accent) !important; }
    html[data-theme="dark"] .coffee-mark { background: var(--accent) !important; color: var(--accent-fg) !important; }
    html[data-theme="dark"] .coffee small { color: #9ca3af !important; }
  </style>'''
if "html[data-theme=\"dark\"] .coffee" not in h:
    h = h.replace("  </style>", coffee_css, 1)

# 2. Traduction de "A little help", "Connection activity", FAQ et pied de page
footer_js = '''      const uDict = {
        fr: {
          helpTitle: "Un peu d'aide", actTitle: "Activit\u00e9 de connexion", ready: "Pr\u00eat", readyLog: "Pr\u00eat quand vous l'\u00eates.",
          fBrand: "Un petit outil. Beaucoup de c\u0153ur.", fSub: "Cr\u00e9\u00e9 par Sidee, adapt\u00e9 pour votre serveur Unraid.",
          suppTitle: "Soutenir Sidee", suppSub: "Garder le projet gratuit \u00b7 Ko-fi",
          faq: [
            ["Premi\u00e8re connexion ?", "Cliquez sur Rechercher TV, puis Demander un code. Saisissez le PIN \u00e0 4 chiffres affich\u00e9 sur votre TV et cliquez sur Confirmer le code."],
            ["TV introuvable ?", "Gardez la TV allum\u00e9e sur le m\u00eame r\u00e9seau local (\u00e9vitez le Wi-Fi invit\u00e9). Red\u00e9marrez la TV ou saisissez son IP manuellement."],
            ["Connexion refus\u00e9e ?", "Si la TV vient de s'allumer, attendez une minute puis r\u00e9essayez l'appairage."],
            ["Code PIN ou session expir\u00e9e ?", "Cliquez \u00e0 nouveau sur Demander un code et validez le nouveau PIN affich\u00e9 sur la TV."],
            ["La tuile n'appara\u00eet pas ?", "V\u00e9rifiez la ligne des favoris sur l'\u00e9cran d'accueil ou red\u00e9marrez la TV."],
            ["Supprimer une application ?", "Utilisez l'onglet \u00ab G\u00e9rer mes tuiles \u00bb ci-dessus ou le menu de la tuile directement sur votre TV."]
          ]
        },
        en: {
          helpTitle: "A little help", actTitle: "Connection activity", ready: "Ready", readyLog: "Ready when you are.",
          fBrand: "Small tool. A lot of heart.", fSub: "Made by Sidee, after months of trying and nearly giving up.",
          suppTitle: "Support Sidee", suppSub: "Keep it free \u00b7 Ko-fi",
          faq: [
            ["First time connecting?", "Click Find TV, then Request code. Enter the 4-digit PIN displayed on your TV and click Confirm code."],
            ["Can't find your TV?", "Keep the TV on and connect both devices to the same network. Guest Wi-Fi can prevent them from seeing each other."],
            ["The connection was refused?", "If the TV just turned on, give it a minute, then try pairing again."],
            ["Your PIN or saved connection expired?", "Click Request code again, enter the new PIN shown on your TV, and click Confirm code."],
            ["The tile hasn't appeared?", "Check the favorites row in your launcher. You may need to restart the TV."],
            ["Want to remove an app?", "Use the Manage Tiles tab above or open the tile's menu in the TV launcher and choose Remove."]
          ]
        },
        es: {
          helpTitle: "Un poco de ayuda", actTitle: "Actividad de conexi\u00f3n", ready: "Listo", readyLog: "Listo cuando t\u00fa lo est\u00e9s.",
          fBrand: "Peque\u00f1a herramienta. Mucho coraz\u00f3n.", fSub: "Creado por Sidee.",
          suppTitle: "Apoyar a Sidee", suppSub: "Mantenerlo gratis \u00b7 Ko-fi",
          faq: [
            ["\u00bfPrimera conexi\u00f3n?", "Pulsa Buscar TV y luego Solicitar c\u00f3digo. Introduce el PIN de 4 d\u00edgitos de tu TV y pulsa Confirmar c\u00f3digo."],
            ["\u00bfNo encuentras tu TV?", "Mant\u00e9n la TV encendida en la misma red local. Evita el Wi-Fi de invitados."],
            ["\u00bfConexi\u00f3n rechazada?", "Si acabas de encender la TV, espera un minuto e int\u00e9ntalo de nuevo."],
            ["\u00bfPIN o sesi\u00f3n caducada?", "Pulsa Solicitar c\u00f3digo de nuevo e introduce el nuevo PIN."],
            ["\u00bfNo aparece el mosaico?", "Revisa la fila de favoritos en tu TV o rein\u00edciala."],
            ["\u00bfEliminar una app?", "Usa la pesta\u00f1a Gestionar mosaicos o el men\u00fa de la app en tu TV."]
          ]
        },
        de: {
          helpTitle: "Etwas Hilfe", actTitle: "Verbindungsaktivit\u00e4t", ready: "Bereit", readyLog: "Bereit, wenn du es bist.",
          fBrand: "Kleines Tool. Viel Herz.", fSub: "Entwickelt von Sidee.",
          suppTitle: "Sidee unterst\u00fctzen", suppSub: "Kostenlos halten \u00b7 Ko-fi",
          faq: [
            ["Erste Verbindung?", "Klicke auf TV suchen und dann auf Code anfordern. Gib die 4-stellige PIN vom TV ein und best\u00e4tige."],
            ["TV nicht gefunden?", "Schalte den TV im selben Heimnetzwerk ein (kein Gast-WLAN)."],
            ["Verbindung abgelehnt?", "Wenn der TV gerade eingeschaltet wurde, warte eine Minute und versuche es erneut."],
            ["PIN oder Sitzung abgelaufen?", "Klicke erneut auf Code anfordern und gib die neue PIN ein."],
            ["Kachel erscheint nicht?", "Pr\u00fcfe die Favoritenleiste auf deinem TV oder starte ihn neu."],
            ["App entfernen?", "Nutze den Tab Kacheln verwalten oben oder das Kachel-Men\u00fc auf dem TV."]
          ]
        },
        it: {
          helpTitle: "Un piccolo aiuto", actTitle: "Attivit\u00e0 di connessione", ready: "Pronto", readyLog: "Pronto quando vuoi.",
          fBrand: "Piccolo strumento. Grande cuore.", fSub: "Creato da Sidee.",
          suppTitle: "Supporta Sidee", suppSub: "Mantienilo gratuito \u00b7 Ko-fi",
          faq: [
            ["Prima connessione?", "Clicca su Trova TV e poi su Richiedi codice. Inserisci il PIN a 4 cifre sullo schermo TV e conferma."],
            ["TV non trovata?", "Tieni la TV accesa sulla stessa rete domestica (evita il Wi-Fi ospiti)."],
            ["Connessione rifiutata?", "Se la TV si \u00e8 appena accesa, attendi un minuto e riprova."],
            ["PIN o sessione scaduta?", "Clicca di nuovo su Richiedi codice e inserisci il nuovo PIN."],
            ["Il riquadro non appare?", "Controlla i preferiti sulla schermata Home della TV o riavviala."],
            ["Rimuovere un'app?", "Usa la scheda Gestisci riquadri qui sopra o il menu dell'app sulla TV."]
          ]
        }
      };
      const u = uDict[window.currentLang] || uDict.fr;
      const helpSum = document.querySelector(".utilities details:first-child summary");
      if (helpSum) {
        for (const n of helpSum.childNodes) { if (n.nodeType === 3 && n.textContent.trim()) n.textContent = u.helpTitle; }
      }
      const actSum = document.querySelector("#activity summary");
      if (actSum) {
        for (const n of actSum.childNodes) { if (n.nodeType === 3 && n.textContent.trim()) n.textContent = u.actTitle; }
      }
      const actCnt = document.getElementById("activityCount");
      if (actCnt && (actCnt.textContent === "Ready" || actCnt.textContent === "Pr\u00eat" || actCnt.textContent === "Listo" || actCnt.textContent === "Bereit" || actCnt.textContent === "Pronto")) actCnt.textContent = u.ready;
      const firstLog = document.querySelector("#log .log-line");
      if (firstLog && firstLog.textContent.includes("Ready when you are")) firstLog.textContent = u.readyLog;
      const helpBox = document.querySelector(".help-content");
      if (helpBox && u.faq) {
        helpBox.innerHTML = u.faq.map(item => "<p><b>" + item + "</b> " + item + "</p>").join("");
      }
      sT(".footer-brand", u.fBrand);
      const fP = document.querySelector("footer p:not(.footer-brand)"); if (fP) fP.textContent = u.fSub;
      sT(".coffee-copy strong", u.suppTitle);
      sT(".coffee-copy small", u.suppSub);
      const hEl = document.getElementById("tabsLockHintText");'''

if "const uDict =" not in h:
    h = h.replace('const hEl = document.getElementById("tabsLockHintText");', footer_js, 1)

open(p, "w", encoding="utf-8").write(h)
print("OK Bas de page et badge Support mis à jour")
