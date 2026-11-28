p = "/mnt/user/appdata/vidaacast/core/dashboard.html"
h = open(p, encoding="utf-8").read()

# 1. Titre de l'onglet navigateur et marque dans l'en-tête
h = h.replace("<title>Sidee</title>", "<title>VidaaCast — For VIDAA TVs</title>")
h = h.replace('<div class="brand-name">Sidee</div>', '<div class="brand-name">VidaaCast</div>')
h = h.replace('<div class="brand-by">For VIDAA TVs</div>', '<div class="brand-by">For VIDAA TVs · by Sebee</div>')
h = h.replace('alt="Sidee"', 'alt="VidaaCast"')

open(p, "w", encoding="utf-8").write(h)

# 2. Mettre à jour le titre dans le template Docker Unraid si présent
xml_path = "/boot/config/plugins/dockerMan/templates-user/my-sidee.xml"
try:
    x = open(xml_path, encoding="utf-8").read()
    x = x.replace("<Name>sidee</Name>", "<Name>VidaaCast</Name>")
    open(xml_path, "w", encoding="utf-8").write(x)
except Exception:
    pass

print("OK Marque VidaaCast appliquée dans dashboard.html !")
