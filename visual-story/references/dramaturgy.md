# Dramaturgy & Anti-Clone Gate

Complete this sheet **before** designing layouts, writing HTML/CSS, or generating imagery. Visual polish cannot rescue a muddled argument, and generic templates erase credibility in the first three seconds.

## 1. Core Thesis & Proof (Bow & Arrow + Sinatra Test)

### Step 1: Write the Bow & Arrow Thesis
- **Step:** Distill the entire story into **one concrete sentence**: `[Subject] achieves [quantified change] by [mechanism], proven by [evidence].`
- **Key point:** If the sentence needs two clauses joined by "and also", split or cut the second claim.
- **Why:** A visual story holds one central transformation in the viewer's memory. Two competing theses flatten the climax and force every slide to carry twice the copy.

### Step 2: Pass the Sinatra Test
- **Step:** Identify **one flagship proof** so strong that if the audience believes this single example, they believe every smaller claim automatically ("If it works here, it works anywhere").
- **Key point:** Anchor the proof to real verifiable numbers, a named constraint, or an observable mechanism — never a generic slogan like "fast and scalable".
- **Why:** Audiences discount ten weak claims faster than they remember one undeniable proof.

### Step 3: Design the 5-Second Moment
- **Step:** Define the single visual frame (or 5-second motion beat) where the viewer sees the mechanism click without reading a paragraph.
- **Key point:** Ask: "If someone screenshots only ONE frame and shares it in chat, which frame carries the whole story?"
- **Why:** Visual narratives succeed when understanding happens perceptually (watching a bottleneck clear, a token route, or a curve drop), not by reading prose off a screen.

---

## 2. Narrative Arc Selector (No Fake Drama)

Choose the arc that matches the truth of the subject. Never force conflict where none exists.

| Arc | Structure | When to Use | When to Refuse |
|---|---|---|---|
| **Sparkline** | Oscillate between *What Is* (current friction/cost) and *What Could Be* (new state) -> escalate -> call to action | Pitch decks, architecture migrations, product launches, behavioral change | Pure technical explainers where the "old way" is not actually broken |
| **Kishotenketsu** | **Ki** (setup/context) -> **Sho** (development/how parts interact) -> **Ten** (twist, reframe, or surprising insight) -> **Ketsu** (synthesis/new mental model) | System maps, engineering explainers, research breakdowns, scroll stories | High-urgency commercial pitches that require an explicit contrast against status quo |

### Five Anti-Fake-Drama Refusals
1. **No strawman villain:** Do not invent an incompetent "legacy team" or "broken industry" just to manufacture tension.
2. **No artificial suspense:** Do not hide the thesis until slide 9; state the destination early so every step builds comprehension.
3. **No false dichotomy:** If the system trades latency for memory or simplicity for throughput, show the real tradeoff honestly.
4. **No filler transition slides:** Cut "Agenda", "Overview", and "Let's dive in" slides unless they double as a visual map of the system.
5. **No unearned crescendo:** Do not end a calm architectural explainer with marketing fireworks; match the closing energy to the subject.

---

## 3. Horizontal Logic & Claim-Headlines

### Step: Run the Horizontal Logic Test
- **Step:** Extract **only the headline** of every slide, scene, or scroll beat into a vertical list and read them in order.
- **Key point:** Reading those headlines alone must form a complete, causal argument from start to finish.
- **Why:** Viewers scan headlines first and skim visuals second. Topic labels force the audience to guess the takeaway; claim headlines deliver the takeaway instantaneously.

| Weak Topic Label (Reject) | Strong Claim Headline (Use) |
|---|---|
| `Caching Architecture` | `Edge cache cuts checkout p99 from 420ms to 38ms` |
| `Q3 Metrics.` | `Retention climbed 14 points after onboarding drop` |
| `Agent Pipeline` | `Two blind reviewers block regressions before merge` |

### Hard Copy Rules (Enforced by `scripts/story-lint.py`)
- **Zero trailing periods on display headlines:** Display titles end cleanly without `.`. **Why:** A period signals a prose sentence and creates an abrupt visual stop on large display type.
- **Verb + quantified delta on every connecting arrow:** Label transitions and diagram edges with action + number (e.g., `filters 94% noise`, `retries in 120ms`, `cuts 3 hops -> 1`), not vague nouns (`Data`, `Process`, `Flow`). **Why:** Unlabeled arrows force the viewer to reverse-engineer causality.
- **4-Attribute Metric Discipline:** Every metric shown in a visual story must carry all four attributes (either in the card or its immediate frame):
  1. **Before -> After** (or baseline vs. target)
  2. **Unit & Noun** (never a bare `"8"` or `"42%"` — write `"8 fact cards per call"` or `"42% fewer cold starts"`)
  3. **Instrument / Source** (e.g., `p99 synthetic probe`, `production billing log`)
  4. **Time Window / Moment** (e.g., `over 30 days`, `per deploy`)
  **Why:** Bare numbers without nouns, baselines, and windows invite skepticism and make frames meaningless when shared out of context.

