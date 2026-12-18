// Language switcher: go to the same section in the other language. Without JS the links still work (top of the page).
for (const link of document.querySelectorAll(".langs a")) {
  link.addEventListener("click", () => {
    let current = null;  // last section whose top is above the header line (plain loop: works on older phones too)
    for (const section of document.querySelectorAll("main > section")) {
      if (section.getBoundingClientRect().top <= 80) current = section;
    }
    if (current && current.id !== "hero") link.hash = current.id;
  });
}
