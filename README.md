<p align="center">
  <img src="assets/vidaacast-logo.png" alt="VidaaCast Logo" width="140"/>
</p>

<h1 align="center">VidaaCast — Unraid Edition</h1>

<p align="center">
  <b>Pilotage 100 % local, installation de tuiles d'applications HTML5 et télécommande virtuelle pour téléviseurs Hisense / VIDAA Smart OS.</b><br/>
  <i>100% local control, HTML5 web-app tile installer and virtual remote for Hisense / VIDAA Smart TVs.</i>
</p>

<p align="center">
  <a href="https://://ko-fi.com/sebee"><img src="https://img.shields.io/badge/Ko--fi-Soutenir%20VidaaCast-F16061?style=for-the-badge&logo=ko-fi&logoColor=white" alt="Support on Ko-fi"/></a>
  <img src="https://img.shields.io/badge/Docker-Unraid%20Ready-2496ED?style=for-the-badge&logo=docker&logoColor=white" alt="Docker Unraid"/>
  <img src="https://img.shields.io/badge/License-MIT-green?style=for-the-badge" alt="MIT License"/>
</p>

---

## ✨ Fonctionnalités principales (Unraid Edition by Sebee)

* **🐳 Intégration Docker Unraid clé en main :** Image prête à l'emploi (`ghcr.io/sebaestabien/vidaacast:latest`), détection automatique du port WebUI dans les QR codes et template XML dédié.
* **📱 Télécommande virtuelle VIDAA complète :** Croix directionnelle, pavé numérique, contrôles média, **7 thèmes de couleurs dégradés** au choix et **mode plein écran mobile** accessible par QR code dédié.
* **📦 Catalogue unifié Applications & Docker :** 16 applications auto-hébergées préconfigurées par catégories (Jellyfin, Plex, Emby, Immich, Home Assistant, Nextcloud, Audiobookshelf, etc.), gestion des tuiles installées, favoris persistants et historique automatique des IP TV.
* **🌙 Interface moderne & multilingue :** Mode sombre permanent avec 4 thèmes dynamiques (Ambre, Bleu électrique, Émeraude, Violet) et traduction intégrale en **5 langues** (Français, Anglais, Espagnol, Allemand, Italien).
* **🔒 100 % local & sans cloud :** Découverte réseau locale, appairage sécurisé par code PIN à 4 chiffres sur la TV et dialogue direct MQTT/TLS sur le port `36669`.

---

## 🚀 Installation sur Unraid

### Méthode 1 : Via le template XML Unraid
1. Dans Unraid, allez dans **Docker → Add Container** (ou utilisez le template `unraid-template/VidaaCast.xml`).
2. Configurez :
   * **Repository :** `ghcr.io/sebaestabien/vidaacast:latest`
   * **WebUI Port :** `8787` (ou le port de votre choix)
   * **SIDEE_KEY :** Définissez votre mot de passe secret d'accès
   * **SIDEE_HOST :** L'adresse IP locale de votre serveur Unraid (ex. `192.168.1.19`)
3. Cliquez sur **Apply** et ouvrez `http://<IP_UNRAID>:8787/?key=<VOTRE_CLE>`.

### Méthode 2 : Docker CLI
```bash
docker run -d \
  --name VidaaCast \
  -p 8787:8787 \
  -e SIDEE_KEY="VotreCleSecrete123" \
  -e SIDEE_HOST="192.168.1.19" \
  --restart unless-stopped \
  ghcr.io/sebaestabien/vidaacast:latest
```

---

## 📺 Téléviseurs compatibles

* **Système requis :** Téléviseurs équipés de **VIDAA Smart OS** (**VIDAA U6, U7, U8 et U9+**) avec appairage PIN réseau et support des tuiles web HTML5.
* **Gammes Hisense compatibles (2022 – 2026) :** Séries Mini-LED, QLED, OLED et Laser TV sous VIDAA (incluant U7S Pro, U7Q / U7Q Pro, U8Q, UR8S, UR9S, E7 Pro / E7Q Pro, E8S, U7SE, A7S, A85Q, CanvasTV S7, DécoTV S5 et séries antérieures U6/U7/U8/A6/A7).
* **Autres marques VIDAA :** Modèles européens **Toshiba**, **Loewe / We. by Loewe**, **Schneider**, **Nordmende**, **Element** et **Akai** sous VIDAA OS récent.
* **Non compatibles :** Téléviseurs fonctionnant sous Google TV, Android TV, Fire TV ou Roku TV.

---

## 💙 Crédits & Licence (MIT)

**VidaaCast** est une évolution dédiée à Unraid basée sur le projet libre original **[Sidee](https://://github.comEmpi9245/Sidee)** créé par **Empi9245** et ses contributeurs, distribué sous **licence MIT** (`LICENSE`).
