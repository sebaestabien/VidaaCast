p = "/mnt/user/appdata/vidaacast/core/dashboard.html"
h = open(p, encoding="utf-8").read()
css = open("/mnt/user/appdata/vidaacast/dark_theme.css", encoding="utf-8").read()
js = open("/mnt/user/appdata/vidaacast/dark_theme.js", encoding="utf-8").read()

if ".lang-bar" not in h:
    h = h.replace("  </style>", css, 1)

bar = '''  <main class="shell">
    <div class="lang-bar">
      <div class="accent-dots" id="accentPicker" title="Couleur du thème sombre">
        <button type="button" class="accent-dot" data-color="amber" style="background:#f59e0b" aria-label="Ambre"></button>
        <button type="button" class="accent-dot" data-color="blue" style="background:#38bdf8" aria-label="Bleu"></button>
        <button type="button" class="accent-dot" data-color="green" style="background:#34d399" aria-label="Émeraude"></button>
        <button type="button" class="accent-dot" data-color="violet" style="background:#a78bfa" aria-label="Violet"></button>
      </div>
      <button type="button" id="themeToggleBtn" class="theme-btn" aria-label="Theme">🌙</button>
      <select id="langSelect" class="lang-select" aria-label="Language">
        <option value="fr">🇫🇷 Français</option>
        <option value="en">🇬🇧 English</option>
        <option value="es">🇪🇸 Español</option>
        <option value="de">🇩🇪 Deutsch</option>
        <option value="it">🇮🇹 Italiano</option>
      </select>
    </div>'''

if 'id="langSelect"' not in h:
    h = h.replace('  <main class="shell">', bar, 1)

if 'sidee_theme' not in h:
    h = h.replace("</body>", js, 1)

open(p, "w", encoding="utf-8").write(h)
print("OK Theme appliqué")
