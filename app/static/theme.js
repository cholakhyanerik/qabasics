// Light / dark theme. A classic (blocking) script in <head>: it sets data-theme before the first paint, so there is
// no flash of the wrong theme. The visitor's choice is kept in localStorage; without a choice the system setting wins.
(() => {
  const root = document.documentElement;
  const system = matchMedia("(prefers-color-scheme: dark)");
  const saved = () => { try { return localStorage.getItem("theme"); } catch { return null; } };
  const apply = (theme) => {
    root.dataset.theme = theme;
    const button = document.querySelector(".theme");
    if (button) button.setAttribute("aria-pressed", String(theme === "dark"));
  };
  apply(saved() || (system.matches ? "dark" : "light"));
  system.addEventListener("change", (e) => { if (!saved()) apply(e.matches ? "dark" : "light"); });
  document.addEventListener("DOMContentLoaded", () => {
    const button = document.querySelector(".theme");
    if (!button) return;
    button.hidden = false;
    apply(root.dataset.theme);
    button.addEventListener("click", () => {
      const theme = root.dataset.theme === "dark" ? "light" : "dark";
      try { localStorage.setItem("theme", theme); } catch { /* private mode: the choice lasts for this page only */ }
      apply(theme);
    });
  });
})();
