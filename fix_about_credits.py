files = [
    "/mnt/user/appdata/vidaacast/core/dashboard.html",
    "/mnt/user/appdata/vidaacast/patch_docs_update.py",
    "/mnt/user/appdata/vidaacast/patch_about.py"
]

about_card1_updates = [
    # Français
    (
        "VidaaCast est un logiciel libre créé par Empi9245 et les contributeurs VidaaCast avec une philosophie simple",
        "<b>VidaaCast</b> est une évolution du logiciel libre <b>Sidee</b>, créé à l'origine par <b>Empi9245</b> et ses contributeurs autour d'une philosophie simple"
    ),
    (
        "Sidee est un logiciel libre créé par Empi9245 et les contributeurs Sidee avec une philosophie simple",
        "<b>VidaaCast</b> est une évolution du logiciel libre <b>Sidee</b>, créé à l'origine par <b>Empi9245</b> et ses contributeurs autour d'une philosophie simple"
    ),
    # Anglais
    (
        "VidaaCast is free and open-source software created by Empi9245 and the VidaaCast contributors with a simple philosophy",
        "<b>VidaaCast</b> is an evolution of the free and open-source software <b>Sidee</b>, originally created by <b>Empi9245</b> and its contributors with a simple philosophy"
    ),
    (
        "Sidee is free and open-source software created by Empi9245 and the Sidee contributors with a simple philosophy",
        "<b>VidaaCast</b> is an evolution of the free and open-source software <b>Sidee</b>, originally created by <b>Empi9245</b> and its contributors with a simple philosophy"
    ),
    # Espagnol
    (
        "VidaaCast es un software libre creado por Empi9245 y los colaboradores de VidaaCast con una filosofía sencilla",
        "<b>VidaaCast</b> es una evolución del software libre <b>Sidee</b>, creado originalmente por <b>Empi9245</b> y sus colaboradores con una filosofía sencilla"
    ),
    (
        "Sidee es un software libre creado por Empi9245 y los colaboradores de Sidee con una filosofía sencilla",
        "<b>VidaaCast</b> es una evolución del software libre <b>Sidee</b>, creado originalmente por <b>Empi9245</b> y sus colaboradores con una filosofía sencilla"
    ),
    # Allemand
    (
        "VidaaCast ist eine freie Open-Source-Software, entwickelt von Empi9245 und den VidaaCast-Mitwirkenden mit einer einfachen Philosophie",
        "<b>VidaaCast</b> ist eine Weiterentwicklung der freien Open-Source-Software <b>Sidee</b>, die ursprünglich von <b>Empi9245</b> und seinen Mitwirkenden mit einer einfachen Philosophie entwickelt wurde"
    ),
    (
        "Sidee ist eine freie Open-Source-Software, entwickelt von Empi9245 und den Sidee-Mitwirkenden mit einer einfachen Philosophie",
        "<b>VidaaCast</b> ist eine Weiterentwicklung der freien Open-Source-Software <b>Sidee</b>, die ursprünglich von <b>Empi9245</b> und seinen Mitwirkenden mit einer einfachen Philosophie entwickelt wurde"
    ),
    # Italien
    (
        "VidaaCast è un software libero creato da Empi9245 e dai collaboratori di VidaaCast con una filosofia semplice",
        "<b>VidaaCast</b> è un'evoluzione del software libero <b>Sidee</b>, creato originariamente da <b>Empi9245</b> e dai suoi collaboratori con una filosofia semplice"
    ),
    (
        "Sidee è un software libero creato da Empi9245 e dai collaboratori di Sidee con una filosofia semplice",
        "<b>VidaaCast</b> è un'evoluzione del software libero <b>Sidee</b>, creato originariamente da <b>Empi9245</b> e dai suoi collaboratori con una filosofia semplice"
    )
]

for fp in files:
    try:
        h = open(fp, encoding="utf-8").read()
    except FileNotFoundError:
        continue

    for old_s, new_s in about_card1_updates:
        h = h.replace(old_s, new_s)

    open(fp, "w", encoding="utf-8").write(h)
    print("OK Texte de filiation Sidee -> VidaaCast mis à jour dans :", fp)
