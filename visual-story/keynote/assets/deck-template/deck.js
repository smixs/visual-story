/* Keynote deck runtime (zero external dependencies) */

const SLIDES = [
  {
    theme: "dark",
    kind: "cover",
    title: "Edge cache cuts <em>checkout p99</em> by 91%",
    lead: "From 420ms to 38ms across 14M monthly requests.",
    byline: [["Platform Engineering", "Live Architecture Talk"]],
    notes: "Open with the core claim and baseline proof. Let the audience absorb the delta before diving into the mechanism."
  },
  {
    theme: "light",
    kind: "dense",
    title: "Origin lookup <em>vs</em> edge cache",
    cols: [
      ["ORIGIN PATH", ["3 network hops per request", "420ms p99 under peak load"]],
      ["EDGE PATH", ["1 local read at edge PoP", "38ms p99 verified over 30 days"]]
    ],
    notes: "Contrast the current bottleneck against the target state with exact quantified numbers and zero hedging."
  },
  {
    theme: "light",
    hud: 1,
    title: "Three gates guard every deploy",
    steps: [
      "Lint copy and metrics deterministically",
      "Verify RGBA alpha and mobile GPU budget",
      "Inspect rendered frames at 1600x900"
    ],
    notes: "Walk through the three verification gates in order. Keep visible slide copy short while elaborating verbally."
  },
  {
    theme: "dark",
    kind: "closing",
    title: "Fast systems stay <em>simple</em>",
    lead: "38ms p99 latency · 99.98% cache hit rate · 30-day probe.",
    byline: [["Platform Engineering", "Q&A"]],
    notes: "Leave the closing proof metrics on screen during Q&A so the audience has a crisp reference frame."
  }
];

const deck = document.getElementById("deck");
const counter = document.getElementById("counter");
const progress = document.getElementById("progress");
const notes = document.getElementById("notes");
const notesText = document.getElementById("notes-text");
const help = document.getElementById("help");
const IMG = "images/";

function skyline(seed) {
  let s = seed * 9301 + 49297, bars = "";
  for (let i = 0; i < 90; i++) {
    s = (s * 9301 + 49297) % 233280;
    const h = 12 + Math.floor((s / 233280) * 88);
    bars += `<i style="--h:${h}%;--i:${i}"></i>`;
  }
  return `<div class="skyline" aria-hidden="true">${bars}</div>`;
}

function media(file, cap) {
  if (!file) return "";
  if (file.endsWith(".svg")) {
    const svg = (window.DIAGRAMS || {})[file];
    if (!svg) throw new Error(`diagram not inlined: ${file}`);
    return `<figure class="slide__media slide__media--diagram">${svg}</figure>`;
  }
  return `<figure class="slide__media"><img src="${IMG}${file}" alt="" loading="eager" decoding="async">${cap ? `<span class="cap">${cap}</span>` : ""}</figure>`;
}

function cols(list) {
  return `<div class="cols rise">${list.map(([head, items]) =>
    `<div class="cols__col"><h2 class="cols__head">${head}</h2><ul>${items.map(li => `<li>${li}</li>`).join("")}</ul></div>`).join("")}</div>`;
}

function table(t) {
  const head = t.head ? `<thead><tr>${t.head.map(c => `<th>${c}</th>`).join("")}</tr></thead>` : "";
  const body = `<tbody>${t.rows.map(r => `<tr>${r.map(c => `<td>${c}</td>`).join("")}</tr>`).join("")}</tbody>`;
  return `<table class="tbl rise">${head}${body}</table>`;
}

function grid(list) {
  return `<div class="grid rise">${list.map(([head, items]) =>
    `<div class="grid__cell"><h3 class="grid__head">${head}</h3><ul>${items.map(li => `<li>${li}</li>`).join("")}</ul></div>`).join("")}</div>`;
}

