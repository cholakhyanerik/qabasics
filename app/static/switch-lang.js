// Language switcher: go to the same section in the other language. Without JS the links still work (top of the page).
for (const link of document.querySelectorAll(".langs a")) {
  link.addEventListener("click", () => {
    const section = [...document.querySelectorAll("main > section")].findLast((s) => s.getBoundingClientRect().top <= 80);
    if (section && section.id !== "hero") link.hash = section.id;
  });
}
