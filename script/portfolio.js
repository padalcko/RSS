(() => {
  const carousel = document.querySelector("[data-portfolio-carousel]");
  if (!carousel || !Element.prototype.animate || !window.IntersectionObserver || !window.ResizeObserver) return;

  const viewport = carousel.querySelector(".portfolio-viewport");
  const track = carousel.querySelector(".home-cases-grid");
  const cards = Array.from(track.children);
  const controls = carousel.querySelector("[data-portfolio-controls]");
  const indicators = controls.querySelector("[data-portfolio-indicators]");
  const toggle = controls.querySelector("[data-portfolio-toggle]");
  const announcement = controls.querySelector("[data-portfolio-announcement]");
  const reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)");
  const autoplayInterval = 6000;
  const pending = [];
  let plannedIndex = 0;
  let timer;
  let moving = false;
  let visible = false;
  let hovered = window.matchMedia("(hover: hover)").matches && carousel.matches(":hover");
  let paused = reducedMotion.matches;
  let gesture;
  let suppressClick = false;

  function wrap(index) {
    return (index + cards.length) % cards.length;
  }

  const buttons = cards.map((card, index) => {
    const button = document.createElement("button");
    const title = card.querySelector("h3").textContent;
    button.type = "button";
    button.setAttribute("aria-label", `${indicators.dataset.selectLabel} ${index + 1}: ${title}`);
    button.setAttribute("aria-controls", viewport.id);
    button.addEventListener("click", () => select(index));
    indicators.append(button);
    return button;
  });

  function updatePosition() {
    const visibleCount = Number(getComputedStyle(track).getPropertyValue("--portfolio-visible"));
    const current = cards.indexOf(track.firstElementChild);
    const displayed = Array.from(track.children).slice(0, visibleCount);
    const focusWillBeHidden = cards.some(card => card.contains(document.activeElement) && !displayed.includes(card));

    displayed.forEach(card => { card.inert = false; });
    if (focusWillBeHidden) {
      displayed[0].querySelector("a").focus({ preventScroll: true });
    }
    cards.forEach(card => { card.inert = !displayed.includes(card); });
    buttons.forEach((button, index) => {
      if (index === current) button.setAttribute("aria-current", "true");
      else button.removeAttribute("aria-current");
    });
  }

  function schedule(delay = autoplayInterval) {
    clearTimeout(timer);
    if (paused || moving || !visible || document.hidden || hovered || gesture ||
        carousel.contains(document.activeElement)) return;
    timer = setTimeout(() => enqueue(1, false), delay);
  }

  async function step(direction) {
    if (direction === -1) track.prepend(track.lastElementChild);
    const first = track.firstElementChild;
    if (!reducedMotion.matches) {
      const offset = first.getBoundingClientRect().left - first.nextElementSibling.getBoundingClientRect().left;
      const shifted = `translateX(${offset}px)`;
      const animation = track.animate(
        direction === 1 ? [{ transform: "none" }, { transform: shifted }] :
          [{ transform: shifted }, { transform: "none" }],
        { duration: 450, easing: "ease-in-out", fill: "both" }
      );
      await animation.finished;
      if (direction === 1) track.append(first);
      animation.cancel();
    } else if (direction === 1) {
      track.append(first);
    }
    updatePosition();
  }

  async function run() {
    if (moving || !pending.length) return;
    moving = true;
    let remainingDelay = autoplayInterval;
    while (pending.length) {
      const { direction, manual } = pending.shift();
      const start = performance.now();
      await step(direction);
      if (manual) {
        const index = cards.indexOf(track.firstElementChild);
        announcement.textContent = `${index + 1} / ${cards.length} · ${cards[index].querySelector("h3").textContent}`;
      }
      remainingDelay = manual ? autoplayInterval : autoplayInterval - (performance.now() - start);
    }
    moving = false;
    schedule(remainingDelay);
  }

  function enqueue(direction, manual) {
    clearTimeout(timer);
    plannedIndex = wrap(plannedIndex + direction);
    pending.push({ direction, manual });
    run();
  }

  function select(index) {
    schedule();
    const distance = wrap(index - plannedIndex);
    const direction = distance <= cards.length / 2 ? 1 : -1;
    const steps = direction === 1 ? distance : cards.length - distance;
    for (let count = 0; count < steps; count += 1) enqueue(direction, true);
  }

  function updateToggle() {
    toggle.classList.toggle("is-paused", paused);
    toggle.setAttribute("aria-label", paused ? toggle.dataset.playLabel : toggle.dataset.pauseLabel);
    schedule();
  }

  controls.querySelector("[data-portfolio-previous]").addEventListener("click", () => enqueue(-1, true));
  controls.querySelector("[data-portfolio-next]").addEventListener("click", () => enqueue(1, true));
  toggle.addEventListener("click", () => {
    paused = !paused;
    updateToggle();
  });

  carousel.addEventListener("keydown", event => {
    if (event.altKey || event.ctrlKey || event.metaKey || event.shiftKey) return;
    switch (event.key) {
      case "ArrowLeft": enqueue(-1, true); break;
      case "ArrowRight": enqueue(1, true); break;
      case "Home": select(0); break;
      case "End": select(cards.length - 1); break;
      default: return;
    }
    event.preventDefault();
  });

  viewport.addEventListener("pointerdown", event => {
    suppressClick = false;
    if (event.pointerType === "mouse" || !event.isPrimary) return;
    gesture = { id: event.pointerId, x: event.clientX, y: event.clientY };
    schedule();
  });
  viewport.addEventListener("pointerup", event => {
    if (gesture?.id !== event.pointerId) return;
    const x = event.clientX - gesture.x;
    const y = event.clientY - gesture.y;
    gesture = undefined;
    if (Math.abs(x) >= 36 && Math.abs(x) > Math.abs(y)) {
      suppressClick = true;
      enqueue(x < 0 ? 1 : -1, true);
    } else {
      schedule();
    }
  });
  viewport.addEventListener("pointercancel", event => {
    if (gesture?.id !== event.pointerId) return;
    gesture = undefined;
    schedule();
  });
  viewport.addEventListener("click", event => {
    if (!suppressClick || !event.detail) return;
    suppressClick = false;
    event.preventDefault();
    event.stopPropagation();
  }, true);

  carousel.addEventListener("pointerenter", event => {
    if (event.pointerType !== "mouse") return;
    hovered = true;
    schedule();
  });
  carousel.addEventListener("pointerleave", event => {
    if (event.pointerType !== "mouse") return;
    hovered = false;
    schedule();
  });
  carousel.addEventListener("focusin", () => schedule());
  carousel.addEventListener("focusout", () => queueMicrotask(() => schedule()));
  document.addEventListener("visibilitychange", () => schedule());
  reducedMotion.addEventListener("change", event => {
    if (event.matches) paused = true;
    updateToggle();
  });

  viewport.removeAttribute("tabindex");
  carousel.classList.add("is-enhanced");
  controls.hidden = false;
  updatePosition();
  updateToggle();
  new ResizeObserver(() => {
    if (!moving) updatePosition();
  }).observe(viewport);
  new IntersectionObserver(([entry]) => {
    visible = entry.isIntersecting;
    schedule();
  }).observe(viewport);
})();
