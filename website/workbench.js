// The workbench. Its limits come from tokens/, through the data at the foot of the page.
"use strict";
const { ratio, themes } = JSON.parse(document.getElementById("data").textContent);
const $ = (id) => document.getElementById(id);
const value = (token) => token.$value;
const round = (n, places = 1) => Number(n.toFixed(places));

// Fills in one result: its number, whether it passes, and its place on a scale.
function result(id, number, { pass, at, from, to, end } = {}) {
  const box = $(id);
  box.querySelector("strong").textContent = number;
  if (pass === undefined) return;
  box.classList.toggle("miss", !pass);
  box.querySelector("b").textContent = pass ? "Passes" : "Outside the rule";
  const scale = box.querySelector(".scale");
  if (!scale) return;
  const share = (n) => Math.min(100, Math.max(0, (n / end) * 100)) + "%";
  scale.querySelector("i").style.left = share(from);
  scale.querySelector("i").style.width = share(to - from);
  scale.querySelector("u").style.left = share(at);
}

const near = (n, low, high) => n >= low - 0.005 && n <= high + 0.005;

function elbow() {
  const [W, H, outer, inner] = ["ew", "eh", "eo", "ei"].map((id) => Number($(id).value));
  const R = W * outer, r = R * inner, x = 70, y = 70, top = y + H, right = x + W, foot = 490;
  const cut = Math.max(foot - 94, y + R + 8, top + r + 8);
  $("e-arm").setAttribute("d", `M${x} ${cut}V${y + R}A${R} ${R} 0 0 1 ${x + R} ${y}H500V${top}H${right + r}A${r} ${r} 0 0 0 ${right} ${top + r}V${cut}Z`);
  $("e-rest").setAttribute("d", `M508 ${y}H716V${top}H508Z`);
  $("e-below").setAttribute("d", `M${x} ${cut + 8}H${right}V${foot}H${x}Z`);
  const reach = Math.min(R * 0.707, W / 2), o = R * 0.293, n = r * 0.293;
  $("e-radius").setAttribute("d", `M${x + o} ${y + o}l${reach} ${reach}`);
  $("e-marks").setAttribute("d", `M${x} 508H${right}M${x} 500V516M${right} 500V516M${right + n} ${top + n}L${right + r} ${top + r}`);
  const write = (id, px, py, text) => {
    if (px) $(id).setAttribute("x", px);
    if (py) $(id).setAttribute("y", py);
    $(id).textContent = text;
  };
  write("e-tw", x + W / 2, 0, `Bar width ${W}`);
  write("e-th", 0, top + 28, `Bar height ${H}`);
  write("e-to", x + 10, cut - 14, W < 110 ? "" : `Outer ${round(R)}`);
  write("e-ti", right + r + 12, top + r + 14 + (top + r < top + 30 ? 30 : 0), `Inner curve ${round(r)}`);
  const low = value(ratio.elbow["bar-width-min"]), high = value(ratio.elbow["bar-width-max"]);
  const least = value(ratio.elbow["outer-curve-min"]), most = value(ratio.elbow["outer-curve-max"]);
  const times = W / H;
  result("c-g9", `${times.toFixed(1)} times`, { pass: times >= low && times <= high, at: times, from: low, to: high, end: 12 });
  result("c-g2", outer.toFixed(2), { pass: near(outer, least, most), at: outer, from: least, to: most, end: 1 });
  result("c-g3", inner.toFixed(2), { pass: near(inner, 0.38, 0.62), at: inner, from: 0.38, to: 0.62, end: 1 });
  $("e-code").textContent = `bar width    ${W}\nbar height   ${H}\nouter curve  ${round(R)}\ninner curve  ${round(r)}`;
  for (const button of document.querySelectorAll("[data-elbow]")) {
    button.setAttribute("aria-pressed", button.dataset.elbow === [W, H, outer, inner].join(","));
  }
}

function gaps() {
  const n = Number($("gn").value), w = Number($("gw").value);
  const block = (x, y, width, height, color) => `<rect x="${x}" y="${y}" width="${width}" height="${height}" fill="${color}"/>`;
  const W = 130, H = 24, x = 30, y = 30;
  const bar = (top, parts) => {
    let at = x + W + 90 + n;
    return parts.map(([width, color], i) => {
      const size = i === parts.length - 1 ? 704 - at : width;
      const piece = block(at, top, size, H, color);
      at += size + n;
      return piece;
    }).join("");
  };
  const second = y + 70 + w;
  let drawing = `<path d="M${x} ${y}V${y + 5}A65 65 0 0 0 ${x + 65} ${y + 70}H${x + W + 90}V${y + 70 - H}H${x + W + 32}A32 32 0 0 1 ${x + W} ${y + 14}V${y}Z" fill="#FFCC66"/>`
    + bar(y + 70 - H, [[190, "#FF9966"], [60, "#CC6699"], [0, "#CC99CC"]])
    + `<path d="M${x} ${second + 80}V${second + 65}A65 65 0 0 1 ${x + 65} ${second}H${x + W + 90}V${second + H}H${x + W + 32}A32 32 0 0 0 ${x + W} ${second + H + 32}V${second + 80}Z" fill="#CC99CC"/>`
    + bar(second, [[90, "#FFCC66"], [0, "#FF9966"]]);
  let down = second + 80 + n;
  for (const color of ["#FF9900", "#FF9966", "#FF9966"]) {
    drawing += block(x, down, W, 44, color);
    down += 44 + n;
  }
  drawing += block(x, down, W, Math.max(0, 420 - down), "#CC6699");
  const left = x + W + 40, wide = (704 - left - w) / 2;
  for (const column of [0, 1]) {
    for (let row = 0; row < 4; row++) drawing += block(left + column * (wide + w), second + H + 40 + row * (40 + n), wide, 40, column ? "#9999CC" : "#CC99CC");
  }
  $("g-draw").innerHTML = drawing;
  const low = value(ratio["gap-wide-min"]), high = value(ratio["gap-wide-max"]);
  result("c-s1", `${(w / n).toFixed(1)} times`, { pass: w / n >= low && w / n <= high, at: w / n, from: low, to: high, end: 6 });
}

