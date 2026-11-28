p = "/mnt/user/appdata/vidaacast/core/dashboard.html"
h = open(p, encoding="utf-8").read()

# 1. CSS des pastilles de couleur de fond du journal #log
log_bg_css = '''    .log-bg-dots { display: inline-flex; align-items: center; gap: 5px; margin-left: auto; margin-right: 10px; padding: 3px 7px; border-radius: 999px; background: #0f1115; border: 1px solid rgba(255,255,255,0.16); }
    .log-bg-dot { width: 13px; height: 13px; border-radius: 50%; border: 1.5px solid rgba(255,255,255,0.25); cursor: pointer; padding: 0; transition: transform 0.15s; }
    .log-bg-dot:hover, .log-bg-dot.active { border-color: #ffffff; transform: scale(1.2); }
    html[data-log-bg="obsidian"] #log { background: #090a0d !important; }
    html[data-log-bg="slate"] #log    { background: #1e222d !important; }
    html[data-log-bg="midnight"] #log { background: #0c1629 !important; }
    html[data-log-bg="accent"] #log   { background: color-mix(in srgb, var(--accent) 12%, #0f1115) !important; }
  </style>'''

if ".log-bg-dots" not in h:
    h = h.replace("  </style>", log_bg_css, 1)

# 2. Ajouter les 4 pastilles dans la barre de titre de #activity (juste avant #activityCount)
dots_html = '''<span class="log-bg-dots" id="logBgPicker" title="Couleur de fond du journal" onclick="event.preventDefault(); event.stopPropagation();">
        <button type="button" class="log-bg-dot" data-lbg="obsidian" style="background:#090a0d" aria-label="Noir Abyssal"></button>
        <button type="button" class="log-bg-dot" data-lbg="slate" style="background:#1e222d" aria-label="Ardoise"></button>
        <button type="button" class="log-bg-dot" data-lbg="midnight" style="background:#0c1629" aria-label="Bleu Nuit"></button>
        <button type="button" class="log-bg-dot" data-lbg="accent" style="background:linear-gradient(135deg,#38bdf8,#a78bfa)" aria-label="Teinté thème"></button>
      </span><span class="activity-count"'''

if 'id="logBgPicker"' not in h:
    h = h.replace('<span class="activity-count"', dots_html, 1)

# 3. Logique JS de sauvegarde et d'application de la couleur choisie
log_bg_js = '''  <script>
    (function() {
      const savedLogBg = localStorage.getItem("sidee_log_bg") || "obsidian";
      function setLogBg(c) {
        document.documentElement.setAttribute("data-log-bg", c);
        localStorage.setItem("sidee_log_bg", c);
        document.querySelectorAll(".log-bg-dot").forEach(d => d.classList.toggle("active", d.dataset.lbg === c));
      }
      setLogBg(savedLogBg);
      document.querySelectorAll(".log-bg-dot").forEach(d => {
        d.addEventListener("click", (e) => {
          e.preventDefault();
          e.stopPropagation();
          setLogBg(d.dataset.lbg);
        });
      });
    })();
  </script>
</body>'''

if "sidee_log_bg" not in h:
    h = h.replace("</body>", log_bg_js, 1)

open(p, "w", encoding="utf-8").write(h)
print("OK Sélecteur de couleur de fond ajouté à Activité de connexion")
