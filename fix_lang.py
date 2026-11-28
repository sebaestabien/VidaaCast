import json

p = "/mnt/user/appdata/vidaacast/core/dashboard.html"
with open(p, "r", encoding="utf-8") as f:
    h = f.read()

# Supprimer la ligne I18N tronquée si présente
if "const I18N =" in h:
    start = h.index("    const I18N =")
    h = h[:start] + "  </script>\n</body>\n</html>\n"

d1 = json.load(open("/mnt/user/appdata/vidaacast/i18n_part1.json", encoding="utf-8"))
d2 = json.load(open("/mnt/user/appdata/vidaacast/i18n_part2.json", encoding="utf-8"))
d1.update(d2)

code = "    const I18N = " + json.dumps(d1, ensure_ascii=False) + """;
    window.currentLang = localStorage.getItem("sidee_lang") || "fr";
    function sT(sel, val, htmlMode) { const el = document.querySelector(sel); if (el && val) { if (htmlMode) el.innerHTML = val; else el.textContent = val; } }
    function applyLanguage(lang) {
      window.currentLang = I18N[lang] ? lang : "fr";
      localStorage.setItem("sidee_lang", window.currentLang);
      const t = I18N[window.currentLang];
      if ($("langSelect")) $("langSelect").value = window.currentLang;
      sT(".eyebrow", t.eyebrow); sT("#pageTitle", t.pageTitle, true); sT(".intro-copy", t.introCopy, true);
      sT(".privacy b", t.privTitle); sT(".privacy span", t.privSub);
      sT("#phoneTitle", t.phoneTitle); sT(".phone-copy p:not(.phone-note)", t.phoneDesc); sT(".phone-note", t.phoneNote);
      sT("#setupTitle", t.setupTitle); sT("#setupMeta", t.setupMeta);
      sT("#stepFind h3", t.s1Title); if (!tv) sT("#tvname", t.tvname); sT("#btnFind span", t.btnFind);
      sT(".manual-tv summary", t.manSum); sT('label[for="manualIp"]', t.manLbl); sT("#manualHelp", t.manHelp); sT("#btnFindIp span", t.btnFindIp);
      sT("#stepPair h3", t.s2Title); sT("#pinHelp", t.pinHelp); sT("#btnRequest span", t.btnReq); sT('label[for="pin"]', t.pinLbl); sT("#btnPair span", t.btnPair);
      sT("#stepInstall h3", t.s3Title); sT("#stepInstall > p", t.s3Desc); if (typeof linked !== "undefined" && !linked) sT("#readyText", t.readyLock);
      sT("#tabCatalogBtn", t.tabCat); sT("#tabCustomBtn", t.tabCust); sT("#tabManageBtn", t.tabMan);
      sT("#catalogTitle", t.catTitle); sT("#panelCatalog .section-meta", t.catMeta);
      const fLbl = document.querySelector(".featured-label"); if (fLbl && fLbl.lastChild) fLbl.lastChild.textContent = t.featLbl;
      sT(".app-pill", t.nuvioPill); sT(".featured .app-description", t.nuvioDesc, true);
      const nNote = document.querySelector(".app-note"); if (nNote && nNote.lastChild) nNote.lastChild.textContent = t.nuvioNote;
      sT("#btnInstall span", t.btnNuvio); sT(".stremio-head small", t.stSub); sT(".stremio .app-description", t.stDesc, true);
      sT('label[for="stsrv"]', t.stLbl); sT("#stServerHelp", t.stHelp); sT("#btnInstallStremio span", t.btnStremio);
      sT(".jellyfin-head small", t.jfSub); sT(".jellyfin .app-description", t.jfDesc, true);
      sT('label[for="jfsrv"]', t.jfLbl); sT("#serverHelp", t.jfHelp); sT("#btnInstallJf span", t.btnJf);
      sT("#panelCustom h2", t.custTitle); sT('label[for="custName"]', t.custName); sT('label[for="custUrl"]', t.custUrl); sT('label[for="custIcon"]', t.custIcon); sT("#btnInstallCustom span", t.btnCust);
      sT("#panelManage h2", t.manTitle); sT("#btnRefreshTiles span", t.btnRef);
    }
    if ($("langSelect")) {
      $("langSelect").onchange = e => applyLanguage(e.target.value);
      applyLanguage(window.currentLang);
      setTimeout(() => applyLanguage(window.currentLang), 500);
    }
  </script>"""

h = h.replace("  </script>", code, 1)
with open(p, "w", encoding="utf-8") as f:
    f.write(h)
print("OK fix_lang")
