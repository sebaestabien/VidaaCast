p = "/mnt/user/appdata/vidaacast/core/dashboard.html"
h = open(p, encoding="utf-8").read()

# 1. Ajouter le bouton d'onglet "ℹ️ À propos" juste après "📖 Guide"
old_guide_btn = '<button type="button" class="sidee-tab" id="tabGuideBtn"><span class="guide-dot" id="guideDot"></span><span id="tabGuideLabel">📖 Guide</span></button>'
new_about_btn = old_guide_btn + '\n      <button type="button" class="sidee-tab" id="tabAboutBtn"><span class="guide-dot" id="aboutDot"></span><span id="tabAboutLabel">ℹ️ À propos</span></button>'

if 'id="tabAboutBtn"' not in h:
    h = h.replace(old_guide_btn, new_about_btn, 1)

# 2. Ajouter le panneau #panelAbout juste avant <div class="utilities">
about_panel = '''    <section id="panelAbout" hidden>
      <div class="section-head"><h2 id="aboutMainTitle">ℹ️ À propos du projet & Crédits</h2></div>
      <div id="aboutContentBox" style="display:grid;gap:14px;"></div>
    </section>
    <div class="utilities">'''

if 'id="panelAbout"' not in h:
    h = h.replace('    <div class="utilities">', about_panel, 1)

open(p, "w", encoding="utf-8").write(h)

h = open(p, encoding="utf-8").read()

