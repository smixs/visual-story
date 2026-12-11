/* Diagram flow and slide-state bridge. No animation library required. */

(() => {
  const deck = document.getElementById("deck");
  if (!deck) return;

  function installDiagramFlow(root = deck) {
    root.querySelectorAll(".slide__media--diagram svg").forEach((svg) => {
      const arrows = svg.querySelectorAll(
        "path[marker-end], line[marker-end], polyline[marker-end]",
      );

      arrows.forEach((arrow) => arrow.classList.add("motion-flow"));
      svg.dataset.flowCount = String(arrows.length);
    });
  }

  function syncSlide(slide = deck.querySelector(".slide.is-active")) {
    if (!slide) return;
    document.body.dataset.slideTheme = slide.dataset.theme || "light";
    document.body.dataset.slideKind = slide.classList.contains("slide--info")
      ? "info"
      : "regular";
  }

  deck.addEventListener("deck:slidechange", (event) => {
    syncSlide(event.detail?.slide);
  });

  installDiagramFlow();
  syncSlide();
})();
