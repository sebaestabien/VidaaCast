p = "/mnt/user/appdata/vidaacast/core/dashboard.html"
h = open(p, encoding="utf-8").read()

# 1. CSS du mode plein écran mobile (?remote_only=1) et de la carte QR code dédiée
remote_qr_css = r'''    /* Carte QR Code Mode Télécommande Mobile */
    .remote-qr-box {
      max-width: 396px;
      margin: 16px auto 0 auto;
      padding: 14px 16px;
      border-radius: 16px;
      background: #141820;
      border: 1px solid rgba(255,255,255,0.14);
      display: flex;
      align-items: center;
      gap: 14px;
    }
    .remote-qr-box img {
      width: 96px;
      height: 96px;
      border-radius: 10px;
      background: #ffffff;
      padding: 5px;
      flex-shrink: 0;
    }
    .remote-qr-info { display: grid; gap: 4px; font-size: 12.5px; color: #9ca3af; }
    .remote-qr-info strong { color: #f3f4f6; font-size: 13.5px; }
    .remote-qr-info a { color: var(--accent, #38bdf8); font-weight: 600; text-decoration: none; word-break: break-all; }
    .remote-qr-info a:hover { text-decoration: underline; }

    /* Mode Télécommande seule plein écran sur mobile (?remote_only=1) */
    html.remote-only-mode header.top,
    html.remote-only-mode .lang-bar,
    html.remote-only-mode .intro,
    html.remote-only-mode .phone-access,
    html.remote-only-mode #banner,
    html.remote-only-mode #setup,
    html.remote-only-mode .sidee-tabs,
    html.remote-only-mode #tabsLockHint,
    html.remote-only-mode #panelCatalog,
    html.remote-only-mode #panelCustom,
    html.remote-only-mode #panelManage,
    html.remote-only-mode #panelGuide,
    html.remote-only-mode #panelAbout,
    html.remote-only-mode .utilities,
    html.remote-only-mode footer,
    html.remote-only-mode .remote-qr-box,
    html.remote-only-mode #panelRemote .section-head {
      display: none !important;
    }
    html.remote-only-mode main.shell {
      padding-top: 14px !important;
      padding-bottom: 24px !important;
      max-width: 440px !important;
    }
    html.remote-only-mode #panelRemote {
      display: block !important;
    }
    html.remote-only-mode .remote-shell {
      max-width: 100% !important;
      margin: 0 auto !important;
    }
    .remote-exit-full {
      display: none;
      margin: 14px auto 0 auto;
      padding: 8px 14px;
      border-radius: 999px;
      border: 1px solid rgba(255,255,255,0.18);
      background: #1a1e28;
      color: #d1d5db;
      font-size: 12px;
      font-weight: 600;
      cursor: pointer;
    }
    html.remote-only-mode .remote-exit-full { display: block; }
  </style>'''

if "remote-qr-box" not in h:
    h = h.replace("  </style>", remote_qr_css, 1)

open(p, "w", encoding="utf-8").write(h)

h = open(p, encoding="utf-8").read()

remote_qr_js = r'''  <script>
    (function() {
      const pRem = document.getElementById("panelRemote");
      if (!pRem) return;

      // 1. Détecter le mode ?remote_only=1 dès l ouverture sur smartphone
      const params = new URLSearchParams(window.location.search);
      if (params.get("remote_only") === "1") {
        document.documentElement.classList.add("remote-only-mode");
        pRem.hidden = false;
      }

      // 2. Créer la carte QR code dédiée sous la télécommande
      if (!document.getElementById("remoteQrBox")) {
        const qrBox = document.createElement("div");
        qrBox.id = "remoteQrBox";
        qrBox.className = "remote-qr-box";
        qrBox.innerHTML =
          '<img id="remoteOnlyQrImg" alt="QR Télécommande Mobile" hidden>' +
          '<div class="remote-qr-info">' +
            '<strong id="remoteQrTitle">📱 Télécommande plein écran sur mobile</strong>' +
            '<span id="remoteQrDesc">Scannez ce QR code pour ouvrir uniquement la télécommande sur votre smartphone.</span>' +
            '<a id="remoteOnlyLink" href="#" target="_blank" rel="noopener">Ouvrir le mode mobile ↗</a>' +
          '</div>';
        pRem.appendChild(qrBox);

        const exitBtn = document.createElement("button");
        exitBtn.type = "button";
        exitBtn.className = "remote-exit-full";
        exitBtn.textContent = "☰ Afficher l'interface complète";
        exitBtn.onclick = () => {
          document.documentElement.classList.remove("remote-only-mode");
          const u = new URL(window.location.href);
          u.searchParams.delete("remote_only");
          window.history.replaceState({}, "", u.toString());
        };
        pRem.appendChild(exitBtn);
      }

      // 3. Construire l URL exacte à partir du lien téléphone déjà calculé par Sidee (avec IP locale + ?key=...)
      function syncRemoteQrUrl() {
        const phoneLink = document.getElementById("phoneLink");
        const baseHref = (phoneLink && phoneLink.href && phoneLink.href.startsWith("http"))
          ? phoneLink.href
          : window.location.href;
        try {
          const u = new URL(baseHref);
          u.searchParams.set("remote_only", "1");
          const finalUrl = u.toString();

          const linkEl = document.getElementById("remoteOnlyLink");
          if (linkEl && linkEl.href !== finalUrl) {
            linkEl.href = finalUrl;
          }
          const imgEl = document.getElementById("remoteOnlyQrImg");
          if (imgEl && imgEl.dataset.url !== finalUrl) {
            imgEl.dataset.url = finalUrl;
            request("/api/qr", { url: finalUrl }).then(r => { if (r && r.ok && r.qr) { imgEl.src = r.qr; imgEl.hidden = false; } });
            imgEl.hidden = false;
          }
        } catch (e) {}
      }

      setInterval(syncRemoteQrUrl, 1000);
      syncRemoteQrUrl();
    })();
  </script>
</body>'''

if "remoteOnlyQrImg" not in h:
    h = h.replace("</body>", remote_qr_js, 1)

open(p, "w", encoding="utf-8").write(h)
print("OK QR Code Mode Télécommande Plein Écran ajouté !")
