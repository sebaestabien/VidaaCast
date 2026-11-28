p = "/mnt/user/appdata/vidaacast/core/dashboard.html"
h = open(p, encoding="utf-8").read()

# 1. Désactiver le bouton btnFind au chargement HTML
h = h.replace('<button class="button secondary" id="btnFind">', '<button class="button secondary" id="btnFind" disabled style="opacity:0.5;cursor:not-allowed;" title="Désactivé en mode réseau Bridge (utilisez la saisie d\'IP ci-dessous). Réactivable en mode Host.">')

# 2. Empêcher les fonctions JS de le réactiver automatiquement + ajouter un petit cadenas
lock_find_js = '''  <script>
    (function() {
      const bf = document.getElementById("btnFind");
      if (bf) {
        bf.disabled = true;
        bf.style.opacity = "0.5";
        bf.style.cursor = "not-allowed";
        bf.title = "Désactivé en mode Bridge (saisissez l'IP de la TV ci-dessous).";
        const sp = bf.querySelector("span");
        if (sp && !sp.textContent.startsWith("🔒")) sp.textContent = "🔒 " + sp.textContent;
        new MutationObserver(() => { if (!bf.disabled) bf.disabled = true; }).observe(bf, { attributes: true, attributeFilter: ["disabled"] });
      }
    })();
  </script>
</body>'''

if "MutationObserver" not in h:
    h = h.replace("</body>", lock_find_js, 1)

open(p, "w", encoding="utf-8").write(h)
print("OK Bouton Rechercher TV verrouillé (mode Bridge)")
