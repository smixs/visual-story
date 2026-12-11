# Motion Acceptance Spec (Keynote Engine)

Test target: built deck (`keynote/scripts/build.sh <project> <out>` -> `<out>/index.html`) at `1600×900` in live mode (without `?print=1`) via `agent-browser`.

## Acceptance Criteria

1. **Compositor-only transitions:** Animate strictly `transform` and `opacity` (zero transitions on `width`, `height`, `top`, `left`, `margin`, `filter`, `clip-path`, `box-shadow`, or `background-position` on slide-sized containers). Verify in CSS and browser trace.
2. **60 fps performance:** Step through at least 12 consecutive slides (mixing light/dark, portrait art, and full-slide `info` slides) at ~1 press per `1.2s`. Pass = zero long tasks `> 50ms`, `CLS = 0`, and `<= 2` dropped frames per transition.
3. **Zero flashes or pop-in:** Light-to-dark transitions cross-fade smoothly over the outgoing opaque layer without white/black flashes. Images decode via `img.decode()` before the incoming slide activates (zero progressive paint pop-in).
4. **Interruptible navigation:** Pressing `ArrowRight` 5 times rapidly lands cleanly on slide +5 with no stuck half-visible slides, no queued animation backlog, and only one slide active at rest.
5. **Calm entrance choreography:** Title first, then content blocks staggered `40–80ms`, `translate3d(0, 12px, 0)`, swift ease-out (`cubic-bezier(0.23, 1, 0.32, 1)`), each element `<= 500ms`, full slide settled `<= 900ms`.
6. **Subtle living loops (GPU-only, off-screen paused):**
   - Optional bottom monospace "code at work" strip on regular slides (`<= 48px` tall inside bottom padding, `~25%` foreground contrast, seamless infinite `translate3d(-50%, 0, 0)` loop that persists across slide changes without resetting; hidden on `kind: "info"` slides and in `?print=1`).
   - Full-slide `info` posters stay completely still (zero Ken Burns zoom/crop).
   - Off-screen loops pause automatically (`animation-play-state: paused`); `prefers-reduced-motion: reduce` disables all motion cleanly.
7. **Low idle CPU:** Main thread busy `< 10%` while idling on a looping slide.
8. **Clean `?print=1` state:** Print mode disables all animations/transitions and renders every slide in its final settled state.
9. **Zero decorative noise:** No floating circles, shapes, or stray overlays anywhere.

## Verdict Format

Report `PASS` or `FAIL` per numbered item with concrete evidence (trace timing, frame filenames), followed by `BIGGEST GAP: <single highest-impact motion fix>`.

---

*Author: Serge Shima ([t.me/aimastersme](https://t.me/aimastersme) · [sergeshima.com](https://sergeshima.com) · [aimasters.me](https://aimasters.me)) · License: CC BY 4.0 — attribution required · Source: [smixs/visual-story](https://github.com/smixs/visual-story)*
