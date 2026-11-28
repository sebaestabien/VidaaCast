files = [
    "/mnt/user/appdata/vidaacast/core/dashboard.html",
    "/mnt/user/appdata/vidaacast/patch_about.py",
    "/mnt/user/appdata/vidaacast/fix_about_credits.py"
]

replacements = [
    # Français
    (
        "• <b>Dépôt officiel d’origine :</b> <a href='https://github.com/Empi9245/Sidee' target='_blank' rel='noopener noreferrer' style='color:var(--accent,#38bdf8);text-decoration:underline;font-weight:600;'>github.com/Empi9245/Sidee ↗</a>",
        "• <b>L'adresse exacte du dépôt officiel sur GitHub est :</b> <a href='https://github.com/Empi9245/Sidee' target='_blank' rel='noopener noreferrer' style='color:var(--accent,#38bdf8);text-decoration:underline;font-weight:600;'>https://github.com/Empi9245/Sidee ↗</a>"
    ),
    # Anglais
    (
        "• <b>Original Upstream Repository:</b> <a href='https://github.com/Empi9245/Sidee' target='_blank' rel='noopener noreferrer' style='color:var(--accent,#38bdf8);text-decoration:underline;font-weight:600;'>github.com/Empi9245/Sidee ↗</a>",
        "• <b>The exact address of the official repository on GitHub is:</b> <a href='https://github.com/Empi9245/Sidee' target='_blank' rel='noopener noreferrer' style='color:var(--accent,#38bdf8);text-decoration:underline;font-weight:600;'>https://github.com/Empi9245/Sidee ↗</a>"
    ),
    # Espagnol
    (
        "• <b>Repositorio original:</b> <a href='https://github.com/Empi9245/Sidee' target='_blank' rel='noopener noreferrer' style='color:var(--accent,#38bdf8);text-decoration:underline;font-weight:600;'>github.com/Empi9245/Sidee ↗</a>",
        "• <b>La dirección exacta del repositorio oficial en GitHub es:</b> <a href='https://github.com/Empi9245/Sidee' target='_blank' rel='noopener noreferrer' style='color:var(--accent,#38bdf8);text-decoration:underline;font-weight:600;'>https://github.com/Empi9245/Sidee ↗</a>"
    ),
    # Allemand
    (
        "• <b>Offizielles Original-Repository:</b> <a href='https://github.com/Empi9245/Sidee' target='_blank' rel='noopener noreferrer' style='color:var(--accent,#38bdf8);text-decoration:underline;font-weight:600;'>github.com/Empi9245/Sidee ↗</a>",
        "• <b>Die genaue Adresse des offiziellen Repositorys auf GitHub lautet:</b> <a href='https://github.com/Empi9245/Sidee' target='_blank' rel='noopener noreferrer' style='color:var(--accent,#38bdf8);text-decoration:underline;font-weight:600;'>https://github.com/Empi9245/Sidee ↗</a>"
    ),
    # Italien
    (
        "• <b>Repository ufficiale originale:</b> <a href='https://github.com/Empi9245/Sidee' target='_blank' rel='noopener noreferrer' style='color:var(--accent,#38bdf8);text-decoration:underline;font-weight:600;'>github.com/Empi9245/Sidee ↗</a>",
        "• <b>L'indirizzo esatto del repository ufficiale su GitHub è:</b> <a href='https://github.com/Empi9245/Sidee' target='_blank' rel='noopener noreferrer' style='color:var(--accent,#38bdf8);text-decoration:underline;font-weight:600;'>https://github.com/Empi9245/Sidee ↗</a>"
    )
]

for fp in files:
    try:
        h = open(fp, encoding="utf-8").read()
        for old_s, new_s in replacements:
            h = h.replace(old_s, new_s)
        open(fp, "w", encoding="utf-8").write(h)
        print("OK Texte et URL complète mis à jour dans :", fp)
    except FileNotFoundError:
        continue
