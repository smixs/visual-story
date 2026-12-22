// Building blocks of a world: cut-out cards, solid shapes, sky, ground, text and puppets made of layers.
// They are plain on purpose. The look of your story comes from your pictures, palette and one object of your own.
import * as THREE from '../../vendor/three.min.js';
import { aspect, tex } from './load.js';
import { clamp, ease, ramp } from './math.js';
THREE.ColorManagement.enabled = false;                // hex in code = hex on screen, so cut-outs match the CSS palette

export const hex = (h) => new THREE.Color(h);
export const vec = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z);

/** Shared by every material. Haze is what makes flat cards read as one deep space: far things fade into the horizon */
export const AIR = {
  uTime: { value: 0 }, uHaze: { value: hex('#DADADA') }, uHazeFrom: { value: 18 }, uHazeK: { value: .012 },
  uLight: { value: vec(-.45, .75, .55).normalize() },
};
/** The same haze for your own shaders: put AIR into uniforms, AIR_GLSL on top of the fragment shader, call air(colour, worldPosition) */
export const AIR_GLSL = `
  uniform float uTime, uHazeFrom, uHazeK; uniform vec3 uHaze, uLight;
  vec3 air(vec3 c, vec3 w) { float d = max(0., distance(cameraPosition, w) - uHazeFrom); return mix(c, uHaze, (1. - exp(-d * uHazeK)) * .94); }`;

// ---------- your own motion and paint ----------
/**
 * Cards and solids take pieces of GLSL, so the text of the engine's shaders never has to be patched:
 *   move:     changes the point p before it goes into the world:       move: 'p.y -= mod(uFall + p.x, 4.);'
 *   paint:    changes the colour c (0..1) before the haze, cards also the opacity a, vU is the place on the picture:   paint: 'c = mix(c, vec3(.8, .1, .1), step(1. - uRipe, vU.y));'
 *   uniforms: numbers, vectors, colours and textures for both, already declared:   uniforms: { uRipe: { value: 0 } }, later uni(mesh).uRipe.value = ...
 *   glsl:     functions, constants and varyings on top of both shaders
 */
const kind = (v) => (v?.isTexture ? 'sampler2D' : v?.isVector2 ? 'vec2' : v?.isVector3 || v?.isColor ? 'vec3' : v?.isVector4 ? 'vec4' : 'float');
const extra = (o) => Object.entries(o.uniforms || {}).map(([n, u]) => `uniform ${kind(u.value)} ${n};`).join(' ') + (o.glsl || '') + '\n';

// ---------- cards ----------
/** For your own planes. map must have premultiplied alpha, as everything from tex() and canvasTexture() does */
export function cardMaterial(map, o = {}) {
  return new THREE.ShaderMaterial({
    transparent: true, premultipliedAlpha: true, depthWrite: false, depthTest: !o.front, side: THREE.DoubleSide,
    uniforms: { ...AIR, map: { value: map }, uO: { value: 1 }, uTint: { value: hex(o.tint || '#fff') }, uTintK: { value: o.tintK || 0 }, uNear: { value: o.near || 0 },
      uFoot: { value: o.foot || 0 }, uSway: { value: o.sway || 0 }, uPhase: { value: o.phase || 0 }, uAir: { value: o.front ? 0 : 1 }, ...o.uniforms },
    vertexShader: extra(o) + `varying vec2 vU; varying vec3 vW; uniform float uSway, uPhase, uTime;
      void main() { vU = uv; vec3 p = position; p.x += uSway * uv.y * uv.y * sin(uTime * 1.1 + uPhase); ${o.move || ''}
        vec4 w = modelMatrix * vec4(p, 1.); vW = w.xyz; gl_Position = projectionMatrix * viewMatrix * w; }`,
    fragmentShader: AIR_GLSL + extra(o) + `varying vec2 vU; varying vec3 vW; uniform sampler2D map; uniform float uO, uTintK, uNear, uFoot, uAir; uniform vec3 uTint;
      void main() { vec4 t = texture2D(map, vU); if (t.a < .004) discard; vec3 c = mix(t.rgb / t.a, uTint, uTintK); float a = t.a * uO;
        if (uNear > 0.) a *= smoothstep(uNear * .3, uNear, distance(cameraPosition, vW));
        if (uFoot > 0.) a *= smoothstep(0., uFoot, vU.y);
        ${o.paint || ''}
        gl_FragColor = vec4(mix(c, air(c, vW), uAir) * a, a); }`,
  });
}
export const uni = (m) => m.material.uniforms;
/**
 * A cut-out picture standing in the world. name: a file from img/ or a canvasTexture(). at: position. ax, ay: which point of the picture stands there (default: middle of the bottom edge).
 * near: fades out when the camera comes closer than this, so a cloud never slams into the lens. foot: soft lower edge. sway: wind.
 */
