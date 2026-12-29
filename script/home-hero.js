(() => {
  'use strict';
  const panel = document.querySelector('[data-home-geo]');
  if (!panel) return;
  const config = JSON.parse(panel.dataset.config);
  const names = ['ChatGPT','Perplexity','Gemini'];
  const icons = ['✳','◈','✦'];
  const tabs = Array.from(panel.querySelectorAll('[data-provider]'));
  const $ = selector => panel.querySelector(selector);
  const playback = $('[data-playback]');
  const motion = window.matchMedia('(prefers-reduced-motion: reduce)');
  let current = 0, playing = !motion.matches, timer, visible = true;
  function show(index, animate) {
    current = index;
    const ex = config.examples[index];
    tabs.forEach((tab, i) => tab.setAttribute('aria-pressed', String(i === index)));
    $('[data-question]').textContent = ex[0];
    $('[data-provider-name]').textContent = names[index];
    $('[data-icon]').textContent = icons[index];
    // These are prewritten, localized examples; never claim an actual provider response.
    const parts = ex[1].split(/<strong>|<\/strong>/);
    const answer = $('[data-answer]');
    const strong = document.createElement('strong');
    strong.textContent = parts[1] || '';
    answer.replaceChildren(parts[0] || '', strong, parts[2] || '');
    $('[data-source-avatar]').textContent = ex[2];
    $('[data-source-name]').textContent = ex[3];
    $('[data-source-label]').textContent = ex[4];
    $('[data-source]').href = ex[5];
    $('[data-case]').href = config.prefix + '/cases/' + ex[6] + '/';
    const body = $('[data-example]');
    body.classList.remove('geo-sequence');
    if (animate && !motion.matches) { void body.offsetWidth; body.classList.add('geo-sequence'); }
  }
  function schedule() {
    clearInterval(timer);
    playback.textContent = playing ? 'Ⅱ' : '▶';
    playback.setAttribute('aria-label', playing ? config.pause : config.play);
    playback.title = playing ? config.pause : config.play;
    if (playing && visible && !document.hidden) timer = setInterval(() => show((current + 1) % config.examples.length, true), 7000);
  }
  tabs.forEach((tab, index) => tab.addEventListener('click', () => { show(index, true); schedule(); }));
  playback.addEventListener('click', () => { playing = !playing; schedule(); });
  document.addEventListener('visibilitychange', schedule);
  motion.addEventListener('change', () => { if (motion.matches) playing = false; schedule(); });
  if ('IntersectionObserver' in window) {
    new IntersectionObserver(([entry]) => { visible = entry.isIntersecting; schedule(); }, {threshold:0.1}).observe(panel);
  }
  $('[data-controls]').hidden = false;
  playback.hidden = false;
  schedule();
})();