---

## 4. Feeling Curve & 6-Axis Fingerprint Gate

### Feeling Curve (One Engineered Peak)
- **Step:** Score every beat from `1` (calm orientation) to `10` (peak insight or payoff) in your script table.
- **Key point:** Design **exactly ONE engineered peak** (score 9–10) at ~65–80% of the story, preceded by deliberate compression/quiet (score 3–4) and followed by a clear landing (score 5–6).
- **Why:** If every slide screams at energy `9`, nothing feels important and viewer fatigue sets in by beat 4. Contrast creates impact.

### 6-Axis Fingerprint Gate (Anti-Clone Check)
Before writing CSS, declare a unique coordinate across all six axes. If your choices match the generic AI default (*dark slate `#0f172a` + purple/cyan neon gradient + centered Inter cards + uniform fade-up*), **reject and redesign** (see [style-synthesis.md](style-synthesis.md)).

| Axis | What to Decide Explicitly | Generic Clone to Reject |
|---|---|---|
| **1. Palette Temperature** | Warm paper, cool daylight, deep ink-black, industrial bone, or brand-matched light/dark | Default `#0f172a` dark slate with purple-blue glow |
| **2. Layout Topology** | Asymmetric split, Swiss grid, horizontal track, broadsheet columns, or full-bleed canvas | Identical 3-column icon cards on every section |
| **3. Typographic Voice** | High-contrast display grotesque + crisp neo-grotesque body, or editorial serif + technical mono | Unstyled Inter/Roboto at uniform weights |
| **4. Motion Signature** | Mechanical snap, physical spring overshoot, camera glide, or editorial wipe | Uniform `opacity 0->1` fade on every element |
| **5. Spatial Density** | Deliberate breathing room vs. high-precision instrument grid, shifting between beats | Uniform medium padding everywhere |
| **6. Surface Materiality** | Matte paper grain, crisp hairline rules, halftone cutout ink, or flat architectural blocks | Glassmorphism blur cards with glowing borders |

### One Bespoke Signature Move
- **Step:** Invent **one** domain-earned visual or kinetic move unique to this story (e.g., a live diff shutter that wipes old latency into new latency, a packet token physically splitting at a gateway, or a single architectural diagram that transforms continuously across 5 scenes).
- **Key point:** Use it cleanly and sparingly so the audience remembers it.
- **Why:** One earned signature move beats twenty generic micro-animations that could belong to any slide deck on earth.

---

## 5. The Owner's Words

- **Step:** Ask for the story before proposing one: what the speaker believes, whom they argue with, what happened to them. Offer two or three different theses and argue for one. Then collect their exact phrases and build the titles from those.
- **Key point:** Keep the wording as given, even when a smoother one comes to mind. Shorten by cutting, not by rewriting. Name things the way the audience does: a shop sign says what a buyer would say, not what a strategist would.
- **The owner's title wins over the claim-headline rule** of section 3, even when it names a topic. Put the claim into the line under it.
- **Check for inflated claims:** a "law" that is only this week's news, a "revolution" that is a new feature. The audience forgives a modest word and remembers a false one.
- **Why:** a talk works when it sounds like the person on stage. Smooth generic phrasing is the first thing that gives the machine away.

---

## Pre-Code Inline Checklist

Before opening a format runbook or writing HTML/CSS, verify:
- [ ] One-sentence Bow & Arrow thesis written and approved.
- [ ] Sinatra Test proof and 5-Second Moment identified.
- [ ] Arc chosen (`Sparkline` or `Kishotenketsu`) with zero fake drama.
- [ ] Script table passes the Horizontal Logic test (claim headlines, zero trailing periods, 4-attribute metrics).
- [ ] Feeling Curve has one engineered peak and the 6-axis Fingerprint Gate + signature move are locked.

---

*Author: Serge Shima ([t.me/aimastersme](https://t.me/aimastersme) · [sergeshima.com](https://sergeshima.com) · [aimasters.me](https://aimasters.me)) · License: CC BY 4.0 — attribution required · Source: [smixs/visual-story](https://github.com/smixs/visual-story)*