export function card(name, width, o = {}) {
  const map = name.isTexture ? name : tex(name), h = width / (name.isTexture ? map.image.width / map.image.height : aspect(name)), g = new THREE.PlaneGeometry(width, h, 1, o.sway ? 8 : 1);
  g.translate(width * (.5 - (o.ax ?? .5)), h * (.5 - (o.ay ?? 0)), 0);
  const m = new THREE.Mesh(g, cardMaterial(map, o));
  m.userData.h = h; if (o.at) m.position.set(...o.at); if (o.flip) m.scale.x = -1; m.renderOrder = o.order || 0;
  return m;
}

// ---------- solid shapes ----------
/**
 * Any three.js geometry with soft light and the same haze. map: a seamless picture of the material from img/, scale: how many world units it covers.
 * melt: [y1, y2] dissolves the shape into the haze between two heights: a wire that enters the flat picture of a cloud otherwise ends as if it was cut
 */
export const solid = (geometry, color, o = {}) => new THREE.Mesh(geometry, solidMaterial(color, o));
/** The same material alone, for an InstancedMesh with a crowd */
export function solidMaterial(color, o = {}) {
  const map = o.map ? (o.map.isTexture ? o.map : tex(o.map)) : null;
  if (map) map.wrapS = map.wrapT = THREE.MirroredRepeatWrapping;      // mirrored tiles have no seams even when the picture is not perfect
  return new THREE.ShaderMaterial({
    side: o.side ?? THREE.FrontSide, defines: map ? { MAP: 1 } : {},
    uniforms: { ...AIR, map: { value: map }, uScale: { value: o.scale || 4 }, uC: { value: hex(color) }, uShade: { value: hex(o.shade || '#8C8C94') }, uFlat: { value: o.flat ? 1 : 0 }, uGloss: { value: o.gloss || 0 }, uMelt: { value: new THREE.Vector2(...(o.melt || [0, 0])) }, ...o.uniforms },
    vertexShader: extra(o) + `varying vec3 vN, vW, vP, vM; void main() { vec4 p = vec4(position, 1.); vec3 n = normal; vP = position; vM = normal;
      #ifdef USE_INSTANCING
        p = instanceMatrix * p; n = mat3(instanceMatrix) * n;
      #endif
      ${o.move || ''}
      vec4 w = modelMatrix * p; vW = w.xyz; vN = mat3(modelMatrix) * n; gl_Position = projectionMatrix * viewMatrix * w; }`,
    fragmentShader: AIR_GLSL + extra(o) + `varying vec3 vN, vW, vP, vM; uniform vec2 uMelt; uniform vec3 uC, uShade; uniform float uFlat, uGloss, uScale; uniform sampler2D map;
      void main() { vec3 n = normalize(uFlat > .5 ? cross(dFdx(vW), dFdy(vW)) : vN); if (uFlat < .5 && !gl_FrontFacing) n = -n;
        vec3 c = uC;
        #ifdef MAP                                    // three projections: the material does not stretch on steep sides and needs no unwrapping
          vec3 k = pow(abs(normalize(vM)), vec3(3.)); k /= k.x + k.y + k.z; vec3 q = vP / uScale;
          c *= texture2D(map, q.zy).rgb * k.x + texture2D(map, q.xz).rgb * k.y + texture2D(map, q.xy).rgb * k.z;
        #endif
        c *= mix(uShade, vec3(1.), smoothstep(-.55, .8, dot(n, uLight)));
        c += uGloss * pow(max(0., dot(n, normalize(uLight + normalize(cameraPosition - vW)))), 40.);
        ${o.paint || ''}
        c = air(c, vW); ${o.melt ? 'c = mix(c, uHaze, smoothstep(uMelt.x, uMelt.y, vW.y));' : ''} gl_FragColor = vec4(c, 1.); }`,
  });
}

// ---------- sky and ground ----------
// Drawing order (renderOrder): sky -1000, ground -900, contact shadows -800, cards 0 from far to near, words 900 on top of everything.
// Solid shapes are always drawn before cards.
/**
 * Cards are sorted one by one, by the middle of each picture. A thing made of several cards (a thick leaf, a bunch) falls apart as soon as a cloud gets between them.
 * queue.add(group) gives the whole thing one place by its own distance to the lens. Call queue.sort(camera) in draw, right after path.apply
 */
