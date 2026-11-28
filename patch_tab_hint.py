p = "/mnt/user/appdata/vidaacast/core/dashboard.html"
with open(p, "r", encoding="utf-8") as f:
    h = f.read()

# 1. CSS du bandeau d'aide sous les onglets
hint_css = '''    .tabs-lock-hint { margin: -8px 0 18px 0; padding: 12px 16px; border-radius: 12px; border: 1px solid var(--line); background: rgba(255,255,255,.55); color: var(--muted); font-size: 13px; display: flex; align-items: center; gap: 8px; }
    html[data-theme="dark"] .tabs-lock-hint { background: #181b22 !important; border-color: rgba(255,255,255,0.12) !important; color: #9ca3af !important; }
  </style>'''
if ".tabs-lock-hint" not in h:
    h = h.replace("  </style>", hint_css, 1)

# 2. Élément HTML juste sous <div class="sidee-tabs">
hint_html = '''      <button type="button" class="sidee-tab" id="tabManageBtn" disabled>Gérer mes tuiles</button>
    </div>
    <div id="tabsLockHint" class="tabs-lock-hint"><span>🔒</span><span id="tabsLockHintText">Connectez-vous d'abord à votre TV (étapes 1 et 2 ci-dessus) pour débloquer les onglets et installer ou gérer vos applications.</span></div>'''

if 'id="tabsLockHint"' not in h:
    h = h.replace('<button type="button" class="sidee-tab" id="tabManageBtn" disabled>Gérer mes tuiles</button>\n    </div>', hint_html, 1)

# 3. Masquer/Afficher automatiquement selon l'état de connexion (linked)
old_sync = 'if (!linked) {'
new_sync = '''if (document.getElementById("tabsLockHint")) document.getElementById("tabsLockHint").hidden = Boolean(linked);
      if (!linked) {'''
if 'id="tabsLockHint").hidden' not in h:
    h = h.replace(old_sync, new_sync, 1)

# 4. Traduction multilingue du message d'aide (FR / EN / ES / DE / IT)
hint_i18n = '''      const hints = {
        fr: "Connectez-vous d'abord à votre TV (étapes 1 et 2 ci-dessus) pour débloquer les onglets et installer ou gérer vos applications.",
        en: "Connect to your TV first (steps 1 and 2 above) to unlock the tabs and install or manage your apps.",
        es: "Conéctate primero a tu TV (pasos 1 y 2 arriba) para desbloquear las pestañas e instalar o gestionar tus aplicaciones.",
        de: "Verbinde dich zuerst mit deinem TV (Schritte 1 und 2 oben), um die Tabs freizuschalten und Apps zu verwalten.",
        it: "Connettiti prima alla tua TV (passaggi 1 e 2 sopra) per sbloccare le schede e installare o gestire le app."
      };
      const hEl = document.getElementById("tabsLockHintText");
      if (hEl) hEl.textContent = hints[window.currentLang] || hints.fr;
      sT("#panelManage h2", t.manTitle);'''

if "const hints =" not in h:
    h = h.replace('sT("#panelManage h2", t.manTitle);', hint_i18n, 1)

with open(p, "w", encoding="utf-8") as f:
    f.write(h)
print("OK Aide sous les onglets ajoutée")
