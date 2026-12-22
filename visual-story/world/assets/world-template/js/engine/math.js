// Time helpers. Everything on screen is computed from the story time T and the ambient time A,
// so the same T always gives the same frame: forward, backward, in a test and in the video.
import { Color } from '../../vendor/three.min.js';

export const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
export const lerp = (a, b, k) => a + (b - a) * k;

const bezier = (x1, y1, x2, y2) => (x) => {
  if (x <= 0) return 0;
  if (x >= 1) return 1;
  let t = x;
  for (let i = 0; i < 8; i++) {
    const u = 1 - t;
    const miss = 3 * u * u * t * x1 + 3 * u * t * t * x2 + t * t * t - x;
    const slope = 3 * u * u * x1 + 6 * u * t * (x2 - x1) + 3 * t * t * (1 - x2);
    if (Math.abs(miss) < 1e-5 || !slope) break;
    t = clamp(t - miss / slope);
  }
  const u = 1 - t;
  return 3 * u * u * t * y1 + 3 * u * t * t * y2 + t * t * t;
};

export const ease = {
  out: bezier(.23, 1, .32, 1),          // things arrive
  in: bezier(.6, .04, .98, .34),        // things leave
  inOut: bezier(.77, 0, .175, 1),       // short camera moves, objects changing place
  fly: bezier(.55, .02, .2, 1),         // long camera flights
  sine: (x) => .5 - .5 * Math.cos(Math.PI * clamp(x)),
  linear: (x) => clamp(x),
  back: (x) => { x = clamp(x); return 1 + 2.45 * (x - 1) ** 3 + 1.45 * (x - 1) ** 2; },
};

/**
 * The speed of a flight with things to see on the way: gather speed, keep it, brake for long. ease.fly covers half of the way in a fifth of the time,
 * so near objects only flash by. full: when the top speed is reached, brake: when it ends, both in shares of the flight
 */
export function cruise(full = .29, brake = .46, n = 400) {
  const S = (x) => { x = clamp(x); return x * x * (3 - 2 * x); }, way = [0];
  for (let i = 1; i <= n; i++) { const x = (i - .5) / n; way.push(way[i - 1] + S(x / full) * (1 - S((x - brake) / (1 - brake)) ** .7)); }
  return (x) => { const q = clamp(x) * n, i = Math.min(n - 1, Math.floor(q)); return lerp(way[i], way[i + 1], q - i) / way[n]; };
}
ease.cruise = cruise();

/** 0 before a, 1 after b, eased in between */
export const ramp = (t, a, b, e = ease.out) => e(clamp((t - a) / (b - a || 1e-6)));
/** in during a..b, out during c..d */
export const pulse = (t, a, b, c, d) => ramp(t, a, b) * (1 - ramp(t, c, d, ease.inOut));
/** repeatable "random" number 0..1. Never use Math.random in a frame: neighbouring frames would flicker */
export const rnd = (i, s = 0) => { const x = Math.sin(i * 127.1 + s * 311.7 + 11.3) * 43758.5453; return x - Math.floor(x); };

/** Keyframes for light, weather, anything slow. rows: [[time, { name: number | '#hex' }], ...] -> (t) => values */
export function track(rows) {
  const keys = rows.map(([t, v]) => [t, Object.fromEntries(Object.entries(v).map(([k, x]) => [k, typeof x === 'string' ? new Color(x) : x]))]);
  const out = Object.fromEntries(Object.entries(keys[0][1]).map(([k, x]) => [k, x.isColor ? x.clone() : x]));
  return (t) => {
    let i = 0;
    while (i < keys.length - 2 && t >= keys[i + 1][0]) i++;
    const [a, A] = keys[i], [b, B] = keys[Math.min(i + 1, keys.length - 1)], k = ease.sine((t - a) / (b - a || 1));
    for (const n in out) out[n].isColor ? out[n].copy(A[n]).lerp(B[n], k) : (out[n] = lerp(A[n], B[n], k));
    return out;
  };
}