export class Queue {
  constructor() { this.things = []; this.at = new THREE.Vector3(); }
  /** ahead: world units closer to the viewer than it really is */
  add(thing, ahead = 0) { const cards = []; thing.traverse((m) => m.material?.transparent && cards.push(m)); this.things.push({ thing, cards, ahead }); return thing; }
  sort(camera) { for (const { thing, cards, ahead } of this.things) { const far = 400 - camera.position.distanceTo(thing.getWorldPosition(this.at)) + ahead; cards.forEach((m, i) => (m.renderOrder = far + i * .001)); } }
}
export class Sky {
  constructor() {
    this.u = { uTop: { value: hex('#CFCFD2') }, uLow: { value: AIR.uHaze.value }, uSun: { value: vec(0, .12, -1).normalize() }, uSunR: { value: .1 }, uSunC: { value: hex('#F4F4F4') } };
    this.mesh = new THREE.Mesh(new THREE.SphereGeometry(400, 32, 20), new THREE.ShaderMaterial({
      side: THREE.BackSide, depthWrite: false, depthTest: false, uniforms: this.u,
      vertexShader: 'varying vec3 vD; void main() { vD = position; gl_Position = projectionMatrix * viewMatrix * vec4(position + cameraPosition, 1.); }',
      fragmentShader: `varying vec3 vD; uniform vec3 uTop, uLow, uSun, uSunC; uniform float uSunR;
        void main() { vec3 d = normalize(vD); vec3 c = mix(uLow, uTop, smoothstep(0., .45, d.y)); float r = acos(clamp(dot(d, normalize(uSun)), -1., 1.)), e = fwidth(r); c = mix(c, uSunC, 1. - smoothstep(uSunR - e, uSunR + e, r)); gl_FragColor = vec4(c, 1.); }`,
    }));
    this.mesh.renderOrder = -1000; this.mesh.frustumCulled = false;
  }
}
export function ground(color, o = {}) {
  const g = new THREE.PlaneGeometry(900, 900); g.rotateX(-Math.PI / 2);
  const m = new THREE.Mesh(g, new THREE.ShaderMaterial({
    uniforms: { ...AIR, uC: { value: hex(color) }, uGrid: { value: o.grid || 0 } },
    vertexShader: 'varying vec3 vW; void main() { vec4 w = modelMatrix * vec4(position, 1.); vW = w.xyz; gl_Position = projectionMatrix * viewMatrix * w; }',
    fragmentShader: AIR_GLSL + `varying vec3 vW; uniform vec3 uC; uniform float uGrid;
      void main() { vec3 c = uC; if (uGrid > 0.) { vec2 p = vW.xz / uGrid, f = abs(fract(p - .5) - .5), w = fwidth(p); float l = max(1. - smoothstep(0., w.x * 1.5, f.x), 1. - smoothstep(0., w.y * 1.5, f.y)); c *= 1. - .1 * l * (1. - smoothstep(.1, .5, max(w.x, w.y))); } gl_FragColor = vec4(air(c, vW), 1.); }`,
  }));
  m.renderOrder = -900; m.position.y = o.y || 0; return m;
}
let spot;
/** Soft contact shadow. Without it everything hovers */
export function contact(width, depth = width * .4, o = {}) {
  spot ||= canvasTexture(128, 128, (c) => { const g = c.createRadialGradient(64, 64, 2, 64, 64, 64); g.addColorStop(0, 'rgba(0,0,0,.55)'); g.addColorStop(1, 'rgba(0,0,0,0)'); c.fillStyle = g; c.fillRect(0, 0, 128, 128); });
  const g = new THREE.PlaneGeometry(width, depth); g.rotateX(-Math.PI / 2);
  const m = new THREE.Mesh(g, cardMaterial(spot, { tint: o.color || '#2A2A30', tintK: 1 }));
  m.position.set(...(o.at || [0, 0, 0])); m.position.y += .02; m.renderOrder = -800; uni(m).uO.value = o.opacity ?? .6; return m;
}

// ---------- text ----------
export function canvasTexture(w, h, draw) {
  const c = document.createElement('canvas'); c.width = Math.ceil(w); c.height = Math.ceil(h); draw(c.getContext('2d'), c.width, c.height);
  const t = new THREE.CanvasTexture(c); t.premultiplyAlpha = true; t.anisotropy = 16; t.minFilter = THREE.LinearMipmapLinearFilter; return t;
}
export const TYPE = { family: 'Manrope', headline: 700, label: 500, ink: '#1E1E22' };
const ruler = document.createElement('canvas').getContext('2d');
const PX = 200;                                       // letters are drawn at 200 px and scaled in the scene

/**
 * Words standing in the world, always on top of the scenery. lines: ['Two', 'lines'] or a string.
 * size: letter size in world units. weight, color, align: 'left' | 'center' | 'right'. accent: { word: '#hex' }.
 * facing: [eye, look] of the stop: turns the block to a camera that looks up or sideways, otherwise long lines lean.
 * Replace `reveal` with a move that belongs to your world: words that pour, unfold, are carried in.
 */
