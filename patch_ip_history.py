import re

p = "/mnt/user/appdata/vidaacast/core/dashboard.html"
h = open(p, encoding="utf-8").read()

h = re.sub(r'\s*<script>\s*\(function\(\)\s*\{\s*const STORAGE_KEY = "sidee_tv_ip_history";.*?</script>', '', h, flags=re.DOTALL)

ip_hist_js = r'''  <script>
    (function() {
      const STORAGE_KEY = "sidee_tv_ip_history";
      function loadHistory() {
        try {
          const raw = JSON.parse(localStorage.getItem(STORAGE_KEY) || "[]");
          return Array.isArray(raw) ? raw.filter(x => typeof x === "string" && /^[0-9]{1,3}(\.[0-9]{1,3}){3}$/.test(x)) : [];
        } catch (e) { return []; }
      }
      function saveIp(ip) {
        ip = (ip || "").trim();
        if (!ip || !/^[0-9]{1,3}(\.[0-9]{1,3}){3}$/.test(ip)) return;
        const list = [ip, ...loadHistory().filter(x => x !== ip)].slice(0, 6);
        localStorage.setItem(STORAGE_KEY, JSON.stringify(list));
        ensureHistoryUI(true);
      }
      function removeIp(ip) {
        const list = loadHistory().filter(x => x !== ip);
        localStorage.setItem(STORAGE_KEY, JSON.stringify(list));
        ensureHistoryUI(true);
      }
      function ensureHistoryUI(forceRedraw) {
        const body = document.querySelector(".manual-tv-body");
        const inp = document.getElementById("manualIp");
        if (!body || !inp) return;

        const list = loadHistory();
        if (list.length && (!inp.value || inp.value.includes(","))) {
          inp.value = list[0];
          const det = inp.closest("details");
          if (det && !det.dataset.autoOpened) {
            det.open = true;
            det.dataset.autoOpened = "1";
          }
        }

        let wrap = document.getElementById("ipHistoryWrap");
        if (!wrap) {
          wrap = document.createElement("div");
          wrap.id = "ipHistoryWrap";
          wrap.className = "ip-history-wrap";
          body.appendChild(wrap);
          forceRedraw = true;
        }
        if (forceRedraw) {
          if (!list.length) { wrap.innerHTML = ""; return; }
          wrap.innerHTML = '<span style="font-size:11.5px;color:#9ca3af;">🕒 Récentes :</span>' +
            list.map(ip =>
              '<span class="ip-chip" data-use-ip="' + ip + '"><span>' + ip + '</span>' +
              '<span class="ip-chip-del" data-del-ip="' + ip + '" title="Supprimer">×</span></span>'
            ).join("");
        }
      }

      document.addEventListener("click", (e) => {
        const del = e.target.closest("[data-del-ip]");
        if (del) { e.stopPropagation(); removeIp(del.dataset.delIp); return; }
        const chip = e.target.closest("[data-use-ip]");
        if (chip) {
          const inp = document.getElementById("manualIp");
          if (inp) { inp.value = chip.dataset.useIp; inp.dispatchEvent(new Event("input")); }
          return;
        }
        const btn = document.getElementById("btnFindIp");
        if (btn && (e.target === btn || btn.contains(e.target))) {
          const inp = document.getElementById("manualIp");
          if (inp) saveIp(inp.value);
        }
      });

      document.addEventListener("keydown", (e) => {
        if (e.target && e.target.id === "manualIp" && e.key === "Enter") {
          saveIp(e.target.value);
        }
      });

      setInterval(() => ensureHistoryUI(false), 500);
      ensureHistoryUI(true);
    })();
  </script>
</body>'''

h = h.replace("</body>", ip_hist_js, 1)
open(p, "w", encoding="utf-8").write(h)
print("OK Historique IP blindé contre les rechargements !")
