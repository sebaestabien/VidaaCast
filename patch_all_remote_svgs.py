import re

p = "/mnt/user/appdata/vidaacast/core/dashboard.html"
h = open(p, encoding="utf-8").read()

# 1. Supprimer l'ancienne boucle setInterval(applyCleanRemoteSvgs, 400)
h = re.sub(r'\s*<script>\s*\(function\(\)\s*\{\s*const REMOTE_SVGS = \{.*?</script>', '', h, flags=re.DOTALL)

# 2. Remplacer setInterval(translateRemoteUI, 400) par une exécution uniquement au chargement et au changement de langue, avec SVG intégré
h = h.replace(
    'if (r.textLabels[k]) btn.textContent = r.textLabels[k];',
    '''if (r.textLabels[k]) {
            const svgs = {
              "KEY_SOURCES": '<svg class="media-svg" viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" style="margin-right:4px;"><rect x="2" y="3" width="20" height="14" rx="2"/><line x1="8" y1="21" x2="16" y2="21"/><line x1="12" y1="17" x2="12" y2="21"/></svg>',
              "KEY_MENU": '<svg class="media-svg" viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" style="margin-right:4px;"><line x1="4" y1="6" x2="20" y2="6"/><line x1="4" y1="12" x2="20" y2="12"/><line x1="4" y1="18" x2="20" y2="18"/></svg>',
              "KEY_RETURNS": '<svg class="media-svg" viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" style="margin-right:4px;"><polyline points="9 14 4 9 9 4"/><path d="M20 20v-7a4 4 0 0 0-4-4H4"/></svg>',
              "KEY_HOME": '<svg class="media-svg" viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" style="margin-right:4px;"><path d="M3 9l9-7 9 7v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/><polyline points="9 22 9 12 15 12 15 22"/></svg>',
              "KEY_EXIT": '<svg class="media-svg" viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" style="margin-right:4px;"><line x1="18" y1="6" x2="6" y2="18"/><line x1="6" y1="6" x2="18" y2="18"/></svg>',
              "KEY_PRECH": '<svg class="media-svg" viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" style="margin-right:4px;"><polyline points="1 4 1 10 7 10"/><path d="M3.51 15a9 9 0 1 0 2.13-9.36L1 10"/></svg>',
              "KEY_SUBTITLE": '<svg class="media-svg" viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" style="margin-right:4px;"><rect x="2" y="4" width="20" height="16" rx="2"/><line x1="6" y1="12" x2="10" y2="12"/><line x1="14" y1="12" x2="18" y2="12"/><line x1="6" y1="16" x2="14" y2="16"/></svg>'
            };
            const cleanTxt = r.textLabels[k].replace(/^[^\\wÀ-ÿ]+\\s*/, "").trim();
            const nextHtml = svgs[k] ? '<span style="display:inline-flex;align-items:center;justify-content:center;">' + svgs[k] + '<span>' + cleanTxt + '</span></span>' : cleanTxt;
            if (btn.innerHTML !== nextHtml) btn.innerHTML = nextHtml;
          }'''
)

h = h.replace(
    'setInterval(translateRemoteUI, 400);\n      translateRemoteUI();',
    'translateRemoteUI();\n      const langSelRem = document.getElementById("langSelect");\n      if (langSelRem) langSelRem.addEventListener("change", () => setTimeout(translateRemoteUI, 50));'
)

open(p, "w", encoding="utf-8").write(h)
print("OK Conflit de rafraîchissement supprimé : fluidité 100 % instantanée !")
