// Plays the story: size of the frame, clicks and touches, waiting for chapters, the loop, hooks for the check scripts.
import * as THREE from '../../vendor/three.min.js';
import { AIR, TYPE } from './kit.js';
import * as load from './load.js';
import { clamp } from './math.js';

const $ = (id) => document.getElementById(id);

export async function play({ LOOK, STOPS, CHAPTERS, build }) {
  const Q = new URLSearchParams(location.search), capture = Q.has('cap'), calm = matchMedia('(prefers-reduced-motion: reduce)');
  Object.assign(TYPE, LOOK.type);
  load.plan(CHAPTERS);
  const fonts = (LOOK.fonts || []).map(async ([family, weight, url, unicodeRange]) => document.fonts.add(await new FontFace(family, `url(${url})`, { weight, unicodeRange }).load()));
  await Promise.all([load.first(), ...fonts]);        // canvas text drawn before the font arrives keeps the wrong letters forever

  const renderer = new THREE.WebGLRenderer({ antialias: true, powerPreference: 'high-performance', preserveDrawingBuffer: capture });
  renderer.outputColorSpace = THREE.LinearSRGBColorSpace; renderer.autoClear = false;
  $('stage').append(renderer.domElement);
  const camera = new THREE.PerspectiveCamera(LOOK.fov || 28, 16 / 9, .1, 900), scene = new THREE.Scene(), cameras = [camera];
  const view = { width: 0, height: 0, aspect: 16 / 9 };
  let density = LOOK.density || 1.6;
  function fit() {
    // 16:9 and wider: a phone on its side gets the whole screen. Keep text inside the middle 16:9, the rest is scenery
    view.aspect = clamp(innerWidth / innerHeight, 16 / 9, 2.2);
    view.width = Math.min(innerWidth, innerHeight * view.aspect); view.height = view.width / view.aspect;
    for (const c of cameras) { c.aspect = view.aspect; c.updateProjectionMatrix(); }
    renderer.setPixelRatio(+Q.get('dpr') || Math.min(view.width < 1000 ? density * 1.5 : density, devicePixelRatio || 1));
    renderer.setSize(view.width, view.height);
  }
  const render = (s = scene, c = camera) => { renderer.setRenderTarget(null); renderer.clear(); renderer.render(s, c); };
  /** a second camera for a second scene; it follows the frame size by itself */
  const addCamera = (fov) => { const c = new THREE.PerspectiveCamera(fov, view.aspect, .1, 900); cameras.push(c); return c; };
  const story = build({ renderer, scene, camera, view, render, addCamera });
  addEventListener('resize', fit); visualViewport?.addEventListener('resize', fit); fit();
  const draw = (T, A) => { AIR.uTime.value = A; story(T, A); };

  // ---------- where we are ----------
  const at = (i) => STOPS[i].t, LAST = STOPS.length - 1;
  let T = +Q.get('t') || 0, idx = Math.max(0, STOPS.findIndex((s) => s.t >= T - .01));
  if (Q.has('stop')) { idx = clamp(+Q.get('stop'), 0, LAST); T = at(idx); }
  let A = +Q.get('a') || T + 3, target = T, rate = 1, held = false, jump = null, auto = Q.has('auto'), dwell = 0;
  const say = () => { $('say').textContent = [STOPS[idx].title, STOPS[idx].text].flat().filter(Boolean).join(' '); };
  const cut = () => $('stage').animate([{ opacity: 0 }, { opacity: 1 }], { duration: 220, easing: 'cubic-bezier(.23,1,.32,1)' });
  function go(i) {
    i = clamp(i, 0, LAST); if (i === idx && T === target) return;
    if (calm.matches) { idx = i; jump = at(i); say(); return; }              // no flights for people who asked for less motion
    rate = i > idx && T < target - .3 ? 2.4 : 1;                            // pressed again in flight: hurry up, do not cut
    idx = i; target = at(i); say();
  }
  const next = () => { if (held) return; if (idx === LAST && T >= target - .02) { if (auto) { idx = 0; jump = 0; say(); } return; } go(idx + 1); };
  const prev = () => { if (jump !== null) { jump = null; return; } go(idx - 1); };
  const chapter = (n) => { const i = STOPS.map((s, j) => (s.chapter ? j : -1)).filter((j) => j >= 0)[n - 1]; if (i !== undefined) { idx = i; jump = at(i); say(); } };

  // ---------- input ----------
  addEventListener('keydown', (e) => {
    if (e.metaKey || e.ctrlKey || e.altKey) return;
    const k = e.code;                                 // codes, not letters: the keys work in any keyboard layout
    if (['ArrowRight', 'PageDown', 'Space', 'Enter'].includes(k)) next();
    else if (['ArrowLeft', 'PageUp'].includes(k)) prev();
    else if (k === 'Home') { idx = 0; jump = 0; say(); }
    else if (/^Digit[1-9]$/.test(k)) chapter(+k.slice(5));
    else if (k === 'KeyA') auto = !auto;
    else if (k === 'KeyF') document.fullscreenElement ? document.exitFullscreen() : document.documentElement.requestFullscreen?.();
    else return;
    e.preventDefault();
  });
  // Mouse: left fifth goes back, the rest forward. Finger: left half back, right half forward. A swipe is not a tap
  const upright = matchMedia('(orientation: portrait) and (any-pointer: coarse)'), tap = { id: -1 };
  addEventListener('pointerdown', (e) => {
    if (e.pointerType === 'mouse') { if (!e.button) (e.clientX < innerWidth * .2 ? prev : next)(); }
    else if (e.isPrimary) Object.assign(tap, { id: e.pointerId, x: e.clientX, y: e.clientY, t: e.timeStamp });
    else tap.id = -1;
  });
  addEventListener('pointerup', (e) => {
    if (e.pointerId !== tap.id) return; tap.id = -1;
    if (upright.matches || Math.hypot(e.clientX - tap.x, e.clientY - tap.y) > 14 || e.timeStamp - tap.t > 700) return;
    (e.clientX < innerWidth / 2 ? prev : next)();
  });
  addEventListener('pointercancel', () => (tap.id = -1));

  // ---------- waiting for a chapter ----------
  const bar = $('load'), pct = bar.querySelector('b');
  let stuck = 0, shown = 0;
  const ready = (t) => { const p = load.missing(t); if (p) load.hurry(p); return !p; };
  function meter(dt) {
    stuck = held ? stuck + dt : 0;
    const on = stuck > .25;
    if (on) { shown += (load.share() - shown) * Math.min(1, dt * 9); const v = Math.min(99, Math.round(shown * 100)); pct.textContent = v + '%'; bar.style.setProperty('--p', v + '%'); bar.setAttribute('aria-valuenow', v); }
    else if (!held) shown = 0;
    bar.classList.toggle('on', on);
  }

  // ---------- the loop ----------
  let last = performance.now(), slow = 0, seen = 0;
  function tick(now) {
    requestAnimationFrame(tick);
    if (upright.matches) { last = now; seen = 0; return; }                  // the phone asks to be turned: the story waits
    if ((T === target || held) && load.work(renderer, draw)) { seen = 0; slow = 0; }
    const raw = now - last, dt = Math.min(.05, raw / 1000); last = now; if (!calm.matches) A += dt;
    if (raw < 200 && !document.hidden) {                                    // a weak machine gets fewer pixels instead of fewer frames
      slow = slow * .96 + raw * .04;
      if (++seen > 90 && slow > 23 && density > 1 && !Q.has('dpr')) { density = Math.max(1, Math.min(density, devicePixelRatio || 1) - .3); fit(); seen = 0; }
    }
    let to = T;
    if (jump !== null) { if (ready(jump)) { to = target = jump; jump = null; cut(); } }
    else if (T < target) to = Math.min(target, T + dt * rate);
    else if (T > target) to = Math.max(target, T - dt * Math.max(5, (T - target) * 4));   // going back is a quick rewind
    held = jump !== null || !ready(to);
    if (!held) T = to;
    meter(dt);
    if (auto && T === target && !held) { dwell += dt; if (dwell > (STOPS[idx].hold || 2.6)) { dwell = 0; next(); } } else dwell = 0;
    draw(T, A);
  }

  // check.py and capture.py use this object
  window.__world = { stops: STOPS.map((s) => s.t), draw, load: load.report, state: () => ({ T: +T.toFixed(2), target, idx, auto }), everything: () => load.everything(renderer, draw) };
  if (capture) { await load.everything(renderer, draw); draw(T, A); }
  else { if (!ready(T)) { T = target = 0; idx = 0; } draw(T, A); requestAnimationFrame(tick); }
  say();
  document.body.classList.add('ready'); window.__world.ready = true;
  if (!capture) load.pump();
}
