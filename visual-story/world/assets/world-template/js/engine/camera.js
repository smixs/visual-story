// The route of the camera. A shot is one flight between two story times; between shots the camera rests.
import { CatmullRomCurve3, Vector3 } from '../../vendor/three.min.js';
import { clamp, ease, lerp } from './math.js';

const curve = (pts) => new CatmullRomCurve3(pts.map((p) => new Vector3(...p)), false, 'centripetal');

/**
 * from, to: story time. eye: points the camera flies through. look: points it looks at. Both need two points or more.
 * eye is cut into equal lengths, look into equal numbers of points: point k of n is looked at when the eye has passed k / (n - 1) of its way.
 * fov: number or [start, extra in the middle, end]. roll: degrees of banking in a turn. curveOf: ease.fly, or ease.cruise when there is much to see on the way.
 */
export const shot = (from, to, eye, look, { fov = 28, roll = 0, curveOf = ease.fly } = {}) =>
  ({ from, to, eye: curve(eye), look: curve(look), ends: [eye, look], fov: Array.isArray(fov) ? fov : [fov, 0, fov], roll, curveOf });

export class CameraPath {
  constructor(shots, stops = []) {
    this.shots = shots;
    this.eye = new Vector3();
    this.look = new Vector3();
    // Two mistakes that look like a "glitch" on stage: a cut between shots and a stop in the middle of a flight
    shots.forEach((s, i) => {
      const prev = shots[i - 1];
      if (prev && prev.ends.some((e, j) => Math.hypot(...e.at(-1).map((v, n) => v - s.ends[j][0][n])) > 1e-3)) console.warn(`camera jumps at ${s.from}: the shot starts away from where the previous one ended`);
      if (prev && Math.abs(prev.fov[2] - s.fov[0]) > 1e-3) console.warn(`lens jumps at ${s.from}`);
      for (const { t } of stops) if (t > s.from + 1e-3 && t < s.to - 1e-3) console.warn(`stop ${t} is inside the flight ${s.from}..${s.to}: the camera freezes mid-air`);
    });
  }

  at(T) {
    let s = this.shots[0];
    for (const x of this.shots) if (T >= x.from) s = x;
    const x = clamp((T - s.from) / (s.to - s.from)), k = s.curveOf(x), bump = Math.sin(Math.PI * k);
    this.eye.copy(s.eye.getPointAt(k));
    this.look.copy(s.look.getPoint(k));
    return { fov: lerp(s.fov[0], s.fov[2], k) + s.fov[1] * bump ** 1.2, roll: s.roll * Math.sin(2 * Math.PI * k) * bump };
  }

  /**
   * From a flat sketch to the world: which point is seen at (x, y) of a 16:9 frame at the moment T, `distance` away from the lens?
   * x, y: shares of the frame from its top left corner. place(8, .25, .4, 12) -> [x, y, z]
   */
  place(T, x, y, distance) {
    const { fov } = this.at(T), h = 2 * distance * Math.tan(fov * Math.PI / 360);
    const ahead = this.look.clone().sub(this.eye).normalize(), right = ahead.clone().cross(new Vector3(0, 1, 0)).normalize(), up = right.clone().cross(ahead);
    return this.eye.clone().addScaledVector(ahead, distance).addScaledVector(right, (x - .5) * h * 16 / 9).addScaledVector(up, (.5 - y) * h).toArray();
  }

  /**
   * The first moment when the camera gets somewhere: path.when((eye) => eye.y > 10). Things near the lens placed by such a moment
   * keep their place in the shot when the flight gets another timing
   */
  when(there, from = this.shots[0].from, to = this.shots.at(-1).to) {
    const yes = (T) => { this.at(T); return there(this.eye, this.look); };
    for (let b = from; b <= to; b += 1 / 60) if (yes(b)) {
      let a = Math.max(from, b - 1 / 60);
      for (let i = 0; i < 20; i++) { const m = (a + b) / 2; yes(m) ? (b = m) : (a = m); }
      return b;
    }
    console.warn(`the camera never gets there between ${from} and ${to}: ${there}`);
    return to;
  }

  /** breath: how far the resting camera drifts, in world units. 0 when the frame must match another one exactly */
  apply(camera, T, A, breath = .05) {
    const { fov, roll } = this.at(T);
    camera.position.copy(this.eye);
    camera.position.x += breath * Math.sin(A * .37);
    camera.position.y += breath * .6 * Math.sin(A * .53 + 1);
    camera.up.set(0, 1, 0);
    camera.lookAt(this.look);
    if (roll) camera.rotateZ(roll * Math.PI / 180);
    if (Math.abs(camera.fov - fov) > 1e-4) { camera.fov = fov; camera.updateProjectionMatrix(); }
    camera.updateMatrixWorld();
  }
}
