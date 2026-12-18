// `/` only: send the visitor to their language. Static hosting has no Accept-Language, so the browser decides.
// Without JS the page shows three links instead.
const supported = ["hy", "ru", "en"];
const wanted = (navigator.languages || [navigator.language || ""]).map((l) => l.slice(0, 2).toLowerCase());
const lang = wanted.find((l) => supported.includes(l)) || "hy";
location.replace(`./${lang}/`);