function textBlock(s) {
  let h = `<h1 class="slide__title rise">${s.title}</h1>`;
  if (s.formula) h += `<p class="formula rise">${s.formula}</p>`;
  if (s.lead) h += `<p class="slide__lead rise">${s.lead}</p>`;
  if (s.list) h += `<ul class="slide__list rise">${s.list.map(li => `<li>${li}</li>`).join("")}</ul>`;
  if (s.cols) h += cols(s.cols);
  if (s.table) h += table(s.table);
  if (s.grid) h += grid(s.grid);
  if (s.steps) h += `<ol class="steps rise">${s.steps.map(li => `<li><span>${li}</span></li>`).join("")}</ol>`;
  if (s.foot) h += `<p class="slide__foot rise">${s.foot}</p>`;
  if (s.joke) h += `<div class="joke rise"><b>${s.joke[0]}</b>${s.joke.slice(1).map(l => `<span>${l}</span>`).join("")}</div>`;
  if (s.byline) h += `<div class="byline rise">${s.byline.map(([a, b]) => `<span><b>${a}</b>${b}</span>`).join("")}</div>`;
  if (s.qr) h += `<div class="slide__qr rise">${s.qr.map(([f, t, u]) => `<a class="qr" href="https://${u}" target="_blank" rel="noopener"><img src="qr/${f}.svg" alt="QR: ${u}"><span>${t}</span></a>`).join("")}</div>`;
  return `<div class="slide__text">${h}</div>`;
}

function keepWords(html) {
  return html.replace(/<svg\b[\s\S]*?<\/svg>|(^|>)([^<]+)/g, (match, start, text) => text === undefined ? match : start + text.replace(/[^\s<>]*[-/][^\s<>]*/g, word => '<span class="whole-word">' + word + '</span>'));
}

function render() {
  deck.innerHTML = SLIDES.map((s, i) => {
    const wide = !s.kind && ((s.img || "").endsWith(".svg") || s.shot);
    const kind = s.kind ? ` slide--${s.kind}` : wide ? " slide--wide" : "";
    let inner;
    if (s.kind === "triptych") {
      inner = textBlock(s) + `<div class="triptych rise">` + s.panels.map(([f, t, d]) =>
        `<figure><div class="slide__media"><img src="${IMG}${f}" alt="" decoding="async"></div><figcaption><b>${t}</b>${d}</figcaption></figure>`).join("") + `</div>`;
    } else if (s.kind === "info") {
      inner = `<h2 class="visually-hidden">${s.title}</h2><figure class="slide__media slide__media--info"><img src="${IMG}${s.img}" alt="${s.title.replace(/<[^>]+>/g, "")}" decoding="async"></figure>`;
    } else if (wide) {
      inner = `<div class="slide__text"><h1 class="slide__title rise">${s.title}</h1>${s.shot && s.lead ? `<p class="slide__lead rise">${s.lead}</p>` : ""}</div>` + media(s.img);
    } else if (s.kind === "cover" || s.kind === "closing") {
      inner = media(s.img) + textBlock(s);
    } else {
      inner = textBlock(s) + media(s.img);
    }
    return `<section class="slide${kind}${s.qr ? " has-qr" : ""}" data-theme="${s.theme || "light"}"${s.hud ? ' data-hud="1"' : ""} data-i="${i}" aria-label="Slide ${i + 1}">${keepWords(inner)}</section>`;
  }).join("");
}

const slideDecodePromises = new WeakMap();
const fontsReady = document.fonts?.ready || Promise.resolve();
let current = -1;
let shown = -1;
let navigationToken = 0;

function decodeImage(image) {
  image.loading = "eager";
  const loaded = image.complete
    ? image.naturalWidth > 0
      ? Promise.resolve()
      : Promise.reject(new Error(`image failed: ${image.currentSrc || image.src}`))
    : new Promise((resolve, reject) => {
        image.addEventListener("load", resolve, { once: true });
        image.addEventListener("error", () => {
          reject(new Error(`image failed: ${image.currentSrc || image.src}`));
        }, { once: true });
      });

  return loaded.then(async () => {
    if (typeof image.decode !== "function") return;
    try {
      await image.decode();
    } catch (error) {
      if (image.naturalWidth === 0) throw error;
    }
  });
}

function prepareSlide(index) {
  const slide = deck.children[index];
  if (!slide) return Promise.resolve();
  if (!slideDecodePromises.has(slide)) {
    const images = [...slide.querySelectorAll("img")];
    const ready = Promise.all([
      fontsReady,
      ...images.map(decodeImage),
    ]).then(() => {
      slide.classList.add("is-prepared");
    });
    slideDecodePromises.set(slide, ready);
  }
  return slideDecodePromises.get(slide);
}

function preloadAround(index) {
  [-1, 1, 2].forEach((offset) => {
    const target = index + offset;
    if (target < 0 || target >= SLIDES.length) return;
    prepareSlide(target).catch((error) => console.error(error));
  });
}

