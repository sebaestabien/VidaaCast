import re

p = "/mnt/user/appdata/vidaacast/core/dashboard.html"
h = open(p, encoding="utf-8").read()

# 1. Supprimer les surcharges CSS de .dpad-grid et .dpad-corner-btn pour retrouver le D-Pad compact d origine
h = re.sub(
    r'\s*\.dpad-grid \{\s*position: relative;.*?\.dpad-corner-btn \{[^}]+\}',
    '',
    h,
    flags=re.DOTALL
)

# 2. Replacer Sources à gauche de Power et Menu à droite de Power sur la même rangée
current_block = '''        <div class="remote-row" style="justify-content:center;">
          <button type="button" class="r-btn power" data-rkey="KEY_POWER" title="Marche / Arrêt">⏻</button>
        </div>
        <div class="dpad-grid">
          <button type="button" class="r-btn dpad-corner-btn" data-rkey="KEY_SOURCES" title="Sources HDMI">📺 Sources</button>
          <button type="button" class="dpad-btn" data-rkey="KEY_UP" aria-label="Haut">▲</button>
          <button type="button" class="r-btn dpad-corner-btn" data-rkey="KEY_MENU" title="Menu TV">⚙️ Menu</button>'''

target_block = '''        <div class="remote-row">
          <button type="button" class="r-btn" data-rkey="KEY_SOURCES" title="Sources HDMI">📺 Sources</button>
          <button type="button" class="r-btn power" data-rkey="KEY_POWER" title="Marche / Arrêt">⏻</button>
          <button type="button" class="r-btn" data-rkey="KEY_MENU" title="Menu TV">⚙️ Menu</button>
        </div>
        <div class="dpad-grid">
          <div></div>
          <button type="button" class="dpad-btn" data-rkey="KEY_UP" aria-label="Haut">▲</button>
          <div></div>'''

if current_block in h:
    h = h.replace(current_block, target_block, 1)

open(p, "w", encoding="utf-8").write(h)
print("OK Rangée supérieure [Sources | Power | Menu] et D-Pad d origine restaurés !")
