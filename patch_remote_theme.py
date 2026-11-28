import re

p = "/mnt/user/appdata/vidaacast/core/dashboard.html"
h = open(p, encoding="utf-8").read()

# Supprimer l'ancien bloc CSS de la télécommande s'il existe
h = re.sub(r'\s*/\* Ergonomie & habillage thème dégradé.*?\.rocker span \{[^}]+\}', '', h, flags=re.DOTALL)

remote_palette_css = r'''    /* Palette dédiée & dégradé renforcé de la Télécommande Virtuelle */
    .remote-shell {
      --r-accent: var(--accent, #38bdf8);
      max-width: 396px !important;
      background: linear-gradient(150deg, #0d1017 0%, color-mix(in srgb, var(--r-accent) 22%, #141822) 38%, color-mix(in srgb, var(--r-accent) 46%, #121620) 75%, color-mix(in srgb, var(--r-accent) 64%, #0b0d12) 100%) !important;
      border: 2px solid color-mix(in srgb, var(--r-accent) 72%, rgba(255,255,255,0.2)) !important;
      box-shadow: 0 24px 50px -8px color-mix(in srgb, var(--r-accent) 42%, rgba(0,0,0,0.85)), inset 0 1px 0 rgba(255,255,255,0.16) !important;
      transition: background 0.3s ease, border-color 0.3s ease, box-shadow 0.3s ease;
    }
    .remote-palette-bar {
      display: flex;
      align-items: center;
      justify-content: center;
      gap: 8px;
      padding: 6px 10px;
      border-radius: 999px;
      background: rgba(11, 13, 18, 0.55);
      border: 1px solid rgba(255,255,255,0.12);
      width: fit-content;
      margin: 0 auto -4px auto;
    }
    .r-swatch {
      width: 16px;
      height: 16px;
      border-radius: 50%;
      border: 2px solid rgba(255,255,255,0.35);
      cursor: pointer;
      padding: 0;
      transition: transform 0.15s, border-color 0.15s;
    }
    .r-swatch:hover { transform: scale(1.18); }
    .r-swatch.active { border-color: #ffffff; transform: scale(1.22); box-shadow: 0 0 8px #ffffff; }
    .r-btn, .dpad-btn, .numpad-btn, .rocker {
      background: rgba(15, 18, 26, 0.76) !important;
      backdrop-filter: blur(8px);
      border: 1px solid color-mix(in srgb, var(--r-accent) 36%, rgba(255,255,255,0.16)) !important;
      box-shadow: 0 4px 10px rgba(0,0,0,0.4);
    }
    .r-btn:hover, .dpad-btn:hover, .numpad-btn:hover, .rocker button:hover {
      border-color: var(--r-accent) !important;
      background: color-mix(in srgb, var(--r-accent) 26%, #181c26) !important;
      box-shadow: 0 0 14px color-mix(in srgb, var(--r-accent) 42%, transparent);
    }
    .r-btn:active, .dpad-btn:active, .numpad-btn:active, .rocker button:active {
      background: var(--r-accent) !important;
      color: #090b10 !important;
    }
    .dpad-ok {
      background: linear-gradient(135deg, var(--r-accent), color-mix(in srgb, var(--r-accent) 65%, #ffffff)) !important;
      color: #090b10 !important;
      box-shadow: 0 0 22px color-mix(in srgb, var(--r-accent) 65%, transparent) !important;
      border: none !important;
    }
    .rocker span {
      color: color-mix(in srgb, var(--r-accent) 85%, #ffffff) !important;
    }
  </style>'''

h = h.replace("  </style>", remote_palette_css, 1)

# Ajouter la barre de pastilles couleur en haut de .remote-shell + script de mémorisation
remote_palette_js = r'''  <script>
    (function() {
      const shell = document.querySelector(".remote-shell");
      if (!shell || document.getElementById("remotePaletteBar")) return;

      const COLORS = [
        { id: "auto", hex: "conic-gradient(#f59e0b, #38bdf8, #34d399, #a78bfa)", val: "", title: "Auto (Thème général)" },
        { id: "amber", hex: "#f59e0b", val: "#f59e0b", title: "Ambre Or" },
        { id: "blue", hex: "#38bdf8", val: "#38bdf8", title: "Bleu Électrique" },
        { id: "green", hex: "#34d399", val: "#34d399", title: "Émeraude" },
        { id: "violet", hex: "#a78bfa", val: "#a78bfa", title: "Violet Néon" },
        { id: "crimson", hex: "#fb7185", val: "#fb7185", title: "Rouge Rubis" },
        { id: "silver", hex: "#cbd5e1", val: "#cbd5e1", title: "Titane Argent" }
      ];

      const bar = document.createElement("div");
      bar.id = "remotePaletteBar";
      bar.className = "remote-palette-bar";
      bar.innerHTML = COLORS.map(c =>
        '<button type="button" class="r-swatch" data-rcolor="' + c.id + '" title="' + c.title + '" style="background:' + c.hex + ';"></button>'
      ).join("");
      shell.insertBefore(bar, shell.firstChild);

      function applyRemoteColor(id) {
        const found = COLORS.find(c => c.id === id) || COLORS;
        if (found.val) {
          shell.style.setProperty("--r-accent", found.val);
        } else {
          shell.style.removeProperty("--r-accent");
        }
        localStorage.setItem("sidee_remote_color", found.id);
        bar.querySelectorAll(".r-swatch").forEach(b => b.classList.toggle("active", b.dataset.rcolor === found.id));
      }

      bar.addEventListener("click", (e) => {
        const sw = e.target.closest(".r-swatch");
        if (sw) applyRemoteColor(sw.dataset.rcolor);
      });

      applyRemoteColor(localStorage.getItem("sidee_remote_color") || "auto");
    })();
  </script>
</body>'''

if "remotePaletteBar" not in h:
    h = h.replace("</body>", remote_palette_js, 1)

open(p, "w", encoding="utf-8").write(h)
print("OK Palette de couleurs dédiée & dégradé renforcé appliqués à la télécommande")