function text() {
  const [width, height, mm, distance] = ["tw", "th", "tm", "td"].map((id) => Number($(id).value));
  if (!(width > 0 && height > 0 && mm > 0 && distance > 0)) return;
  const perMm = width / mm, least = (distance * 1000 / 229) * perMm, good = (distance * 1000 / 172) * perMm, touch = 8 * perMm;
  const font = (cap) => cap / 0.859; // Antonio's capitals, as a share of its font size (T1)
  const size = (cap) => `${round(cap / perMm)} mm. In Antonio, a font size of ${round(font(cap), 0)} pixels.`;
  const say = (id, number, words) => {
    result(id, number);
    if (words) $(id).lastElementChild.textContent = words;
  };
  say("c-least", `${round(least, 0)} px`, size(least));
  say("c-good", `${round(good, 0)} px`, size(good));
  const title = ["title-classic-min", "title-classic-max"].map((k) => round(height * value(ratio.text[k]), 0));
  say("c-title", `${title.join(" to ")} px`, `6 to 7% of the height in the classic look. In the Picard look, 3 to 4%: ${round(height * 0.03, 0)} to ${round(height * 0.04, 0)} pixels.`);
  say("c-touch", `${round(touch, 0)} px`);
  const pad = width * 0.05, cap = (title[0] + title[1]) / 2;
  const line = (y, px, color, words) => `<text x="${pad}" y="${y}" style="font:400 ${font(px)}px Antonio,sans-serif;fill:${color}">${words}</text>`;
  let y = pad + cap, drawing = line(y, cap, "#FF9900", "TITLE");
  y += good * 2.4;
  drawing += line(y, good, "#9999FF", "PREFERRED 19.5 °C");
  y += least * 2.4;
  drawing += line(y, least, "#9999FF", "SMALLEST 19.5 °C");
  y += least * 1.4;
  drawing += `<rect x="${pad}" y="${y}" width="${touch * 3}" height="${touch}" rx="${touch / 2}" fill="#FF9966"/>`;
  $("t-draw").setAttribute("viewBox", `0 0 ${width} ${height}`);
  $("t-draw").innerHTML = `<rect x="1" y="1" width="${width - 2}" height="${height - 2}" fill="none" stroke="#555" stroke-width="${width / 400}"/>` + drawing;
}

const light = (hex) => {
  const [r, g, b] = [1, 3, 5].map((i) => parseInt(hex.slice(i, i + 2), 16) / 255).map((c) => (c <= 0.04045 ? c / 12.92 : ((c + 0.055) / 1.055) ** 2.4));
  return 0.2126 * r + 0.7152 * g + 0.0722 * b;
};

function contrast(hex) {
  // Rounded down, as in the theme tables, so that 4.49 never reads as 4.5.
  const down = (n) => (Math.floor(n * 10) / 10).toFixed(1);
  const black = (light(hex) + 0.05) / 0.05, white = 1.05 / (light(hex) + 0.05);
  $("k-draw").style.setProperty("--c", hex);
  result("c-black", `${down(black)} to 1`, { pass: black >= 4.5 });
  result("c-white", `${down(white)} to 1`, { pass: white >= 4.5 });
  for (const id of ["c-black", "c-white"]) if ($(id).classList.contains("miss")) $(id).querySelector("b").textContent = "Too low";
  for (const button of $("k-colors").children) button.setAttribute("aria-pressed", button.dataset.hex === hex);
}

function palette(name) {
  $("k-colors").replaceChildren(...Object.entries(themes[name]).map(([color, hex]) => {
    const button = document.createElement("button"), chip = document.createElement("i");
    button.type = "button";
    button.dataset.hex = hex;
    chip.style.background = hex;
    button.append(chip, color);
    button.addEventListener("click", () => contrast(hex));
    return button;
  }));
  contrast(Object.values(themes[name])[0]);
}

for (const input of document.querySelectorAll(".knobs input")) {
  const run = { e: elbow, g: gaps, t: text }[input.id[0]];
  const update = () => {
    const output = input.parentElement.querySelector("output");
    if (output) output.textContent = input.step.startsWith("0.") ? Number(input.value).toFixed(2) : input.value;
    run();
  };
  input.addEventListener("input", update);
  update();
}
for (const button of document.querySelectorAll("[data-elbow]")) {
  button.addEventListener("click", () => {
    button.dataset.elbow.split(",").forEach((n, i) => {
      const input = $(["ew", "eh", "eo", "ei"][i]);
      input.value = n;
      input.dispatchEvent(new Event("input"));
    });
  });
}
for (const button of document.querySelectorAll("[data-copy]")) {
  button.addEventListener("click", async () => {
    try {
      await navigator.clipboard.writeText($(button.dataset.copy).textContent);
      button.textContent = "Copied";
    } catch {
      button.textContent = "Select the text and copy it";
    }
    setTimeout(() => (button.textContent = "Copy"), 2000);
  });
}
for (const form of document.querySelectorAll(".knobs")) form.addEventListener("submit", (event) => event.preventDefault());
$("kt").append(...Object.keys(themes).map((name) => new Option(name)));
$("kt").value = "TNG 2369";
$("kt").addEventListener("change", () => palette($("kt").value));
palette("TNG 2369");
