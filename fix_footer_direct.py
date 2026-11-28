import json, re

footer_map = {
    "fr": ("VidaaCast — Édition Unraid", "Conçu par Sebee · Basé sur le cœur open-source Sidee (Licence MIT)."),
    "en": ("VidaaCast — Unraid Edition", "Crafted by Sebee · Built on the open-source Sidee core (MIT License)."),
    "es": ("VidaaCast — Edición Unraid", "Creado por Sebee · Basado en el núcleo open-source Sidee (Licencia MIT)."),
    "de": ("VidaaCast — Unraid-Edition", "Entwickelt von Sebee · Basierend auf dem Open-Source-Kern Sidee (MIT-Lizenz)."),
    "it": ("VidaaCast — Edizione Unraid", "Creato da Sebee · Basato sul cuore open-source Sidee (Licenza MIT).")
}

# 1. Mettre à jour i18n_part1.json et i18n_part2.json
for jp in ["/mnt/user/appdata/vidaacast/i18n_part1.json", "/mnt/user/appdata/vidaacast/i18n_part2.json"]:
    try:
        d = json.load(open(jp, encoding="utf-8"))
        for lang, (fb, fby) in footer_map.items():
            if lang in d:
                d[lang]["footerBrand"] = fb
                d[lang]["footerBy"] = fby
        json.dump(d, open(jp, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    except Exception:
        pass

# 2. Mettre à jour directement l'objet I18N intégré dans dashboard.html (sans tronquer le fichier !)
p = "/mnt/user/appdata/vidaacast/core/dashboard.html"
h = open(p, encoding="utf-8").read()

replacements = [
    (r'"footerBrand"\s*:\s*"[^"]*"', lambda m: m.group(0)), # géré par langue ci-dessous
]

old_entries = [
    ("Un petit outil. Beaucoup de cœur.", "VidaaCast — Édition Unraid"),
    ("Créé par VidaaCast, adapté pour votre serveur Unraid.", "Conçu par Sebee · Basé sur le cœur open-source Sidee (Licence MIT)."),
    ("Créé par Sidee, adapté pour votre serveur Unraid.", "Conçu par Sebee · Basé sur le cœur open-source Sidee (Licence MIT)."),
    ("Small tool. A lot of heart.", "VidaaCast — Unraid Edition"),
    ("Made by VidaaCast, adapted for your Unraid server.", "Crafted by Sebee · Built on the open-source Sidee core (MIT License)."),
    ("Made by Sidee, adapted for your Unraid server.", "Crafted by Sebee · Built on the open-source Sidee core (MIT License)."),
    ("Una pequeña herramienta. Mucho corazón.", "VidaaCast — Edición Unraid"),
    ("Creado por VidaaCast, adaptado para tu servidor Unraid.", "Creado por Sebee · Basado en el núcleo open-source Sidee (Licencia MIT)."),
    ("Creado por Sidee, adaptado para tu servidor Unraid.", "Creado por Sebee · Basado en el núcleo open-source Sidee (Licencia MIT)."),
    ("Kleines Tool. Viel Herz.", "VidaaCast — Unraid-Edition"),
    ("Erstellt von VidaaCast, angepasst für Ihren Unraid-Server.", "Entwickelt von Sebee · Basierend auf dem Open-Source-Kern Sidee (MIT-Lizenz)."),
    ("Erstellt von Sidee, angepasst für Ihren Unraid-Server.", "Entwickelt von Sebee · Basierend auf dem Open-Source-Kern Sidee (MIT-Lizenz)."),
    ("Piccolo strumento. Tanto cuore.", "VidaaCast — Edizione Unraid"),
    ("Creato da VidaaCast, adattato per il tuo server Unraid.", "Creato da Sebee · Basato sul cuore open-source Sidee (Licenza MIT)."),
    ("Creato da Sidee, adattato per il tuo server Unraid.", "Creato da Sebee · Basato sul cuore open-source Sidee (Licenza MIT).")
]

for old_s, new_s in old_entries:
    h = h.replace(old_s, new_s)

open(p, "w", encoding="utf-8").write(h)
print("OK Pied de page remplacé directement dans I18N (5 langues) sans toucher aux onglets !")
