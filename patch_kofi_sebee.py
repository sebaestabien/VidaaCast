import re

# 1. Mettre à jour l'URL Ko-fi par défaut dans core/webui.py
p_web = "/mnt/user/appdata/vidaacast/core/webui.py"
w = open(p_web, encoding="utf-8").read()
w = re.sub(r'KOFI_URL\s*=\s*"[^"]*"', 'KOFI_URL = "https://ko-fi.com/sebee"', w)
w = w.replace("https://ko-fi.com", "https://ko-fi.com/sebee")
open(p_web, "w", encoding="utf-8").write(w)

# 2. Mettre à jour le bouton flottant #kofi et sa traduction (5 langues) dans core/dashboard.html
p_html = "/mnt/user/appdata/vidaacast/core/dashboard.html"
h = open(p_html, encoding="utf-8").read()

h = h.replace(
    'aria-label="Support Sidee on Ko-fi"',
    'aria-label="Support VidaaCast on Ko-fi"'
)
h = h.replace(
    '<strong>Support Sidee</strong>',
    '<strong>Support VidaaCast</strong>'
)
h = h.replace('const KOFI = "KOFI_URL_PLACEHOLDER";', 'const KOFI = "https://ko-fi.com/sebee";')
h = h.replace("https://ko-fi.com", "https://ko-fi.com/sebee")

# Remplacer "Soutenir Sidee" / "Support Sidee" par "Soutenir VidaaCast" / "Support VidaaCast" dans les traductions du bouton Ko-fi
for old_k, new_k in [
    ("Soutenir Sidee", "Soutenir VidaaCast"),
    ("Support Sidee", "Support VidaaCast"),
    ("Apoyar a Sidee", "Apoyar a VidaaCast"),
    ("Sidee unterstützen", "VidaaCast unterstützen"),
    ("Supporta Sidee", "Supporta VidaaCast")
]:
    h = h.replace(old_k, new_k)

open(p_html, "w", encoding="utf-8").write(h)
print("OK Bouton flottant Ko-fi pointé sur https://ko-fi.com/sebee (Soutenir VidaaCast) dans les 5 langues !")
