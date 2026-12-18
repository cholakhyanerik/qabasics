// `/` only: send the visitor to their language. Static hosting has no Accept-Language, so the browser decides.
// Armenian or Russian anywhere in the list wins (many browsers in Armenia list en-US first, and lessons are not in English).
// Without JS the page shows three links instead.
const wanted = (navigator.languages || [navigator.language || ""]).map((l) => l.slice(0, 2).toLowerCase());
const lang = wanted.find((l) => l === "hy" || l === "ru") || (wanted.includes("en") ? "en" : "hy");
location.replace(`./${lang}/`);
