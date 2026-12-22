// YOUR FILE. Everything about this particular story lives here; the engine folder stays untouched.
// The grey scene shows every part once: a flight, a puppet on joints, a chapter that loads later, a change of worlds without a cut.
import * as THREE from '../vendor/three.min.js';
import { CameraPath, shot } from './engine/camera.js';
import { AIR, Puppet, Sky, Words, blink, card, contact, ground, solid, uni } from './engine/kit.js';
import { ease, pulse, ramp, rnd, track } from './engine/math.js';
import { play } from './engine/player.js';
import { Seam } from './engine/seam.js';
import { RIGS } from './rigs.js';

export const LOOK = {
  type: { family: 'Manrope', headline: 700, label: 500, ink: '#1E1E22' },
  fonts: [['Manrope', '700', 'fonts/Manrope-700-latin.woff2', 'U+0-3FF, U+2000-22FF'], ['Manrope', '700', 'fonts/Manrope-700-cyrillic.woff2', 'U+400-52F, U+2116'],
    ['Manrope', '500', 'fonts/Manrope-500-latin.woff2', 'U+0-3FF, U+2000-22FF'], ['Manrope', '500', 'fonts/Manrope-500-cyrillic.woff2', 'U+400-52F, U+2116']],
};

// Where the camera waits for the speaker. All visible text is here and only here, so it can be read, checked and translated in one place.
// A list instead of a string sets the line breaks
export const STOPS = [
  { t: 0, chapter: 'Open', title: 'One world', text: 'Three stops, one camera' },
  { t: 8, chapter: 'Guide', title: ['A guide', 'on joints'], text: 'Every part turns on its own' },
  { t: 14.5, chapter: 'Out', title: ['The world', 'was a picture'], text: 'No cut in between' },
];

// Pictures of the first frame are named in index.html (data-first). from, to: when the chapter is on screen. warm: frames to draw in advance
export const CHAPTERS = [
  { images: ['tree', 'arch'], from: .1, to: 1e9, warm: [3, 5] },
  { from: 3.5, to: 1e9, warm: [7, 13] },
];

