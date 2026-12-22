// Changing worlds without a cut: the last frame of world A becomes a picture on an object of world B.
// The switch is invisible only if every pixel stays where it was, hence the exact size and the exact distance.
import * as THREE from '../../vendor/three.min.js';

export class Seam {
  constructor() {
    this.rt = new THREE.WebGLRenderTarget(16, 16, { samples: 4, generateMipmaps: true, minFilter: THREE.LinearMipmapLinearFilter, anisotropy: 8 });
    this.size = new THREE.Vector2();
    this.panel = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.ShaderMaterial({
      side: THREE.DoubleSide, uniforms: { map: { value: this.rt.texture } },
      vertexShader: 'varying vec2 vU; void main() { vU = uv; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.); }',
      fragmentShader: 'varying vec2 vU; uniform sampler2D map; void main() { gl_FragColor = vec4(texture2D(map, vU).rgb, 1.); }',
    }));
  }
  /** Draw world A into the picture. Same camera as on screen, same number of pixels */
  shoot(renderer, scene, camera) {
    renderer.getDrawingBufferSize(this.size);
    if (this.rt.width !== this.size.x || this.rt.height !== this.size.y) this.rt.setSize(this.size.x, this.size.y);
    renderer.setRenderTarget(this.rt); renderer.clear(); renderer.render(scene, camera); renderer.setRenderTarget(null);
  }
  /** Height of a panel that fills the frame of `camera` from this distance. 1.0002 hides the half-pixel line at the edge */
  fill(camera, distance) {
    const h = 2 * distance * Math.tan(camera.fov * Math.PI / 360) * 1.0002;
    this.panel.scale.set(h * camera.aspect, h, 1); return h;
  }
}
