// The pages work without this. It folds the side menu, filters rules and steps through the home page.
"use strict";
const all = (selector, from = document) => [...from.querySelectorAll(selector)];
document.documentElement.classList.add("js");

const side = document.querySelector(".side");
if (side && matchMedia("(max-width: 860px)").matches) side.open = false;

// Show only the rules that say must, should or may.
const tools = document.querySelector(".tools");
if (tools) {
  tools.hidden = false;
  const items = all("[data-words], .others li");
  const box = document.getElementById("q");
  const found = document.getElementById("found");
  const common = new Set("a an and are be can do does for get how i if in is it of on or should the to what when which with".split(" "));
  const text = new Map(items.map((item) => [item, item.textContent.toLowerCase()]));
  let word = "";
  const show = () => {
    const query = box ? box.value.toLowerCase().trim() : "";
    const wanted = query.split(/[^a-z0-9.]+/).filter((w) => w && !common.has(w));
    const says = (item) => !word || (item.dataset.words || "").split(" ").includes(word);
    const id = /^[a-z]\d+$/.test(query) ? query : "";
    const has = (item, w) => id ? item.querySelector("b")?.textContent.toLowerCase() === id : text.get(item).includes(w);
    let shown = items.filter((item) => says(item) && wanted.every((w) => has(item, w)));
    let loose = false;
    if (!shown.length && wanted.length > 1) {
      shown = items.filter((item) => says(item) && wanted.some((w) => has(item, w)));
      loose = shown.length > 0;
    }
    const keep = new Set(shown);
    for (const item of items) item.hidden = !keep.has(item);
    for (const section of all("main.all > section")) section.hidden = !all("li", section).some((item) => !item.hidden);
    if (found) {
      found.textContent = !query && !word ? "" : !shown.length ? "Nothing found. Try one word, such as pill, gap or alert."
        : loose ? `Nothing has all of those words. ${shown.length} have one of them.` : `${shown.length} found.`;
    }
  };
  tools.addEventListener("click", (event) => {
    const button = event.target.closest("[data-show]");
    if (!button) return;
    word = button.dataset.show;
    for (const other of all("[data-show]", tools)) other.setAttribute("aria-pressed", other === button);
    show();
  });
  if (box) {
    box.value = new URLSearchParams(location.search).get("q") || "";
    box.addEventListener("input", () => {
      history.replaceState(null, "", box.value ? "?q=" + encodeURIComponent(box.value) : location.pathname);
      show();
    });
    show();
  }
  // A link to a rule that the filter hides shows every rule again.
  addEventListener("hashchange", () => {
    const target = document.getElementById(decodeURIComponent(location.hash.slice(1)));
    if (target && target.hidden) {
      tools.querySelector('[data-show=""]').click();
      target.scrollIntoView();
    }
  });
}

// One note at a time on the home page.
const notes = all(".note");
if (notes.length) {
  const spots = all(".spot");
  let at = Math.max(0, notes.findIndex((note) => "#" + note.id === location.hash));
  const show = (next) => {
    at = (next + notes.length) % notes.length;
    notes.forEach((note, i) => note.classList.toggle("shown", i === at));
    spots.forEach((spot, i) => (i === at ? spot.setAttribute("aria-current", "true") : spot.removeAttribute("aria-current")));
  };
  spots.forEach((spot, i) => spot.addEventListener("click", (event) => {
    event.preventDefault();
    show(i);
  }));
  document.querySelector(".notes").setAttribute("aria-live", "polite");
  document.querySelector(".step").hidden = false;
  all("[data-step]").forEach((button) => button.addEventListener("click", () => show(at + Number(button.dataset.step))));
  show(at);
}
