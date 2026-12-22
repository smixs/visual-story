# World Flight: One 3D World, One Camera, Stops for the Speaker

A story told as a journey instead of slides. The camera flies through one world, rests where the speaker talks, and flies on at a click. It plays forward and backward, opens as a link, works on a phone held sideways, and exports to video from the same code.

Live reference: [cgrowth.majento.ai](https://cgrowth.majento.ai) (18 stops, 136 seconds, 40 pictures, 2.4 MB; the first frame in 1.3 s on a normal network and 2.4 s at 1.6 Mbit/s).

**Choose it** for a talk, an opening, a launch or a brand story where being remembered matters more than density. **Choose [deck.md](deck.md)** when people will read it without a speaker, want a PDF, or will edit the text themselves. A world is far more work than a deck (pictures, choreography, loading), so say this to the user before starting.

**Order of work:** questions to the owner, route table, style picture and layout comp ([style-synthesis.md](style-synthesis.md)), live first frame, one scene in motion, the whole route. If the owner is away, choose a thesis yourself, write down what you decided and which three questions are waiting for them, and go on to the first frame.

**What does not apply to a world:** GSAP and SVG recipes, `:root` tokens beyond the palette, `?print=1`, slide unmounting for iPhone. From the first two runbooks take the thesis, the feeling curve, the owner's words, the type hierarchy and the bans.

## 1. The idea before the code

1. **Find one material that can become everything.** Name at least three different things in this story that the same material turns into. In the reference paper folds: an agent is a paper bird, a skill is a sheet with text, a hundred agents are a flock.
   **Why:** if the material is only a backdrop, the result is a slide deck with a wallpaper. When it changes shape, the metaphor carries the argument.
   **The material comes from the story, everything else from the style roulette:** second medium, rhythm, the colours around it. The material keeps its own colour. Someone who has not heard the title must name it from the picture alone. Roll again when the result fights the material or repeats the reference; two rolls may be combined.
2. **Make the route the argument.** One place, one claim. The flight between two places must show how the claims are related: from one to many, from inside to outside, from storm to calm.
3. **Fill in the route table and show it to the user before drawing anything:**

   | Stop | Claim on screen | Place | What changes on the way here | What the speaker says | Flight, s | Speech, s | Feeling, 1 to 10 |
   |---|---|---|---|---|---|---|---|

   The engine counts only flights, the audience counts everything. Speech takes about 2 to 2.2 words per second. One minute is 5 or 6 stops, half of it flight, half speech.
   Numbers that the owner did not give need a source: keep a small table next to the route, and mark what the owner should confirm.

4. **Design the first and the last frame first.** The first one hangs on the screen while people gather, so it works as a poster. The last one stays through the questions, so it holds the conclusion and at most one QR code.
5. **Give the world one signature object with real geometry** that opens, folds, breaks or pours. Everything else may be flat cards.
   **Why:** the eye believes a flat world when one thing in it is truly three-dimensional and moves by its own rules.
6. **Take the owner's wording as it is.** Signs in the world speak the buyer's language, not the strategist's.

Do not borrow the paper, the cranes or the pastel sea from the reference. Get the look from [style-synthesis.md](style-synthesis.md). A second world of folded paper tells the audience they have seen a copy.

## 2. Three early showings

Each showing is a link or a picture, followed by a pause for the answer:

1. **First frame.** Style, characters, headline.
2. **One scene in motion** together with the flight into it.
3. **The whole route, rough.** All stops, all words, no polish.

When a stop is accepted, remember it: `capture.py keep <project> 0`. From then on `check.py --only kept` proves that later work has not moved it.
**Why:** a shader edit shifts pixels even where it does nothing, and a frame that the owner has approved must not change behind their back.

**Why three showings:** the engine gives no taste. In the reference show the human caught, one after another, a bird looking up while hanging down, hair that stretched with a waving arm, and a headline that promised a law where there was only news. No script and no model reported these.
If the user asked for the finished thing without stops, go through the same three points yourself and look at the frames before moving on.

## 3. Start from the engine

```bash
mkdir -p <project> && cp -R <skill>/world/assets/world-template/. <project>/
python3 <skill>/world/scripts/build.py <project>            # file list for the loader, repeat after every change in img/
python3 -m http.server 8765 --bind 127.0.0.1 --directory <project>
```

You get a grey scene with three stops that uses every part once. Replace the scene, keep the folder `js/engine/`. All of your story lives in:

- `js/story.js`: palette and fonts (`LOOK`), stops with all visible text (`STOPS`, a list in `title` sets the line breaks), chapters for loading (`CHAPTERS`), the scene and `draw(T, A)`.
- `index.html`: page title, first-screen pictures (`data-first`), the loader, the words about turning the phone.

**The one law: `draw(T, A)` computes the whole frame from two numbers and remembers nothing.** `T` is the story time and stands still at a stop. `A` is the ambient time and never stops: breathing, wind, blinking.
**Why:** going back, jumping to a chapter, taking pictures, recording video and finding jumps all work only because one `T` always gives one frame.
An ambient motion whose speed depends on `T` (a stream that calms down at the stop) must not be `A * speed(T)`: it jumps by the whole age of the show. Add the way covered instead: `A * slow + distance(T)`.

| Block | What it does |
|---|---|
| `shot(from, to, eyePoints, lookPoints, { fov, roll })`, `new CameraPath(shots, STOPS)` | The route. Warns in the console when shots do not meet or a stop falls inside a flight |
| `card(name, width, { at, near, foot, sway, flip, tint })` | A cut-out picture from `img/`. `near` dissolves it before it hits the lens, `foot` softens the lower edge |
| `solid(geometry, color, { map, scale })`, `solidMaterial(...)` | Any three.js geometry with the same light and haze. `map` covers it with a seamless picture of your material, without unwrapping. The material alone goes to an `InstancedMesh` for crowds |
| `path.place(T, x, y, distance)` | From the comp to the world: the point seen at the share (x, y) of the frame at the moment `T` |
| `path.when((eye) => eye.y > 10)` | The moment when the camera gets there. Things near the lens placed by such a moment stay in the shot when the timing changes |
| `move`, `paint`, `uniforms`, `glsl` in `card` and `solid` | Your own motion and paint as pieces of GLSL: falling grains, ripening enamel. Do not patch the engine's shader text, the next engine version breaks it silently |
| `melt: [y1, y2]` in `solid` | Dissolves a wire or a pole into the haze between two heights. Without it a solid ends at the flat picture of a cloud as if it was cut |
| `Queue` | One place in the drawing order for a thing made of several cards. Without it a cloud slips between them |
| `Sky`, `ground`, `contact` | Sky with a sun, floor, contact shadow. Drawing order is written in `kit.js` above `Sky` |
| `new Words(lines, size, { at, align, reveal })`, `.show(T, from, until)` | Text inside the world. Write your own `reveal` so that words arrive the way this world moves. `facing: [eye, look]` keeps long lines straight when the camera looks up |
| `new Puppet(RIGS.name, width, at)` | A character on joints, see [hybrid-media.md](hybrid-media.md), Pattern 5 |
| `track([[time, { name: value }], ...])` | Slow changes of light, colour, weather |
| `Seam` | A change of worlds without a cut, section 7 |
| `AIR`, `AIR_GLSL`, `cardMaterial`, `canvasTexture` | For your own shaders and drawn pictures: they get the same haze and mix with the rest. `card()` takes a `canvasTexture` too |
| `ramp`, `pulse`, `ease`, `rnd` | Time helpers. Use `rnd(i)` instead of `Math.random()`, otherwise frames flicker |

Address options for work: `?stop=2`, `?t=12.5`, `?auto` (plays by itself). Keys: arrows, Space and a clicker's Page keys; digits for stops marked `chapter`; `F` full screen; `A` autoplay; `Home` start.

## 4. Pictures

- Lock one style picture, then generate every element with it as the reference, on a transparent background, in **front view at eye level, without a floor or a cast shadow**. A picture with its own perspective falls out of the world as soon as the camera moves. Prompts and alpha checks: [hybrid-media.md](hybrid-media.md).
- Ask for small things as one sheet (four trees, four clouds) and cut it: they share line weight and light, and cost one generation. `cut-sheet.py <sheet.png> <project>/img <width> name1 name2` cuts, cleans the edges and makes the body fully solid.
- Keep sources in `<project>/raw/` (style picture, comp, sheets) and finished pictures in `<project>/img/`: the engine reads only `img/`. For single cut-outs: `pack-assets.py raw/<file> --out <project>/img --expect-alpha`.
- A flat card can have thickness: five or six copies of it, each a hair behind the previous one and darker, look like cut steel or cardboard from the side. Put the group into a `Queue`.
- When the generator refuses a harmless picture, describe the object in plainer words: anatomy-like terms for a fruit or a shell trip its filter.
- Save each picture at the size it reaches on screen, not at the size it was generated. Pixels needed across: `width / (2 * distance * tan(fov / 2)) * frameHeight * 1.6`, with the nearest distance the camera gets to it. In the reference this step alone cut 6 MB to 2.4 MB with no visible loss.
- Make the haze the colour of the sky at the horizon. Haze and contact shadows are what turn separate cut-outs into one place.
- **No image generator?** Build the world from `solid` geometry, light and words. A strict world of simple shapes looks better than placeholders waiting for pictures.

## 5. Camera

- A move next door takes 1.2–2 s, a flight to a new place 5–8 s. Longer than that and the speaker has to fill the silence.
- Aim the look points slightly ahead of the eye points, so the viewer sees the destination before arriving.
- Widen the lens in the middle of a long flight (`fov: [28, 12, 28]`) and bank up to 10 degrees in turns. That is what the body reads as flying.
- Fly past near objects. Speed is visible only against something close.
- The default curve `ease.fly` covers half of the way in a fifth of the time: right for a hop, too hasty when there are things to see. Take `curveOf: ease.cruise` for those flights, or `cruise(full, brake)` with your own shares. An object needs about half a second in the frame to be noticed.
- Small fast things strobe at 60 frames per second. Stretch them along their way by a third of what the lens covers in one frame, and shrink those that come close to the lens, or grains turn into rocks.
- Keep text and faces inside the middle 16:9. Wider screens and phones show more scenery at the sides.

## 6. Acting

- **Everything lands before the stop.** An object frozen in mid-air for two minutes of talking looks like a broken show. `check.py` tests this.
- At a stop the world stays alive through `A`: breathing, wind, a blink, one small habit of the main character. Nothing large moves while the speaker talks.
- Look at a stop over time: `capture.py life <project> <stop>` shows 45 seconds of it. Things that sway may drift over the headline half a minute later.
- Weight comes from delay: the tip follows the root, the head follows the body, the hand follows the arm. Before a jump there is a crouch, after a landing a squash.
- Check anatomy in every pose. Where does it look, what holds it, what pulls it down? A hanging bird has its beak and eyes down.
- Crowds need difference: shift phase, size and speed with `rnd(i)`. Identical timing reads as a pattern, not as life.

## 7. Changing worlds without a cut

**Inside one world: through a cloud.** Scenery of the next stop is often already visible from the previous one. Let the lens fly through something (steam, leaves, a dark arch), thicken the haze for a third of a second and swap the scenery there. Raise `AIR.uHazeK` and lower `AIR.uHazeFrom` as a function of `T`, and bring them back.

**Between two worlds: through a picture.** The last frame of world A becomes a picture on an object of world B: a screen, a page, a sign. The template shows it on its third stop.

- `seam.shoot(renderer, sceneA, cameraA)` draws world A into a picture with the very same camera and pixel count.
- `seam.fill(cameraB, distance)` sizes the panel so that it covers the frame exactly. Then camera B pulls back.
- Bring the `breath` of camera A to 0 just before the switch, otherwise the picture shifts by a hair, and the eye catches it.
- Keep drawing world A inside the picture. A world that freezes on becoming a picture gives the trick away.

## 8. Loading

- `data-first` names only what the first frame shows. Everything else goes to `CHAPTERS` and downloads while the speaker talks.
- `from` and `to` say when a chapter is on screen, with a margin of a second. If the speaker gets there first, the show waits, displays the percent and continues by itself.
- `warm` lists one or two moments per chapter that are drawn in advance, so the first real flight does not stutter on shader compilation.
- Draw in the loader a shape that stands exactly where the first frame has it. The show then grows out of the loader. The formula for its place is in the CSS of `index.html`, next to `--h`.
- Put into `LOOK.fonts` only the weights you use: the first frame waits for all of them. A small file for your alphabet: `uvx --from fonttools --with brotli pyftsubset Font.ttf --unicodes=U+20-7E,U+400-45F,U+2013-201E --flavor=woff2`.

## 9. Checks and delivery

```bash
python3 <skill>/scripts/story-lint.py --mode world <project>
python3 <skill>/world/scripts/build.py <project> --dist       # dist/ is what you publish
python3 <skill>/world/scripts/capture.py stops <project>      # every stop as a picture, plus one sheet: open and look
python3 <skill>/world/scripts/capture.py flight <project> 0 8  # a sheet of one flight, a frame every quarter of a second: read it like a storyboard
python3 <skill>/world/scripts/check.py <project>/dist         # same, rest, motion, kept, speed, load, touch; --only runs a part
python3 <skill>/world/scripts/capture.py video <project>      # 1920x1080, 60 fps, also the plan B for the stage
```

Run `check.py` parts in parallel (`--only motion`, `--only load`): each opens its own browser. `speed` runs alone, or the others spoil its numbers. With one stop, `rest` and `motion` have nothing to compare and say `skip`: that is not a pass.

**What the numbers do not say.** `speed` is the cost of drawing one frame. Smoothness has to be watched once on the real machine: the headless browser is slow even on a blank page. `motion` compares whole frames, so a small thing that pops out of existence goes unseen: look at the flight sheet.

After publishing run it again with the live address. An intended hit goes to `--allow 41.5`.

Then the whole video goes to a model that understands video, see [qa.md](qa.md). For the stage, give the speaker three things: the link, the video file, and the folder `dist/` with a one-line local server in case the network dies. If the talk goes through a video call, rehearse in that very program: screen sharing cuts the frame rate and blurs fine detail, and no script here can measure it.

## Pitfalls

| What was seen | Cause | What to do |
|---|---|---|
| Hair stretched when the arm waved | One flat picture was bent | Split the character into layers and turn them at the joints |
| A click between two worlds | Different texture size or camera breathing at the switch | `Seam` with the same camera, `breath` at 0 |
| After a jump to the last stop the picture was black | A frame relied on something drawn earlier | `check.py --only same` |
| A cube hung in the air while the speaker talked | The action ended after the stop | `check.py --only rest` |
| Leaves flashed by and nobody saw them | `ease.fly` rushes through the middle of the way | `curveOf: ease.cruise`, one second more |
| Ground coffee looked like coal | The roulette palette had no brown, and the material was painted to fit it | The material keeps its natural colour, the palette goes to everything around it |
| Dark rim around moving cut-outs | Black colour under transparent pixels | `cut-layers.py` fills it from the nearest painted pixels |
| A forearm showed below its sleeve | The hidden part of a layer came out at a large angle | Turn every joint to its extremes and trim what shows |
| The first version waited 5.5 s for 6 MB | Everything was downloaded before the first frame | `data-first`, chapters, pictures at screen size |
| "Checked" the site and saw the old version | The check ran before the upload had finished | Compare the `app.*.js` name on the site with the one in `dist/` |

---

*Author: Serge Shima ([t.me/aimastersme](https://t.me/aimastersme) · [sergeshima.com](https://sergeshima.com) · [aimasters.me](https://aimasters.me)) · License: CC BY 4.0 — attribution required · Source: [smixs/visual-story](https://github.com/smixs/visual-story)*
