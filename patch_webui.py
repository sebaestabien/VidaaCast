import re

p = "/mnt/user/appdata/vidaacast/core/webui.py"
with open(p, "r", encoding="utf-8") as f:
    s = f.read()

s = s.replace("ACCESS_KEY = secrets.token_urlsafe(16)", 'ACCESS_KEY = os.environ.get("SIDEE_KEY") or secrets.token_urlsafe(16)').replace("host = _local_ip(tv_host)", 'host = os.environ.get("SIDEE_HOST") or _local_ip(tv_host)')

routes = '''            elif parts.path == "/api/qr":
                target_url = str(data.get("url", "")).strip()
                if not target_url:
                    self._json({"ok": False, "error": "Missing URL"})
                    return
                self._json({"ok": True, "qr": qr_image(target_url)})
            elif parts.path == "/api/remote/key":
                sess = client.Session.load()
                key_code = str(data.get("key", "")).strip()
                if not key_code:
                    self._json({"ok": False, "error": "Touche manquante"})
                    return
                def op_key(c, topics):
                    remote_topic = topics["ui"].replace("ui_service", "remote_service") + "actions/sendkey"
                    c.publish(remote_topic, key_code)
                    import time as _t; _t.sleep(0.15)
                client.run_with_session(op_key, sess.host)
                self._json({"ok": True, "key": key_code})
            elif parts.path == "/api/install":
                try:
                    result = self._install(data)
                except client.AuthError as e:
                    self._json({"ok": False, "error": str(e),
                                "needs_pairing": e.kind in
                                ("none", "rejected", "expired", "corrupt", "needs_pairing")})
                    return
                self._json(result)
            elif parts.path == "/api/tiles/list":
                sess = client.Session.load()
                tiles = []
                for a in client.list_tiles(sess):
                    if isinstance(a, dict):
                        ids = client.tile_ids(a)
                        addrs = client.tile_addresses(a)
                        tiles.append({"app_id": ids if ids else "", "name": a.get("Title") or a.get("appName") or a.get("name") or (ids if ids else "Inconnu"), "url": addrs if addrs else ""})
                self._json({"ok": True, "tiles": tiles})
            elif parts.path == "/api/tiles/launch":
                sess = client.Session.load()
                client.launch_tile(sess, str(data.get("app_id", "")), str(data.get("name", "")), str(data.get("url", "")))
                self._json({"ok": True})
            elif parts.path == "/api/tiles/delete":
                sess = client.Session.load()
                aid, nm, ur = str(data.get("app_id", "")).strip(), str(data.get("name", "")).strip(), str(data.get("url", "")).strip()
                def op_del(c, topics):
                    c.publish(topics["ui"] + "actions/uievent", json.dumps({"type": "app_uninstall", "app_info": {"Title": nm, "StoreType": 99, "mediaId": aid, "Id": aid, "URL": ur}}))
                    import time as _t; _t.sleep(3)
                client.run_with_session(op_del, sess.host)
                self._json({"ok": True})'''

old_r = '''            elif parts.path == "/api/install":
                try:
                    result = self._install(data)
                except client.AuthError as e:
                    self._json({"ok": False, "error": str(e),
                                "needs_pairing": e.kind in
                                ("none", "rejected", "expired", "corrupt", "needs_pairing")})
                    return
                self._json(result)'''

s = s.replace(old_r, routes, 1)

cust = '''    def _install(self, data: dict) -> dict:
        key = data.get("app", "")
        if key == "custom":
            name = str(data.get("name", "")).strip()
            url = str(data.get("url", "")).strip()
            image = str(data.get("image", "")).strip() or "https://githubusercontent.com"
            if not name or not url:
                return {"ok": False, "error": "Nom et URL requis"}
            slug = re.sub(r"[^a-z0-9]+", "_", name.lower()).strip("_") or "app"
            p = {"name": name, "app_id": ("custom_" + slug)[:32], "url": url, "image": image}
        else:'''

s = s.replace('''    def _install(self, data: dict) -> dict:
        key = data.get("app", "")''', cust, 1)

s = s.replace('            p = presets.get(key)', '            p = presets.get(key)', 1)
s = s.replace('''        else:
            p = presets.get(key)
            if not p:''', '''        else:
            p = presets.get(key)
            if not p:''', 1)

# Indentation du bloc else dans _install
lines = s.splitlines()
out = []
in_else = False
for line in lines:
    if line.strip() == 'else:' and out and 'app_id": ("custom_"' in out[-1]:
        in_else = True
        out.append(line)
        continue
    if in_else:
        if line.startswith('        _validate_preset(p)'):
            in_else = False
            out.append(line)
        else:
            out.append('    ' + line if line.startswith('        ') else line)
    else:
        out.append(line)

with open(p, "w", encoding="utf-8") as f:
    f.write("\n".join(out) + "\n")
print("OK webui.py")
