(() => {
  'use strict';
  const panel = document.querySelector('[data-home-lab]');
  if (!panel) return;
  const t = JSON.parse(panel.dataset.config);
  const tabs = [...panel.querySelectorAll('[data-scenario]')];
  const steps = [...panel.querySelectorAll('[data-step]')];
  const run = panel.querySelector('[data-run]');
  const logs = panel.querySelector('[data-logs]');
  const status = panel.querySelector('[data-status]');
  const count = panel.querySelector('[data-count]');
  const line = panel.querySelector('[data-line]');
  const area = panel.querySelector('[data-area]');
  const point = panel.querySelector('[data-point]');
  const pulse = panel.querySelector('[data-pulse]');
  const links = [...panel.querySelectorAll('[data-link]')];
  const validation = panel.querySelector('[data-validation]');
  const motion = window.matchMedia('(prefers-reduced-motion: reduce)');
  const keys = ['web', 'seo', 'automation'];
  // Local sample data only. Each check executes against fixtures or a real browser
  // capability; these are not audits of this website or external API calls.
  const sample = {
    html: '<main><h1>Demo</h1><a href="/demo/">Demo</a></main>',
    breaks: [320, 768, 1440],
    robots: 'index,follow',
    title: 'Raccoon demo',
    schema: { '@context': 'https://schema.org', '@type': 'WebPage' },
    sitemap: ['/demo/'],
    lead: { id: 'DEMO-01', email: 'demo@example.com' }
  };
  const doc = new DOMParser().parseFromString(sample.html, 'text/html');
  const tests = [
    [() => doc.querySelectorAll('h1').length === 1,
      () => sample.breaks.every((w, i, a) => w >= 320 && (!i || w > a[i - 1])),
      () => [...doc.querySelectorAll('a')].every(a => a.textContent.trim() && a.hasAttribute('href')),
      () => Boolean(doc.querySelector('main') && doc.querySelector('a'))],
    [() => !sample.robots.includes('noindex'),
      () => sample.title.length > 0 && sample.title.length <= 60,
      () => sample.schema['@type'] === 'WebPage',
      () => sample.sitemap.includes('/demo/')],
    [() => Boolean(sample.lead.id),
      () => /^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(sample.lead.email),
      () => (sample.lead.email ? 'review' : 'reject') === 'review',
      () => JSON.parse(JSON.stringify(sample.lead)).id === sample.lead.id]
  ];
  let scenario = 0, completed = 0, state = 'ready', timer = 0, cycleTimer = 0;
  let visible = true, autoStarted = false, autoPaused = false, userPaused = false;
  function log(content, className) {
    const row = document.createElement('div');
    row.className = className;
    row.textContent = content;
    logs.append(row);
    logs.scrollTop = logs.scrollHeight;
  }
  function chart() {
    count.firstChild.nodeValue = String(completed);
    const points = Array.from({ length: completed + 1 }, (_, i) => [8 + 76 * i, 94 - 18 * i]);
    const d = points.map(([x, y], i) => (i ? 'L' : 'M') + x + ' ' + y).join(' ');
    const [x,y] = points[points.length - 1];
    line.setAttribute('d', d);
    area.setAttribute('d', d + ' L' + x + ' 94 L8 94 Z');
    point.setAttribute('cx', x);
    point.setAttribute('cy', y);
  }
  function controls(next) {
    state = next;
    status.textContent = t[next];
    run.textContent = t[({ ready: 'run', running: 'pause', paused: 'resume', done: 'again' })[next]];
  }
  function reset() {
    clearTimeout(timer);
    clearTimeout(cycleTimer);
    completed = 0;
    steps.forEach((s, i) => {
      s.dataset.step = 'waiting';
      s.querySelector('.lab-step-icon').textContent = String(i + 1).padStart(2, '0');
      s.querySelector('.lab-step-label').textContent = t.shortLabels[scenario][i];
      s.setAttribute('aria-label', t.scenarios[scenario][1][i] + ': ' + t.waiting);
    });
    tabs.forEach((b, i) => b.setAttribute('aria-pressed', String(i === scenario)));
    panel.dataset.running = 'false';
    pulse.setAttribute('cx', '50');
    links.forEach(link => { link.dataset.state = 'waiting'; });
    validation.textContent = '';
    logs.replaceChildren();
    log('$ raccoon demo --' + keys[scenario], 'lab-log-command');
    chart();
    controls('ready');
  }
  function check() {
    const number = completed;
    let passed = false;
    try { passed = Boolean(tests[scenario][number]()); } catch (_) { /* report failed check */ }
    steps[number].dataset.step = passed ? 'validated' : 'failed';
    steps[number].querySelector('.lab-step-icon').textContent = passed ? '✓' : '!';
    steps[number].setAttribute('aria-label', t.scenarios[scenario][1][number] + ': ' + t[passed ? 'validated' : 'failed']);
    if (number && passed && steps[number - 1].dataset.step === 'validated') links[number - 1].dataset.state = 'validated';
    log((passed ? '✓ ' : '! ') + t.scenarios[scenario][1][number] + ' — ' + t[passed ? 'passed' : 'failed'], passed ? 'lab-log-pass' : 'lab-log-fail');
    completed++;
    chart();
  }
  function next() {
    if (state !== 'running') return;
    if (completed === steps.length) {
      panel.dataset.running = 'false';
      controls('done');
      if (steps.every(s => s.dataset.step === 'validated')) validation.textContent = '✓ ' + t.success;
      scheduleCycle();
      return;
    }
    steps[completed].dataset.step = 'processing';
    steps[completed].setAttribute('aria-label', t.scenarios[scenario][1][completed] + ': ' + t.processing);
    pulse.setAttribute('cx', String(50 + 100 * completed));
    timer = setTimeout(() => { check(); next(); }, 950);
  }
  function scheduleCycle() {
    clearTimeout(cycleTimer);
    if (!motion.matches && visible && !document.hidden && !userPaused) {
      cycleTimer = setTimeout(() => {
        scenario = (scenario + 1) % t.scenarios.length;
        reset();
        start();
      }, 1700);
    }
  }
  function start() {
    autoPaused = false;
    userPaused = false;
    controls('running');
    panel.dataset.running = 'true';
    log('$ verify ' + keys[scenario], 'lab-log-command');
    if (motion.matches) {
      while (completed < steps.length) check();
      panel.dataset.running = 'false';
      controls('done');
      if (steps.every(s => s.dataset.step === 'validated')) validation.textContent = '✓ ' + t.success;
    } else next();
  }
  function pause(manual = false) {
    clearTimeout(timer);
    clearTimeout(cycleTimer);
    if (manual) userPaused = true;
    panel.dataset.running = 'false';
    controls('paused');
  }
  function maybeAutoStart() {
    if (!autoStarted && visible && !document.hidden) {
      autoStarted = true;
      if (!motion.matches) start();
    }
  }
  run.addEventListener('click', () => {
    autoStarted = true;
    autoPaused = false;
    if (state === 'running') return pause(true);
    if (state === 'done') reset();
    start();
  });
  tabs.forEach((tab, index) => tab.addEventListener('click', () => {
    autoStarted = true;
    scenario = index;
    reset();
    start();
  }));
  function handleVisibility() {
    if (!visible || document.hidden) {
      clearTimeout(cycleTimer);
      if (state === 'running') { autoPaused = true; pause(); }
    } else if (autoPaused && state === 'paused') start();
    else if (state === 'done') scheduleCycle();
    else maybeAutoStart();
  }
  document.addEventListener('visibilitychange', handleVisibility);
  motion.addEventListener('change', () => {
    if (motion.matches && state === 'running') {
      clearTimeout(timer);
      start();
    }
  });
  reset();
  panel.querySelector('.lab-controls').hidden = false;
  if ('IntersectionObserver' in window) {
    visible = false;
    new IntersectionObserver(([entry]) => {
      visible = entry.isIntersecting;
      handleVisibility();
    }, { threshold: .22 }).observe(panel);
  } else maybeAutoStart();
})();
