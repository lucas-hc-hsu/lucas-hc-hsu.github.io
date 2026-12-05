/* Research-focus animations on the homepage (_includes/research-focus-animation.html).

   Each animation rests on its finished frame (the poster) and downloads nothing until
   it is played. With a mouse it plays from the start while the pointer is over it and
   goes back to the finished frame when the pointer leaves (the owner's choice of
   2026-12-05). A tap, or Enter or Space on the focused tile, starts or stops it, for
   touch screens and keyboards. Under reduced motion hovering does nothing; only a tap
   or a key plays. One animation plays at a time. The bar under each animation fills
   as it plays and empties when it stops.

   Kept out of assets/js/_main.js on purpose: paperAnimations there plays every
   paper-animation video as soon as it scrolls into view, which is what these must
   not do. */
(function () {
  "use strict";

  var tiles = document.querySelectorAll(".research-focus__tile");
  if (!tiles.length) { return; }

  var FINISHED = 7.9;   /* seconds: the finished picture holds from about 8.1 s of the 9 s loop */
  var LENGTH = 8.1;     /* seconds: the bar is full once the picture is finished */
  var reduceMotion = false;
  try { reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches; } catch (e) { /* older browsers: keep hover playback */ }

  var videoOf = function (tile) { return tile.querySelector("video"); };
  var fillOf = function (tile) { return tile.querySelector(".research-focus__progress-fill"); };
  var isPlaying = function (tile) { return tile.classList.contains("is-playing"); };

  var label = function (tile, playing) {
    var text = tile.getAttribute("aria-label") || "";
    tile.setAttribute("aria-label", text.replace(/^(Play|Pause) animation/, playing ? "Pause animation" : "Play animation"));
    tile.setAttribute("aria-pressed", playing ? "true" : "false");
  };

  var draw = function (tile) {
    var video = videoOf(tile), fill = fillOf(tile);
    if (!fill) { return; }
    var share = isPlaying(tile) ? Math.min(1, video.currentTime / LENGTH) : 0;
    fill.style.transform = "scaleX(" + share + ")";
    if (isPlaying(tile)) { window.requestAnimationFrame(function () { draw(tile); }); }
  };

  var stop = function (tile) {
    var video = videoOf(tile);
    tile.classList.remove("is-playing");
    label(tile, false);
    video.pause();
    if (video.getAttribute("src")) {
      try { video.currentTime = FINISHED; } catch (e) { /* not seekable yet: the poster still shows */ }
    }
    draw(tile);
  };

  var start = function (tile) {
    var video = videoOf(tile);
    Array.prototype.forEach.call(tiles, function (other) { if (other !== tile && isPlaying(other)) { stop(other); } });
    if (!video.getAttribute("src")) { video.src = video.getAttribute("data-src"); }
    try { video.currentTime = 0; } catch (e) { /* metadata not loaded yet: it starts at 0 anyway */ }
    tile.classList.add("is-playing");
    label(tile, true);
    var playing = video.play();
    if (playing && playing.catch) { playing.catch(function () { stop(tile); }); }
    draw(tile);
  };

  var toggle = function (tile) { if (isPlaying(tile)) { stop(tile); } else { start(tile); } };

  Array.prototype.forEach.call(tiles, function (tile) {
    tile.addEventListener("pointerenter", function (event) {
      if (event.pointerType === "mouse" && !reduceMotion) { start(tile); }
    });
    tile.addEventListener("pointerleave", function (event) {
      if (event.pointerType === "mouse" && !reduceMotion) { stop(tile); }
    });
    /* click events do not carry the pointer type in every browser: take it from pointerdown */
    var lastPointer = "";
    tile.addEventListener("pointerdown", function (event) { lastPointer = event.pointerType; });
    tile.addEventListener("click", function () {
      /* a mouse already plays on hover; a click there would only stop it under the pointer */
      if (lastPointer === "mouse" && !reduceMotion) { return; }
      toggle(tile);
    });
    tile.addEventListener("keydown", function (event) {
      if (event.key === "Enter" || event.key === " ") { event.preventDefault(); toggle(tile); }
    });
  });

  /* switching the colour scheme hides one copy of each animation: stop them all */
  if ("MutationObserver" in window) {
    new MutationObserver(function () { Array.prototype.forEach.call(tiles, function (tile) { if (isPlaying(tile)) { stop(tile); } }); })
      .observe(document.documentElement, { attributes: true, attributeFilter: ["data-theme"] });
  }
})();