function build({ renderer, scene, camera, view, render, addCamera }) {
  // ---------- the world ----------
  const sky = new Sky(); scene.add(sky.mesh, ground('#C4C4C8', { grid: 4 }));
  const put = (name, width, x, z, o = {}) => { const m = card(name, width, { at: [x, o.y || 0, z], ...o }); scene.add(m); if (!o.y && !o.foot) scene.add(contact(width * .8, width * .2, { at: [x, 0, z + .05] })); return m; };
  put('hill', 70, -18, -96, { foot: .1 }); put('hill', 60, 30, -84, { foot: .1, flip: 1 }); put('hill', 44, -30, -66, { foot: .1, flip: 1 });
  for (let i = 0; i < 12; i++) put('tree', 2.4 + rnd(i) * 1.4, (i % 2 ? 1 : -1) * (6 + rnd(i, 1) * 9), -4 - i * 4.2, { sway: .08, phase: i, near: 5 });
  put('arch', 9.6, 0, -24);
  const clouds = Array.from({ length: 9 }, (_, i) => ({ m: put('cloud', 6 + rnd(i, 2) * 6, 0, -10 - i * 8, { y: 8 + rnd(i, 3) * 6, near: 8 }), x: (rnd(i, 4) - .5) * 46, v: .15 + rnd(i, 5) * .2 }));
  const cube = solid(new THREE.BoxGeometry(1.7, 1.7, 1.7), '#9A9AA2', { flat: true }); cube.position.set(3.1, .85, -47.5); scene.add(cube, contact(3, 1.8, { at: [3.1, 0, -47.4] }));
  const guide = new Puppet(RIGS.guide, 4.4, [300, 760]); guide.g.position.set(-1.6, 0, -48); scene.add(guide.g, contact(2.6, .9, { at: [-1.6, 0, -47.9] }));

  // ---------- the camera ----------
  const openE = [0, 2.6, 16], openL = [0, 3.4, 0], guideE = [.6, 2.2, -36], guideL = [.6, 2.5, -48];
  const path = new CameraPath([
    shot(.4, 6.8, [openE, [3, 6.5, 2], [-1.5, 4, -14], [0, 2.4, -25], guideE], [openL, [1, 4, -14], [0, 3, -30], [0, 2.4, -44], guideL], { fov: [28, 12, 28], roll: -5 }),
  ], STOPS);
  const light = track([[0, { top: '#C9C9CE', low: '#E4E4E6', sun: .1 }], [6, { top: '#B4B4BC', low: '#DADADF', sun: .16 }]]);

  // ---------- the world behind the world: the last frame turns out to be a picture in a room ----------
  const OUT = 9.5, room = new THREE.Scene(), eye = addCamera(28), seam = new Seam(), D0 = 6;
  const wall = solid(new THREE.PlaneGeometry(200, 200), '#EDEDEF'); wall.position.z = -.6;
  const rim = solid(new THREE.BoxGeometry(1, 1, 1), '#2A2A30'); rim.position.z = -.06; room.add(wall, rim, seam.panel);

  // ---------- words ----------
  const [a, b, c] = STOPS, quiet = { weight: 500, color: '#5A5A63' };
  const add = (w, to = scene) => { to.add(w.g); return w; };
  const t1 = add(new Words(a.title, 1.5, { at: [0, 4.95, 0], align: 'center' })), s1 = add(new Words(a.text, .52, { at: [0, 4.02, 0], align: 'center', ...quiet }));
  const t2 = add(new Words(b.title, .78, { at: [.55, 4.05, -47] })), s2 = add(new Words(b.text, .3, { at: [.57, 2.65, -47], ...quiet }));
  const t3 = add(new Words(c.title, .62, { at: [2.35, 1.2, 0] }), room), s3 = add(new Words(c.text, .27, { at: [2.37, .05, 0], ...quiet }), room);

  // Called for every frame. Compute everything from T (story) and A (breathing), remember nothing between calls
  return function draw(T, A) {
    const out = T > OUT, t = Math.min(T, OUT);        // the story of the first world stops at OUT, its breathing goes on inside the picture
    {
      const sun = light(t); sky.u.uTop.value.copy(sun.top); AIR.uHaze.value.copy(sun.low); sky.u.uSunR.value = sun.sun;
      for (const k of clouds) k.m.position.x = (k.x + A * k.v + 40) % 80 - 40;
      cube.rotation.y = .5 + 1.57 * ramp(t, 6.2, 7.7, ease.inOut); cube.position.y = .85 + .5 * Math.sin(Math.PI * ramp(t, 6.2, 7.7, ease.linear));
      const p = guide.part, wave = pulse(t, 6.6, 7.4, 40, 41), f = A * 6.5;
      guide.g.position.y = .03 * Math.sin(A * 1.7);
      p.arm.rotation.z = -.15 * (1 - wave) + wave * (.12 * Math.sin(f)); p.hand.rotation.z = wave * .34 * Math.sin(f - .8);      // the hand is late: that is what makes it alive
      p.head.rotation.z = .04 * Math.sin(A * 1.1) + wave * .04 * Math.sin(f * .5); p.blink.visible = blink(A);
      t1.show(t, -1, 1.2); s1.show(t, -1, 1.1); t2.show(t, 6.2); s2.show(t, 6.6);
      path.apply(camera, t, A, .05 * (1 - ramp(T, OUT - .6, OUT, ease.sine)));
    }
    if (!out) { render(); return; }
    seam.shoot(renderer, scene, camera);
    AIR.uHaze.value.set('#EDEDEF');
    const k = ramp(T, OUT, 13.6, ease.inOut), h = seam.fill(eye, D0), w = h * view.aspect, far = D0 + 7.4 * k;
    eye.position.set(w * .33 * k, .05 * k + .03 * k * Math.sin(A * .5), far); eye.lookAt(w * .33 * k, 0, 0); eye.updateMatrixWorld();
    rim.scale.set(w + .1, h + .1, .1); rim.visible = k > .002;
    t3.g.position.x = s3.g.position.x = w / 2 + .5; t3.show(T, 12.7); s3.show(T, 13.2);
    render(room, eye);
  };
}

play({ LOOK, STOPS, CHAPTERS, build });