function removeAfterTransition(slide) {
  let settled = false;
  const finish = (event) => {
    if (settled) return;
    if (event && (event.target !== slide || event.propertyName !== "opacity")) return;
    settled = true;
    slide.removeEventListener("transitionend", finish);
    slide.classList.remove("is-leaving");
  };

  slide.addEventListener("transitionend", finish);
  setTimeout(() => finish(), 560);
}

function commitSlide(index, back) {
  const slides = [...deck.children];
  const next = slides[index];
  const previous = shown >= 0 ? slides[shown] : null;
  const initial = shown < 0;

  slides.forEach((slide) => {
    if (slide !== previous && slide !== next) {
      slide.classList.remove("is-active", "is-leaving", "is-initial");
    }
  });

  slides.forEach((slide, slideIndex) => {
    const distance = slideIndex - index;
    if (distance < -1 || distance > 1) slide.classList.remove("is-prepared");
  });

  deck.classList.toggle("is-back", back);
  deck.classList.toggle(
    "is-info-transition",
    Boolean(previous?.classList.contains("slide--info") || next.classList.contains("slide--info")),
  );
  deck.dataset.theme = next.dataset.theme || "light";

  if (previous && previous !== next) {
    previous.classList.remove("is-active", "is-initial");
    previous.classList.add("is-leaving");
    removeAfterTransition(previous);
  }

  next.classList.remove("is-leaving");
  if (initial) next.classList.add("is-initial");
  next.classList.add("is-active");
  shown = index;

  if (initial) {
    requestAnimationFrame(() => requestAnimationFrame(() => {
      next.classList.remove("is-initial");
    }));
  }

  deck.dispatchEvent(new CustomEvent("deck:slidechange", {
    detail: { index, previous, slide: next },
  }));
  preloadAround(index);
}

async function go(n, back = false) {
  n = Math.max(0, Math.min(SLIDES.length - 1, n));
  if (n === current && n === shown) return;

  const token = ++navigationToken;
  current = n;
  counter.textContent = String(n + 1).padStart(2, "0");
  progress.style.transform = "scaleX(" + ((n + 1) / SLIDES.length) + ")";
  notesText.textContent = SLIDES[n].notes || "";
  history.replaceState(null, "", "#" + (n + 1));

  try {
    await prepareSlide(n);
  } catch (error) {
    console.error(error);
    deck.dispatchEvent(new CustomEvent("deck:mediaerror", {
      detail: { error, index: n },
    }));
    return;
  }

  if (token !== navigationToken || n !== current) return;
  commitSlide(n, back);
}

function fromHash() {
  const h = parseInt(location.hash.slice(1), 10);
  return Number.isFinite(h) ? h - 1 : 0;
}

render();
if (new URLSearchParams(location.search).has("print")) document.body.classList.add("is-print");
go(fromHash());

addEventListener("keydown", (e) => {
  if (e.metaKey || e.ctrlKey || e.altKey) return;
  switch (e.key) {
    case "ArrowRight": case " ": case "PageDown": case "Enter": e.preventDefault(); go(current + 1); break;
    case "ArrowLeft": case "PageUp": case "Backspace": e.preventDefault(); go(current - 1, true); break;
    case "Home": go(0, true); break;
    case "End": go(SLIDES.length - 1); break;
    case "n": case "N": case "т": case "Т": notes.hidden = !notes.hidden; break;
    case "f": case "F": case "а": case "А": document.fullscreenElement ? document.exitFullscreen() : document.documentElement.requestFullscreen(); break;
    case "p": case "P": case "з": case "З": print(); break;
    case "?": case ",": help.hidden = !help.hidden; break;
    case "Escape": notes.hidden = true; help.hidden = true; break;
  }
});
addEventListener("hashchange", () => go(fromHash(), fromHash() < current));
deck.addEventListener("click", (e) => {
  if (matchMedia("(max-aspect-ratio: 1/1)").matches) return;
  go(e.clientX < innerWidth * 0.25 ? current - 1 : current + 1, e.clientX < innerWidth * 0.25);
});
let tx = null;
addEventListener("touchstart", (e) => { tx = e.touches[0].clientX; }, { passive: true });
addEventListener("touchend", (e) => {
  if (tx === null) return;
  const dx = e.changedTouches[0].clientX - tx; tx = null;
  if (Math.abs(dx) > 50 && !matchMedia("(max-aspect-ratio: 1/1)").matches) go(current + (dx < 0 ? 1 : -1), dx > 0);
});
