  <script>
    (function() {
      const savedTheme = localStorage.getItem("sidee_theme") || (window.matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light");
      const savedAccent = localStorage.getItem("sidee_accent") || "blue";
      function setTheme(t) {
        document.documentElement.setAttribute("data-theme", t);
        localStorage.setItem("sidee_theme", t);
        const btn = document.getElementById("themeToggleBtn");
        if (btn) btn.textContent = t === "dark" ? "☀️" : "🌙";
      }
      function setAccent(c) {
        document.documentElement.setAttribute("data-accent", c);
        localStorage.setItem("sidee_accent", c);
        document.querySelectorAll(".accent-dot").forEach(d => d.classList.toggle("active", d.dataset.color === c));
      }
      setTheme(savedTheme);
      setAccent(savedAccent);
      const btn = document.getElementById("themeToggleBtn");
      if (btn) btn.addEventListener("click", () => setTheme(document.documentElement.getAttribute("data-theme") === "dark" ? "light" : "dark"));
      document.querySelectorAll(".accent-dot").forEach(d => d.addEventListener("click", () => setAccent(d.dataset.color)));
    })();
  </script>
</body>