about_js = '''  <script>
    (function() {
      const ABOUT_DATA = {
        fr: {
          tab: "ℹ️ À propos",
          title: "ℹ️ À propos de Sidee & de l'Édition Unraid par Sebee",
          cards: [
            {
              t: "💙 Le projet original : Sidee (Empi9245 — Licence MIT)",
              b: "<b>Sidee</b> est un logiciel libre créé par <b>Empi9245</b> et les contributeurs Sidee avec une philosophie simple : <i>« Votre TV, votre liberté »</i>.<br>• <b>Contrôle 100 % local :</b> Découverte réseau, appairage sécurisé par code PIN et dialogue direct avec les téléviseurs <b>Hisense / VIDAA OS</b> via le protocole interne MQTT/TLS, sans dépendre d'un compte cloud tiers.<br>• <b>Installation simplifiée :</b> Permet d'ajouter des tuiles d'applications web HTML5 directement sur l'écran d'accueil de la TV sans manipulation complexe."
            },
            {
              t: "🚀 Les évolutions de cette Édition Unraid — Développée par Sebee",
              b: "Ce projet reprend le cœur open-source de <b>Sidee</b> (sous licence MIT) et a été entièrement adapté et enrichi par <b>Sebee</b> en une solution complète clé en main pour serveur <b>Unraid</b> :<br>• <b>Conteneur Docker natif Unraid :</b> Fonctionnement en réseau isolé (<code>sidee_net</code>), gestion des variables <code>SIDEE_KEY</code> et <code>SIDEE_HOST</code>, QR code pointant directement vers l'IP locale du NAS et scripts automatisés de mise à jour et restauration.<br>• <b>Interface Mode Sombre & Thèmes :</b> Mode sombre permanent reposant avec <b>4 thèmes de couleurs dynamiques</b>, bandeau supérieur dégradé et journal d'activité harmonisé.<br>• <b>Traduction multilingue intégrale :</b> Interface traduite en <b>5 langues</b> (Français, Anglais, Espagnol, Allemand, Italien).<br>• <b>Applications personnalisées & Favoris :</b> Sauvegarde persistante des favoris sur le serveur, test d'accessibilité d'URL en direct (<code>🔍 Tester</code>) et prévisualisation instantanée des icônes HTTPS.<br>• <b>Gestion complète des tuiles :</b> Liste des tuiles installées sur la TV avec lancement et suppression à distance.<br>• <b>Télécommande Virtuelle VIDAA :</b> Pilotage complet de la TV (croix directionnelle, volume, chaînes, multimédia et pavé numérique 0–9) depuis PC ou smartphone.<br>• <b>Guide interactif intégré :</b> Documentation complète, dépannage et liste des téléviseurs compatibles directement accessibles dans l'interface."
            },
            {
              t: "📜 Licence & Respect du projet d'origine",
              b: "Cette édition respecte intégralement les termes de la <b>licence MIT</b> d'origine (<i>Copyright © 2026 Sidee contributors</i>). Le projet initial ainsi que le lien de soutien officiel de son auteur restent préservés en bas de page."
            }
          ]
        },
        en: {
          tab: "ℹ️ About",
          title: "ℹ️ About Sidee & the Unraid Edition by Sebee",
          cards: [
            {
              t: "💙 The Original Project: Sidee (Empi9245 — MIT License)",
              b: "<b>Sidee</b> is an open-source tool created by <b>Empi9245</b> and Sidee contributors built around a clear motto: <i>“Your TV, your freedom.”</i><br>• <b>100% Local Control:</b> Local network discovery, secure PIN pairing, and direct MQTT/TLS communication with <b>Hisense / VIDAA OS</b> TVs with zero cloud dependency.<br>• <b>Effortless Tile Installation:</b> Adds custom HTML5 web-app tiles straight to the TV launcher without complex setup."
            },
            {
              t: "🚀 Enhancements in this Unraid Edition — Developed by Sebee",
              b: "Building upon <b>Sidee</b>'s open-source core (under the MIT License), this edition was adapted and enhanced by <b>Sebee</b> into a full-featured, turnkey solution for <b>Unraid</b> servers:<br>• <b>Native Unraid Docker Container:</b> Isolated bridge networking (<code>sidee_net</code>), persistent <code>SIDEE_KEY</code> and <code>SIDEE_HOST</code> variables, local NAS QR code generation, and one-click update/restore scripts.<br>• <b>Permanent Dark Mode & Dynamic Themes:</b> Eye-friendly dark interface with <b>4 accent color themes</b>, gradient top header, and unified activity log.<br>• <b>Full Multilingual Support:</b> Translated into <b>5 languages</b> (French, English, Spanish, German, Italian).<br>• <b>Custom Apps & Persistent Favorites:</b> Server-side saved favorites, live URL reachability check (<code>🔍 Test</code>), and instant HTTPS icon preview.<br>• <b>Full Tile Management:</b> View, launch, and remove installed TV tiles remotely.<br>• <b>Virtual VIDAA Remote Control:</b> Full TV remote (D-pad, volume, channels, media playback, and 0–9 numpad) from desktop or mobile.<br>• <b>Built-in Interactive Guide:</b> Complete step-by-step instructions, FAQ, and compatible TV lineup."
            },
            {
              t: "📜 License & Attribution",
              b: "This edition fully complies with the original <b>MIT License</b> (<i>Copyright © 2026 Sidee contributors</i>). The original project credit and official creator support badge remain preserved in the footer."
            }
          ]
        }
      };

      function setAboutState(isOpen) {
        const pa = document.getElementById("panelAbout");
        const ba = document.getElementById("tabAboutBtn");
        const dot = document.getElementById("aboutDot");
        if (pa) pa.hidden = !isOpen;
        if (ba) ba.classList.toggle("active", isOpen);
        if (dot) dot.classList.toggle("open", isOpen);
      }

      function renderAbout() {
        const lang = window.currentLang || localStorage.getItem("sidee_lang") || "fr";
        const a = ABOUT_DATA[lang] || ABOUT_DATA.fr;
        const lbl = document.getElementById("tabAboutLabel");
        if (lbl) lbl.textContent = a.tab;
        const title = document.getElementById("aboutMainTitle");
        if (title) title.textContent = a.title;
        const box = document.getElementById("aboutContentBox");
        if (box) {
          box.innerHTML = a.cards.map(c =>
            '<article class="panel" style="padding:18px 20px;display:grid;gap:8px;">' +
            '<h3 style="margin:0;font-size:15px;color:var(--accent, #38bdf8);">' + c.t + '</h3>' +
            '<p style="margin:0;font-size:13.5px;line-height:1.6;color:var(--muted);">' + c.b + '</p>' +
            '</article>'
          ).join("");
        }
      }

      const bAbout = document.getElementById("tabAboutBtn");
      if (bAbout) {
        bAbout.onclick = () => {
          const pa = document.getElementById("panelAbout");
          const willOpen = pa ? pa.hidden : true;
          if (willOpen) {
            ["tabCatalogBtn", "tabCustomBtn", "tabManageBtn", "tabRemoteBtn", "tabGuideBtn"].forEach(id => {
              const b = document.getElementById(id);
              if (b) b.classList.remove("active");
            });
            ["panelCatalog", "panelCustom", "panelManage", "panelRemote", "panelGuide"].forEach(id => {
              const p = document.getElementById(id);
              if (p) p.hidden = true;
            });
            ["guideDot", "remoteDot"].forEach(id => {
              const d = document.getElementById(id);
              if (d) d.classList.remove("open");
            });
            setAboutState(true);
          } else {
            setAboutState(false);
            if (typeof linked !== "undefined" && linked) {
              const bCat = document.getElementById("tabCatalogBtn");
              const pCat = document.getElementById("panelCatalog");
              if (bCat) bCat.classList.add("active");
              if (pCat) pCat.hidden = false;
            }
          }
        };
      }

      ["tabCatalogBtn", "tabCustomBtn", "tabManageBtn", "tabRemoteBtn", "tabGuideBtn"].forEach(id => {
        const b = document.getElementById(id);
        if (b) b.addEventListener("click", () => setAboutState(false));
      });

      renderAbout();
      setAboutState(false);
      const sel = document.getElementById("langSelect");
      if (sel) sel.addEventListener("change", () => setTimeout(renderAbout, 50));
    })();
  </script>
</body>'''

if "ABOUT_DATA" not in h:
    h = h.replace("</body>", about_js, 1)

open(p, "w", encoding="utf-8").write(h)
print("OK Onglet À propos ajouté avec voyant vert/rouge")
