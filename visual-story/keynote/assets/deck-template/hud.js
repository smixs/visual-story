/* Persistent code strip, focused terminal loops, and SVG step orchestration. */

(() => {
  const deck = document.getElementById("deck");
  if (!deck) return;

  const isPrint = document.body.classList.contains("is-print");
  const reducedMotion = matchMedia("(prefers-reduced-motion: reduce)");
  const stepTimers = new Set();
  const terminalStates = new WeakMap();
  let activeTerminal = null;

  const terminalLines = [
    "$ bun test --changed",
    "typecheck · lint · mutation",
    "acceptance: real action passed",
  ];

  const stripLines = [
    "scope locked",
    "bun test --changed",
    "511 tests passed",
    "typecheck clean",
    "acceptance verified",
    "worktree ready",
    "deploy sha matched",
    "live smoke passed",
  ];

  function makeElement(className, text = "") {
    const element = document.createElement("div");
    element.className = className;
    element.textContent = text;
    return element;
  }

  function installCodeStrip() {
    if (document.querySelector(".code-strip")) return;

    const strip = makeElement("code-strip");
    strip.setAttribute("aria-hidden", "true");
    const track = makeElement("code-strip__track");

    for (let copy = 0; copy < 2; copy += 1) {
      const sequence = makeElement("code-strip__sequence");
      if (copy === 1) sequence.setAttribute("aria-hidden", "true");
      stripLines.forEach((text) => {
        const item = document.createElement("span");
        item.textContent = text;
        sequence.append(item);
      });
      track.append(sequence);
    }

    strip.append(track);
    document.body.append(strip);
  }

  function installTerminal(slide) {
    const media = slide.querySelector(".slide__media");
    if (!media || media.querySelector(".code-hud")) return;

    const hud = makeElement("code-hud");
    hud.setAttribute("aria-hidden", "true");

    const head = makeElement("code-hud__head");
    head.append(
      Object.assign(document.createElement("span"), { textContent: "code at work" }),
      Object.assign(document.createElement("span"), { textContent: "live gate" }),
    );

    const terminal = makeElement("code-hud__terminal");
    const typed = terminalLines.map(() => {
      const line = makeElement("code-hud__line");
      const value = document.createElement("span");
      value.className = "code-hud__typed";
      line.append(value);
      terminal.append(line);
      return value;
    });

    const status = makeElement("code-hud__status");
    const tests = document.createElement("span");
    tests.append("tests ");
    const testsValue = document.createElement("b");
    testsValue.textContent = "507";
    tests.append(testsValue, "/511");

    const context = document.createElement("span");
    context.append("ctx ");
    const contextValue = document.createElement("b");
    contextValue.textContent = "52%";
    const cursor = document.createElement("span");
    cursor.className = "code-hud__cursor";
    cursor.textContent = "▊";
    context.append(contextValue, cursor);
    status.append(tests, context);

    hud.append(head, terminal, status);
    media.append(hud);

    terminalStates.set(slide, {
      slide,
      hud,
      typed,
      testsValue,
      contextValue,
      lineIndex: 0,
      charIndex: 0,
      counterTick: 0,
      phase: "typing",
      timer: null,
      counterTimer: null,
      running: false,
    });
  }

  function clearTimer(state) {
    if (state.timer !== null) {
      clearTimeout(state.timer);
      state.timer = null;
    }
  }

  function schedule(state, callback, delay) {
    clearTimer(state);
    state.timer = setTimeout(() => {
      state.timer = null;
      if (state.running) callback();
    }, delay);
  }

  function finishReset(state) {
    state.typed.forEach((line) => { line.textContent = ""; });
    state.lineIndex = 0;
    state.charIndex = 0;
    state.phase = "typing";
    state.hud.classList.remove("is-resetting");
    typeNextCharacter(state);
  }

  function beginReset(state) {
    state.phase = "reset";
    state.hud.classList.add("is-resetting");
    schedule(state, () => finishReset(state), 180);
  }

  function typeNextCharacter(state) {
    if (!state.running) return;

    if (state.lineIndex >= terminalLines.length) {
      state.phase = "hold";
      schedule(state, () => beginReset(state), 2200);
      return;
    }

    const text = terminalLines[state.lineIndex];
    const line = state.typed[state.lineIndex];
    if (state.charIndex < text.length) {
      state.charIndex += 1;
      line.textContent = text.slice(0, state.charIndex);
      schedule(state, () => typeNextCharacter(state), 34);
      return;
    }

    state.lineIndex += 1;
    state.charIndex = 0;
    schedule(state, () => typeNextCharacter(state), 140);
  }

  function tickCounters(state) {
    state.counterTick += 1;
    const testCycle = state.counterTick % 7;
    const tests = 507 + Math.min(testCycle, 4);
    const context = 46 + ((state.counterTick * 7) % 31);
    state.testsValue.textContent = String(tests);
    state.contextValue.textContent = `${context}%`;
  }

  function showTerminalFinalState(state) {
    state.typed.forEach((line, index) => {
      line.textContent = terminalLines[index];
    });
    state.testsValue.textContent = "511";
    state.contextValue.textContent = "64%";
    state.hud.classList.remove("is-resetting");
  }

  function pauseTerminal(state) {
    if (!state) return;
    state.running = false;
    clearTimer(state);
    if (state.counterTimer !== null) {
      clearInterval(state.counterTimer);
      state.counterTimer = null;
    }
  }

  function resumeTerminal(state) {
    if (!state) return;
    if (isPrint || reducedMotion.matches) {
      showTerminalFinalState(state);
      return;
    }

    state.running = true;
    if (state.phase === "reset") {
      schedule(state, () => finishReset(state), 0);
    } else if (state.phase === "hold") {
      schedule(state, () => beginReset(state), 1200);
    } else {
      typeNextCharacter(state);
    }

    tickCounters(state);
    state.counterTimer = setInterval(() => tickCounters(state), 1200);
  }

  function clearStepTimers() {
    stepTimers.forEach((timer) => clearTimeout(timer));
    stepTimers.clear();
  }

  function revealSvgSteps(activeSlide) {
    clearStepTimers();
    deck.querySelectorAll(".slide__media .step").forEach((step) => {
      step.classList.remove("is-shown");
    });

    if (!activeSlide) return;
    const steps = [...activeSlide.querySelectorAll(".slide__media .step")]
      .sort((a, b) => Number(a.dataset.step || 0) - Number(b.dataset.step || 0));

    steps.forEach((step, index) => {
      if (isPrint || reducedMotion.matches) {
        step.classList.add("is-shown");
        return;
      }

      const timer = setTimeout(() => {
        step.classList.add("is-shown");
        stepTimers.delete(timer);
      }, 100 + index * 45);
      stepTimers.add(timer);
    });
  }

  function syncActiveSlide(slide = deck.querySelector(".slide.is-active")) {
    revealSvgSteps(slide);

    const nextTerminal = slide ? terminalStates.get(slide) : null;
    if (activeTerminal !== nextTerminal) pauseTerminal(activeTerminal);
    activeTerminal = nextTerminal;
    resumeTerminal(activeTerminal);
  }

  installCodeStrip();
  deck.querySelectorAll('.slide[data-hud="1"]').forEach(installTerminal);

  deck.addEventListener("deck:slidechange", (event) => {
    syncActiveSlide(event.detail?.slide);
  });

  reducedMotion.addEventListener("change", () => {
    pauseTerminal(activeTerminal);
    syncActiveSlide();
  });

  syncActiveSlide();
})();
