import json, subprocess

# 1. Backend (SIDEE_KEY + SIDEE_HOST + API Custom & Gestion Tuiles)
subprocess.run(["python3", "/mnt/user/appdata/vidaacast/patch_webui.py"], check=True)

# 2. Structure des 3 onglets
subprocess.run(["python3", "/mnt/user/appdata/vidaacast/patch_html.py"], check=True)

# 3. Verrouillage cadenas + bandeau d'aide sous les onglets
subprocess.run(["python3", "/mnt/user/appdata/vidaacast/patch_lock_tabs.py"], check=True)
subprocess.run(["python3", "/mnt/user/appdata/vidaacast/patch_tab_hint.py"], check=True)

# 4. Mode sombre 4 couleurs + barre unique en haut à droite
subprocess.run(["python3", "/mnt/user/appdata/vidaacast/patch_theme.py"], check=True)

# 5. QR code SVG natif + Traduction complète (FR / EN / ES / DE / IT)
p = "/mnt/user/appdata/vidaacast/core/dashboard.html"
h = open(p, encoding="utf-8").read()

h = h.replace("""        $("phoneQr").src = result.qr;\n        $("phoneQr").hidden = false;""", """        if (result.qr && result.qr.startsWith("data:image/svg+xml;base64,")) {
          const svgBox = document.getElementById("phoneQrSvg") || document.createElement("div");
          svgBox.id = "phoneQrSvg";
          svgBox.style.cssText = "width:192px;height:192px;background:#fff;padding:8px;border-radius:12px;border:1px solid var(--line);";
          svgBox.innerHTML = atob(result.qr.split(",")[1]);
          $("phoneQr").replaceWith(svgBox);
        } else { $("phoneQr").src = result.qr; $("phoneQr").hidden = false; }""", 1)

d1 = json.load(open("/mnt/user/appdata/vidaacast/i18n_part1.json", encoding="utf-8"))
d2 = json.load(open("/mnt/user/appdata/vidaacast/i18n_part2.json", encoding="utf-8"))
d1.update(d2)

js = f"""  <script>
    const I18N = {json.dumps(d1, ensure_ascii=True)};
    window.currentLang = localStorage.getItem("sidee_lang") || "fr";
    function sT(sel, val, htmlMode) {{ const el = document.querySelector(sel); if (el && val) {{ if (htmlMode) el.innerHTML = val; else el.textContent = val; }} }}
    function applyLanguage(lang) {{
      window.currentLang = I18N[lang] ? lang : "fr";
      localStorage.setItem("sidee_lang", window.currentLang);
      const t = I18N[window.currentLang];
      const sel = document.getElementById("langSelect"); if (sel) sel.value = window.currentLang;
      sT(".eyebrow", t.eyebrow); sT("#pageTitle", t.pageTitle, true); sT(".intro-copy", t.introCopy, true);
      sT(".privacy b", t.privTitle); sT(".privacy span", t.privSub);
      sT("#phoneTitle", t.phoneTitle); sT(".phone-copy p:not(.phone-note)", t.phoneDesc); sT(".phone-note", t.phoneNote);
      sT("#setupTitle", t.setupTitle); sT("#setupMeta", t.setupMeta);
      sT("#stepFind h3", t.s1Title); if (typeof tv === "undefined" || !tv) sT("#tvname", t.tvname); sT("#btnFind span", t.btnFind);
      sT(".manual-tv summary", t.manSum); sT("label[for=manualIp]", t.manLbl); sT("#manualHelp", t.manHelp); sT("#btnFindIp span", t.btnFindIp);
      sT("#stepPair h3", t.s2Title); sT("#pinHelp", t.pinHelp); sT("#btnRequest span", t.btnReq); sT("label[for=pin]", t.pinLbl); sT("#btnPair span", t.btnPair);
      sT("#stepInstall h3", t.s3Title); sT("#stepInstall > p", t.s3Desc); if (typeof linked === "undefined" || !linked) sT("#readyText", t.readyLock);
      sT("#tabCatalogBtn", t.tabCat); sT("#tabCustomBtn", t.tabCust); sT("#tabManageBtn", t.tabMan);
      sT("#catalogTitle", t.catTitle); sT("#panelCatalog .section-meta", t.catMeta);
      const fLbl = document.querySelector(".featured-label"); if (fLbl && fLbl.lastChild) fLbl.lastChild.textContent = t.featLbl;
      sT(".app-pill", t.nuvioPill); sT(".featured .app-description", t.nuvioDesc, true);
      const nNote = document.querySelector(".app-note"); if (nNote && nNote.lastChild) nNote.lastChild.textContent = t.nuvioNote;
      sT("#btnInstall span", t.btnNuvio); sT(".stremio-head small", t.stSub); sT(".stremio .app-description", t.stDesc, true);
      sT("label[for=stsrv]", t.stLbl); sT("#stServerHelp", t.stHelp); sT("#btnInstallStremio span", t.btnStremio);
      sT(".jellyfin-head small", t.jfSub); sT(".jellyfin .app-description", t.jfDesc, true);
      sT("label[for=jfsrv]", t.jfLbl); sT("#serverHelp", t.jfHelp); sT("#btnInstallJf span", t.btnJf);
      sT("#panelCustom h2", t.custTitle); sT("label[for=custName]", t.custName); sT("label[for=custUrl]", t.custUrl); sT("label[for=custIcon]", t.custIcon); sT("#btnInstallCustom span", t.btnCust);
      sT("#panelManage h2", t.manTitle); sT("#btnRefreshTiles span", t.btnRef);
      const hints = {{ fr: "Connectez-vous d\u0027abord \u00e0 votre TV (\u00e9tapes 1 et 2 ci-dessus) pour d\u00e9bloquer les onglets et installer ou g\u00e9rer vos applications.", en: "Connect to your TV first (steps 1 and 2 above) to unlock the tabs.", es: "Con\u00e9ctate primero a tu TV para desbloquear las pesta\u00f1as.", de: "Verbinde dich zuerst mit deinem TV, um die Tabs freizuschalten.", it: "Connettiti prima alla tua TV per sbloccare le schede." }};
      const hEl = document.getElementById("tabsLockHintText"); if (hEl) hEl.textContent = hints[window.currentLang] || hints.fr;
    }}
    document.addEventListener("DOMContentLoaded", () => {{
      const sel = document.getElementById("langSelect"); if (sel) sel.addEventListener("change", e => applyLanguage(e.target.value));
      applyLanguage(window.currentLang); setTimeout(() => applyLanguage(window.currentLang), 600);
    }});
    applyLanguage(window.currentLang);
  </script>
</body>"""

