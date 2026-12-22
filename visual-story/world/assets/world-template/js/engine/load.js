// The show opens on the first chapter; the rest arrives while the speaker talks.
// A chapter counts as open when its pictures are downloaded, uploaded to the GPU and its key frames were drawn once.
import { LinearMipmapLinearFilter, Texture } from '../../vendor/three.min.js';

export const BOOT = window.__boot;                    // the inline loader from index.html: file list and download with progress
export const TEX = {};
for (const n of Object.keys(BOOT.files)) {
  if (n === 'app') continue;
  const t = TEX[n] = new Texture();                   // empty and transparent until the picture arrives
  t.premultiplyAlpha = true; t.anisotropy = 8; t.generateMipmaps = true; t.minFilter = LinearMipmapLinearFilter;
}
const file = (n) => { const f = BOOT.files[n]; if (!f) throw Error(`no picture "${n}" in img/. Run build.py after adding pictures`); return f; };
export const tex = (n) => (file(n), TEX[n]);
export const aspect = (n) => file(n)[3] / file(n)[4];

let parts = [], queue = [], running = 0, asked = null;
const uploaded = (p) => !p.left && !p.up.length;
const open = (p) => uploaded(p) && !p.warm.length;

/** chapters: [{ images: [...], from, to, warm: [times to draw in advance] }]. The one without images takes everything not named elsewhere */
export function plan(chapters) {
  const named = new Set([...BOOT.first, ...chapters.flatMap((c) => c.images || [])]);
  parts = [{ images: BOOT.first, from: -1, to: 1e9, warm: [] }, ...chapters].map((c) => {
    const images = c.images || Object.keys(TEX).filter((n) => !named.has(n));
    return { ...c, images, warm: [...(c.warm || [])], left: images.length, up: [], got: 0, all: images.reduce((s, n) => s + file(n)[2], 0) };
  });
  queue = parts.slice(1).flatMap((p) => p.images.map((n) => [p, n]));
}
async function take(p, n) {
  const url = URL.createObjectURL(await BOOT.get(n, (d) => (p.got += d))), im = new Image();
  im.src = url; await im.decode(); URL.revokeObjectURL(url);
  TEX[n].image = im; p.up.push(n); p.left--;
}
export async function first() {
  const p = parts[0];
  await Promise.all(p.images.map((n) => take(p, n)));
  for (const n of p.up) TEX[n].needsUpdate = true;
  p.up = [];
}
/** five downloads at a time, a broken one goes back to the queue */
export function pump() {
  while (running < 5 && queue.length) {
    const [p, n] = queue.shift(); running++;
    take(p, n).catch(() => { queue.push([p, n]); return new Promise((r) => setTimeout(r, 3000)); }).finally(() => { running--; pump(); });
  }
}
/** the chapter that is still missing for the moment T */
export const missing = (T) => parts.find((p) => T > p.from && T < p.to && !open(p));
/** the show waits for this chapter: its pictures go first */
export function hurry(p) { if (asked === p) return; asked = p; queue.sort((a, b) => (b[0] === p) - (a[0] === p)); }
export const share = () => (asked && asked.all ? .92 * asked.got / asked.all + .08 * (asked.left ? 0 : 1) : 1);
/** One job per frame, or the picture on screen stutters: upload one texture, and when nothing is left to upload, draw one key frame in advance */
export function work(renderer, draw) {
  const order = asked ? [asked, ...parts] : parts, full = order.find((p) => p.up.length);
  if (full) { const t = TEX[full.up.shift()]; t.needsUpdate = true; renderer.initTexture(t); return true; }
  // a key frame may show pictures of a neighbour chapter, so it waits for everyone who is on screen at that moment
  const seen = (T) => parts.every((p) => T <= p.from || T >= p.to || uploaded(p)), next = order.find((p) => uploaded(p) && p.warm.some(seen));
  if (!next) return false;
  const [T] = next.warm.splice(next.warm.findIndex(seen), 1); draw(T, T); return true;
}
export async function everything(renderer, draw) {
  pump();
  while (parts.some((p) => p.left)) await new Promise((r) => setTimeout(r, 30));
  while (work(renderer, draw));
}
export const report = () => ({ open: parts.map((p, i) => (open(p) ? i : -1)).filter((i) => i >= 0), all: parts.every(open) });
