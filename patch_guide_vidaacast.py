import re

files = [
    "/mnt/user/appdata/vidaacast/core/dashboard.html",
    "/mnt/user/appdata/vidaacast/patch_docs_update.py",
    "/mnt/user/appdata/vidaacast/patch_tv_compat.py"
]

for fp in files:
    try:
        h = open(fp, encoding="utf-8").read()
    except FileNotFoundError:
        continue

    # 1. Mettre à jour le chapitre 2 (Smartphone + télécommande plein écran) dans les 5 langues
    old_fr = "Scannez le <b>QR code</b> en haut de la page avec l'appareil photo de votre téléphone (sur le même réseau Wi-Fi) pour ouvrir Sidee avec votre clé d'accès pré-remplie et saisir le PIN directement devant la TV."
    new_fr = "Scannez le <b>QR code</b> en haut de la page avec l'appareil photo de votre téléphone (sur le même réseau Wi-Fi) pour ouvrir <b>VidaaCast</b> avec votre clé d'accès et votre port WebUI pré-remplis et saisir le PIN devant la TV, ou scannez le <b>QR code dédié</b> dans l'onglet <b>Télécommande</b> pour afficher uniquement la télécommande en plein écran sur votre smartphone."

    old_en = "Scan the <b>QR code</b> at the top of the page with your phone's camera (on the same Wi-Fi network) to open Sidee with your access key pre-filled and enter the PIN right in front of the TV."
    new_en = "Scan the <b>QR code</b> at the top of the page with your phone's camera (on the same Wi-Fi network) to open <b>VidaaCast</b> with your access key and WebUI port pre-filled and enter the PIN right in front of the TV, or scan the dedicated <b>QR code</b> in the <b>Remote</b> tab to display only the remote control in fullscreen on your smartphone."

    h = h.replace(old_fr, new_fr).replace(old_en, new_en)

    # 2. Remplacer "Sidee" par "VidaaCast" dans toutes les entrées de GUIDE_DATA (dont le chapitre 7 dans les 5 langues)
    h = re.sub(r"\bSidee\b(?=(?:[^\"']|\"[^\"]*\"|'[^']*')*(?:VIDAA|Hisense|Kompatible|compatibles|compatibili|Compatible))", "VidaaCast", h)
    for title_pat in [
        r"7\.\s*Téléviseurs compatibles avec Sidee",
        r"7\.\s*TVs compatible with Sidee",
        r"7\.\s*Televisores compatibles con Sidee",
        r"7\.\s*Mit Sidee kompatible Fernseher",
        r"7\.\s*TV compatibili con Sidee",
        r"2\.\s*Utilisation depuis votre smartphone",
        r"2\.\s*Using your smartphone",
        r"2\.\s*Uso desde tu smartphone",
        r"2\.\s*Nutzung über das Smartphone",
        r"2\.\s*Utilizzo dallo smartphone"
    ]:
        h = re.sub(title_pat, lambda m: m.group(0).replace("Sidee", "VidaaCast"), h)

    # 3. Nettoyer toute occurrence restante de "Sidee" dans le bloc principal GUIDE_DATA
    m = re.search(r"const GUIDE_DATA = \{.*?\n    \};", h, flags=re.DOTALL)
    if m:
        gd_block = re.sub(r"\bSidee\b", "VidaaCast", m.group(0))
        h = h[:m.start()] + gd_block + h[m.end():]

    open(fp, "w", encoding="utf-8").write(h)
    print("OK Chapitres 2 et 7 du Guide mis à jour (VidaaCast) dans :", fp)