h = h.replace("</body>", js, 1)
open(p, "w", encoding="utf-8").write(h)
import subprocess as _sp; _sp.run(["python3", "/mnt/user/appdata/vidaacast/patch_footer_i18n.py"], check=True)
_sp.run(["python3", "/mnt/user/appdata/vidaacast/patch_disable_find.py"], check=True)
_sp.run(["python3", "/mnt/user/appdata/vidaacast/patch_guide_tab.py"], check=True)
_sp.run(["python3", "/mnt/user/appdata/vidaacast/patch_dark_only.py"], check=True)
_sp.run(["python3", "/mnt/user/appdata/vidaacast/patch_log_bg.py"], check=True)
_sp.run(["python3", "/mnt/user/appdata/vidaacast/patch_remote.py"], check=True)
_sp.run(["python3", "/mnt/user/appdata/vidaacast/patch_about_tab.py"], check=True)
_sp.run(["python3", "/mnt/user/appdata/vidaacast/add_lang_es.py"], check=True)
_sp.run(["python3", "/mnt/user/appdata/vidaacast/add_lang_de.py"], check=True)
_sp.run(["python3", "/mnt/user/appdata/vidaacast/add_lang_it.py"], check=True)
_sp.run(["python3", "/mnt/user/appdata/vidaacast/patch_presets_block.py"], check=True)
_sp.run(["python3", "/mnt/user/appdata/vidaacast/patch_ip_history.py"], check=True)
_sp.run(["python3", "/mnt/user/appdata/vidaacast/patch_fav_i18n.py"], check=True)
_sp.run(["python3", "/mnt/user/appdata/vidaacast/presets_lang_en.py"], check=True)
_sp.run(["python3", "/mnt/user/appdata/vidaacast/presets_lang_es.py"], check=True)
_sp.run(["python3", "/mnt/user/appdata/vidaacast/presets_lang_de.py"], check=True)
_sp.run(["python3", "/mnt/user/appdata/vidaacast/presets_lang_it.py"], check=True)
_sp.run(["python3", "/mnt/user/appdata/vidaacast/patch_merge_apps_tab.py"], check=True)
_sp.run(["python3", "/mnt/user/appdata/vidaacast/patch_remote_theme.py"], check=True)
_sp.run(["python3", "/mnt/user/appdata/vidaacast/patch_remote_i18n.py"], check=True)
_sp.run(["python3", "/mnt/user/appdata/vidaacast/patch_media_icons.py"], check=True)
_sp.run(["python3", "/mnt/user/appdata/vidaacast/patch_remote_qr.py"], check=True)
_sp.run(["python3", "/mnt/user/appdata/vidaacast/patch_remote_dpad_corners.py"], check=True)
_sp.run(["python3", "/mnt/user/appdata/vidaacast/patch_all_remote_svgs.py"], check=True)
_sp.run(["python3", "/mnt/user/appdata/vidaacast/patch_mute_info_icons.py"], check=True)
_sp.run(["python3", "/mnt/user/appdata/vidaacast/patch_power_btn.py"], check=True)
_sp.run(["python3", "/mnt/user/appdata/vidaacast/patch_support_compact.py"], check=True)
_sp.run(["python3", "/mnt/user/appdata/vidaacast/patch_docs_update.py"], check=True)
_sp.run(["python3", "/mnt/user/appdata/vidaacast/patch_brand_vidaacast.py"], check=True)
print("=== TOUTES LES AMÉLIORATIONS APPLIQUÉES AVEC SUCCÈS ===")