export class Words {
  constructor(lines, size, o = {}) {
    this.g = new THREE.Group(); this.words = []; this.size = size;
    const font = `${o.weight || TYPE.headline} ${PX}px "${TYPE.family}"`, k = size / PX, pad = 24;
    ruler.font = font;
    const w = (s) => ruler.measureText(s).width, space = w(' ');
    [].concat(lines).forEach((line, row) => {
      const list = line.split(' '), total = list.reduce((s, t) => s + w(t), 0) + space * (list.length - 1);
      let x = { left: 0, center: -total / 2, right: -total }[o.align || 'left'];
      for (const t of list) {
        const W = w(t) + pad * 2, H = PX * 1.4, g = new THREE.PlaneGeometry(W * k, H * k);
        g.translate((W / 2 - pad) * k, (H / 2 - PX * .4) * k, 0);
        const m = new THREE.Mesh(g, cardMaterial(canvasTexture(W, H, (c) => { c.font = font; c.fillStyle = o.accent?.[t] || o.color || TYPE.ink; c.fillText(t, pad, PX); }), { front: true }));
        m.position.set(x * k, -row * size * (o.leading || 1.12), 0); m.userData.y = m.position.y; m.renderOrder = o.order ?? 900;
        this.g.add(m); this.words.push(m); x += w(t) + space;
      }
    });
    this.reveal = o.reveal || ((m, came, gone) => { m.position.y = m.userData.y - (1 - came) * size * .35 + gone * size * .2; uni(m).uO.value = clamp(came * 1.6) * (1 - gone); });
    if (o.at) this.g.position.set(...o.at);
    if (o.facing) { const eye = new THREE.Object3D(); eye.position.set(...o.facing[0]); eye.lookAt(...o.facing[1]); this.g.quaternion.copy(eye.quaternion).multiply(new THREE.Quaternion(0, 1, 0, 0)); }
    this.g.visible = false;
  }
  /** from: the first word appears. until: everything leaves. The group hides .45 s later with all its children: crumbs that fall longer need a group of their own */
  show(T, from, until = 1e9, step = .07) {
    this.g.visible = T > from && T < until + .45;
    if (this.g.visible) this.words.forEach((m, i) => { const came = ramp(T, from + i * step, from + i * step + .6), gone = ramp(T, until, until + .4, ease.in); m.visible = came > .001 && gone < .999; this.reveal(m, came, gone, i); });
  }
}

// ---------- puppets ----------
/**
 * A character cut into layers, every part turns around its own joint. rig comes from cut-layers.py (js/rigs.js).
 * width: width of the whole original picture in world units. at: the point of that picture that stands at the group's origin.
 */
export class Puppet {
  constructor(rig, width, at, o = {}) {
    const k = this.k = width / rig.w, byKey = Object.fromEntries(rig.parts.map((p) => [p.key, p]));
    this.g = new THREE.Group(); this.part = {}; this.rest = {};
    for (const p of rig.parts) {
      const [x, y, w, h] = p.box, n = p.grid || 1, g = new THREE.PlaneGeometry(w * k, h * k, n, n);
      g.translate((x + w / 2 - p.pivot[0]) * k, (p.pivot[1] - y - h / 2) * k, 0);
      this.part[p.key] = new THREE.Mesh(g, cardMaterial(tex(p.img), o)); this.rest[p.key] = g.attributes.position.array.slice();
    }
    rig.parts.forEach((p, i) => {
      const m = this.part[p.key], from = p.parent ? byKey[p.parent].pivot : at;
      m.position.set((p.pivot[0] - from[0]) * k, (from[1] - p.pivot[1]) * k, 0); m.renderOrder = (o.order || 0) + i * .01;   // later in the list = closer to the viewer
      (p.parent ? this.part[p.parent] : this.g).add(m);
    });
  }
  /** Loose ends (hair, cloth, leaves) ripple, the root stays put. Needs grid > 1 on that part. stiff: share of the length that does not move */
  ripple(key, A, amount, stiff = .5) {
    const at = this.part[key].geometry.attributes.position, R = this.rest[key];
    let far = 0; for (let i = 0; i < R.length; i += 3) far = Math.max(far, Math.hypot(R[i], R[i + 1]));
    for (let i = 0; i < R.length; i += 3) {
      const d = clamp((Math.hypot(R[i], R[i + 1]) / far - stiff) / (1 - stiff)), w = d * d * (3 - 2 * d) * amount;
      at.array[i] = R[i] + w * Math.sin(A * 1.9 - R[i + 1] / far * 4); at.array[i + 1] = R[i + 1] + w * .7 * Math.sin(A * 1.5 + R[i] / far * 5);
    }
    at.needsUpdate = true;
  }
}
/** true while the eyes are closed: put a layer with closed eyes over the open ones */
export const blink = (A) => { const c = A % 7.3; return (c > 1.6 && c < 1.74) || (c > 5.1 && c < 5.23) || (c > 5.42 && c < 5.54); };
