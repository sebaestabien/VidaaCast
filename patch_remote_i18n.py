p = "/mnt/user/appdata/vidaacast/core/dashboard.html"
h = open(p, encoding="utf-8").read()

remote_i18n_js = r'''  <script>
    (function() {
      const REMOTE_I18N = {
        fr: {
          tab: "Télécommande",
          title: "Télécommande Virtuelle VIDAA",
          ready: "Prêt à piloter votre TV",
          keys: {
            "KEY_POWER": "Veille / Marche",
            "KEY_SOURCE": "Sources HDMI",
            "KEY_MENU": "Menu TV",
            "KEY_HOME": "Accueil VIDAA",
            "KEY_RETURNS": "Retour",
            "KEY_EXIT": "Quitter",
            "KEY_PRECH": "↩️ Ch.",
            "KEY_SUBTITLE": "💬 Sub",
            "KEY_MUTE": "Muet",
            "KEY_INFO": "Infos programme",
            "KEY_BACK": "Rembobiner",
            "KEY_PLAY": "Lecture",
            "KEY_PAUSE": "Pause",
            "KEY_STOP": "Stop",
            "KEY_FORWARDS": "Avancer"
          },
          textLabels: {
            "KEY_SOURCE": "📥 Source",
            "KEY_MENU": "☰ Menu",
            "KEY_HOME": "🏠 Accueil",
            "KEY_RETURNS": "↩️ Retour",
            "KEY_EXIT": "✖ Quitter",
            "KEY_PRECH": "↩️ Ch.",
            "KEY_SUBTITLE": "💬 Sub"
          },
          swatches: {
            auto: "Auto (Thème général)",
            amber: "Ambre Or",
            blue: "Bleu Électrique",
            green: "Émeraude",
            violet: "Violet Néon",
            crimson: "Rouge Rubis",
            silver: "Titane Argent"
          }
        },
        en: {
          tab: "Remote",
          title: "VIDAA Virtual Remote",
          ready: "Ready to control your TV",
          keys: {
            "KEY_POWER": "Power / Standby",
            "KEY_SOURCE": "HDMI Inputs",
            "KEY_MENU": "TV Menu",
            "KEY_HOME": "VIDAA Home",
            "KEY_RETURNS": "Back",
            "KEY_EXIT": "Exit",
            "KEY_PRECH": "Previous Channel",
            "KEY_SUBTITLE": "Subtitles",
            "KEY_MUTE": "Mute",
            "KEY_INFO": "Program Info",
            "KEY_BACK": "Rewind",
            "KEY_PLAY": "Play",
            "KEY_PAUSE": "Pause",
            "KEY_STOP": "Stop",
            "KEY_FORWARDS": "Fast Forward"
          },
          textLabels: {
            "KEY_SOURCE": "📥 Input",
            "KEY_MENU": "☰ Menu",
            "KEY_HOME": "🏠 Home",
            "KEY_RETURNS": "↩️ Back",
            "KEY_EXIT": "✖ Exit",
            "KEY_PRECH": "↩️ Prev",
            "KEY_SUBTITLE": "💬 Sub"
          },
          swatches: {
            auto: "Auto (Global Theme)",
            amber: "Amber Gold",
            blue: "Electric Blue",
            green: "Emerald",
            violet: "Neon Violet",
            crimson: "Ruby Crimson",
            silver: "Titanium Silver"
          }
        },
        es: {
          tab: "Mando",
          title: "Mando Virtual VIDAA",
          ready: "Listo para controlar tu TV",
          keys: {
            "KEY_POWER": "Encendido / Espera",
            "KEY_SOURCE": "Entradas HDMI",
            "KEY_MENU": "Menú TV",
            "KEY_HOME": "Inicio VIDAA",
            "KEY_RETURNS": "Volver",
            "KEY_EXIT": "Salir",
            "KEY_PRECH": "Canal anterior",
            "KEY_SUBTITLE": "Subtítulos",
            "KEY_MUTE": "Silencio",
            "KEY_INFO": "Info del programa",
            "KEY_BACK": "Rebobinar",
            "KEY_PLAY": "Reproducir",
            "KEY_PAUSE": "Pausa",
            "KEY_STOP": "Detener",
            "KEY_FORWARDS": "Avanzar"
          },
          textLabels: {
            "KEY_SOURCE": "📥 Fuente",
            "KEY_MENU": "☰ Menú",
            "KEY_HOME": "🏠 Inicio",
            "KEY_RETURNS": "↩️ Volver",
            "KEY_EXIT": "✖ Salir",
            "KEY_PRECH": "↩️ Ant.",
            "KEY_SUBTITLE": "💬 Sub"
          },
          swatches: {
            auto: "Auto (Tema general)",
            amber: "Ámbar Oro",
            blue: "Azul Eléctrico",
            green: "Esmeralda",
            violet: "Violeta Neón",
            crimson: "Rojo Rubí",
            silver: "Titanio Plata"
          }
        },
        de: {
          tab: "Fernbedienung",
          title: "Virtuelle VIDAA-Fernbedienung",
          ready: "Bereit zur TV-Steuerung",
          keys: {
            "KEY_POWER": "Ein / Standby",
            "KEY_SOURCE": "HDMI-Eingänge",
            "KEY_MENU": "TV-Menü",
            "KEY_HOME": "VIDAA-Startseite",
            "KEY_RETURNS": "Zurück",
            "KEY_EXIT": "Beenden",
            "KEY_PRECH": "Vorheriger Sender",
            "KEY_SUBTITLE": "Untertitel",
            "KEY_MUTE": "Stumm",
            "KEY_INFO": "Programminfo",
            "KEY_BACK": "Zurückspulen",
            "KEY_PLAY": "Wiedergabe",
            "KEY_PAUSE": "Pause",
            "KEY_STOP": "Stopp",
            "KEY_FORWARDS": "Vorspulen"
          },
          textLabels: {
            "KEY_SOURCE": "📥 Quelle",
            "KEY_MENU": "☰ Menü",
            "KEY_HOME": "🏠 Start",
            "KEY_RETURNS": "↩️ Zurück",
            "KEY_EXIT": "✖ Ende",
            "KEY_PRECH": "↩️ Vorh.",
            "KEY_SUBTITLE": "💬 UT"
          },
          swatches: {
            auto: "Auto (Hauptthema)",
            amber: "Bernstein Gold",
            blue: "Elektroblau",
            green: "Smaragd",
            violet: "Neon-Violett",
            crimson: "Rubinrot",
            silver: "Titan Silber"
          }
        },
        it: {
          tab: "Telecomando",
          title: "Telecomando Virtuale VIDAA",
          ready: "Pronto a controllare la TV",
          keys: {
            "KEY_POWER": "Accensione / Standby",
            "KEY_SOURCE": "Ingressi HDMI",
            "KEY_MENU": "Menu TV",
            "KEY_HOME": "Home VIDAA",
            "KEY_RETURNS": "Indietro",
            "KEY_EXIT": "Esci",
            "KEY_PRECH": "Canale precedente",
            "KEY_SUBTITLE": "Sottotitoli",
            "KEY_MUTE": "Muto",
            "KEY_INFO": "Info programma",
            "KEY_BACK": "Riavvolgi",
            "KEY_PLAY": "Riproduci",
            "KEY_PAUSE": "Pausa",
            "KEY_STOP": "Stop",
            "KEY_FORWARDS": "Avanti veloce"
          },
          textLabels: {
            "KEY_SOURCE": "📥 Sorgente",
            "KEY_MENU": "☰ Menu",
            "KEY_HOME": "🏠 Home",
            "KEY_RETURNS": "↩️ Indietro",
            "KEY_EXIT": "✖ Esci",
            "KEY_PRECH": "↩️ Prec.",
            "KEY_SUBTITLE": "💬 Sott."
          },
          swatches: {
            auto: "Auto (Tema generale)",
            amber: "Ambra Oro",
            blue: "Blu Elettrico",
            green: "Smeraldo",
            violet: "Viola Neon",
            crimson: "Rosso Rubino",
            silver: "Titanio Argento"
          }
        }
      };

      function translateRemoteUI() {
        const lang = window.currentLang || localStorage.getItem("sidee_lang") || "fr";
        const r = REMOTE_I18N[lang] || REMOTE_I18N.fr;

        const tabLbl = document.getElementById("tabRemoteLabel");
        if (tabLbl) tabLbl.textContent = r.tab;

        const panelH2 = document.querySelector("#panelRemote .section-head h2");
        if (panelH2) {
          const svg = panelH2.querySelector("svg");
          if (svg) {
            panelH2.innerHTML = "";
            panelH2.appendChild(svg);
            panelH2.appendChild(document.createTextNode(r.title));
          } else {
            panelH2.textContent = r.title;
          }
        }

        const rStat = document.getElementById("remoteStatus");
        if (rStat && (!rStat.textContent.includes("✅") && !rStat.textContent.includes("❌"))) {
          rStat.textContent = r.ready;
        }

        document.querySelectorAll("#panelRemote [data-rkey]").forEach(btn => {
          const k = btn.getAttribute("data-rkey");
          if (r.keys[k]) btn.title = r.keys[k];
          if (r.textLabels[k]) btn.textContent = r.textLabels[k];
        });

        document.querySelectorAll("#remotePaletteBar [data-rcolor]").forEach(sw => {
          const cid = sw.getAttribute("data-rcolor");
          if (r.swatches[cid]) sw.title = r.swatches[cid];
        });
      }

      setInterval(translateRemoteUI, 400);
      translateRemoteUI();
    })();
  </script>
</body>'''

if "REMOTE_I18N" not in h:
    h = h.replace("</body>", remote_i18n_js, 1)

open(p, "w", encoding="utf-8").write(h)
print("OK Télécommande traduite en 5 langues (FR, EN, ES, DE, IT)")
