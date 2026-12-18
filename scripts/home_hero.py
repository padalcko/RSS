"""Generate the shared interactive homepage hero in all three languages."""
from pathlib import Path
from html import escape
import json
import re

ROOT = Path(__file__).resolve().parents[1]
LANGS = {
    "uk": {
        "waiting": "Очікування", "processing": "Обробка", "validated": "Перевірено", "success": "Валідація успішна",
        "path": "index.html", "accent": "SEO та AI-автоматизація",
        "choose": "Оберіть сценарій",
        "noscript": "Для інтерактивної демонстрації потрібен JavaScript.", "progress": "Виконані перевірки", "workflow": "Етапи виконання",
        "terminal": "Журнал виконання", "run": "Запустити", "pause": "Пауза",
        "resume": "Продовжити", "again": "Повторити", "ready": "Готово до запуску",
        "running": "Виконується", "paused": "Призупинено", "done": "Демо завершено",
        "passed": "успішно", "failed": "потребує уваги",
        "scenarios": [
            ["Web", ["HTML", "Адаптивність", "Доступність", "Збірка"]],
            ["SEO / GEO", ["Індексація", "Метадані", "Schema", "Sitemap"]],
            ["AI / n8n", ["Вхідні дані", "Валідація", "Маршрут", "Результат"]],
        ],
        "shortLabels": [["HTML", "Адаптив.", "Доступ.", "Збірка"], ["Індекс.", "Метадані", "Schema", "Sitemap"], ["Вхід", "Валідац.", "Маршрут", "Результат"]],
    },
    "pl": {
        "waiting": "Oczekiwanie", "processing": "Przetwarzanie", "validated": "Zweryfikowano", "success": "Walidacja zakończona",
        "path": "pl/index.html", "accent": "SEO i automatyzacja AI",
        "choose": "Wybierz scenariusz",
        "noscript": "Interaktywne demo wymaga JavaScript.", "progress": "Ukończone kontrole", "workflow": "Etapy wykonania",
        "terminal": "Dziennik wykonania", "run": "Uruchom", "pause": "Pauza",
        "resume": "Wznów", "again": "Powtórz", "ready": "Gotowe do uruchomienia",
        "running": "W toku", "paused": "Wstrzymano", "done": "Demo zakończone",
        "passed": "poprawnie", "failed": "wymaga uwagi",
        "scenarios": [
            ["Web", ["HTML", "Responsywność", "Dostępność", "Build"]],
            ["SEO / GEO", ["Indeksowanie", "Metadane", "Schema", "Sitemap"]],
            ["AI / n8n", ["Dane wejściowe", "Walidacja", "Routing", "Wynik"]],
        ],
        "shortLabels": [["HTML", "Respons.", "Dostęp.", "Build"], ["Indeks.", "Meta", "Schema", "Sitemap"], ["Wejście", "Walid.", "Routing", "Wynik"]],
    },
    "en": {
        "waiting": "Waiting", "processing": "Processing", "validated": "Validated", "success": "Validation complete",
        "path": "en/index.html", "accent": "SEO and AI Automation",
        "choose": "Choose a scenario",
        "noscript": "The interactive demo requires JavaScript.", "progress": "Completed checks", "workflow": "Execution steps",
        "terminal": "Execution log", "run": "Run demo", "pause": "Pause",
        "resume": "Resume", "again": "Replay", "ready": "Ready to run",
        "running": "Running", "paused": "Paused", "done": "Demo complete",
        "passed": "passed", "failed": "needs attention",
        "scenarios": [
            ["Web", ["HTML", "Responsive", "Accessibility", "Build"]],
            ["SEO / GEO", ["Indexing", "Metadata", "Schema", "Sitemap"]],
            ["AI / n8n", ["Input", "Validation", "Routing", "Result"]],
        ],
        "shortLabels": [["HTML", "RWD", "Access", "Build"], ["Index", "Meta", "Schema", "Sitemap"], ["Input", "Validate", "Route", "Result"]],
    },
}

def panel(t):
    nodes = "".join(
        f'<li data-step="waiting"><span class="lab-step-icon" aria-hidden="true">{i+1:02}</span>'
        f'<span class="lab-step-label">{escape(t["shortLabels"][0][i])}</span><span class="lab-step-state" aria-hidden="true"></span></li>'
        for i, label in enumerate(t["scenarios"][0][1])
    )
    tabs = "".join(
        f'<button type="button" class="lab-tab" data-scenario="{i}" aria-pressed="{str(i == 0).lower()}">{escape(s[0])}</button>'
        for i, s in enumerate(t["scenarios"])
    )
    config = escape(json.dumps({k: v for k,v in t.items() if k not in ("path","accent")}, ensure_ascii=False), quote=True)
    return f'''<div class="home-lab" data-home-lab data-config="{config}">
  <div class="lab-atmosphere" aria-hidden="true"></div>
  <div class="lab-top"><span class="lab-heading"><span class="lab-heading-mark" aria-hidden="true"></span>Raccoon Lab</span></div>
  <noscript><p>{escape(t["noscript"])}</p></noscript>
  <div class="lab-stage">
    <div class="lab-controls" hidden><div class="lab-tabs" role="group" aria-label="{escape(t["choose"])}">{tabs}</div><button class="lab-run" type="button" data-run>{escape(t["run"])}</button></div>
    <div class="lab-chart" aria-label="{escape(t["progress"])}">
      <div class="lab-chart-head"><span class="lab-chart-label">{escape(t["progress"])}</span><span class="lab-count" data-count>0<span>/4</span></span></div>
      <svg viewBox="0 0 320 112" role="presentation" aria-hidden="true" focusable="false">
        <defs><linearGradient id="home-lab-fill" x1="0" x2="0" y1="0" y2="1"><stop stop-color="#8175e9" stop-opacity=".32"/><stop offset="1" stop-color="#8175e9" stop-opacity="0"/></linearGradient></defs>
        <path class="lab-gridlines" d="M8 16H312 M8 42H312 M8 68H312 M8 94H312 M8 16V94 M84 16V94 M160 16V94 M236 16V94 M312 16V94"/>
        <path class="lab-area" data-area d="M8 94 L8 94 Z" fill="url(#home-lab-fill)"/>
        <path class="lab-line" data-line d="M8 94"/>
        <circle class="lab-point" data-point cx="8" cy="94" r="5"/>
      </svg>
      <div class="lab-axis" aria-hidden="true"><span>00</span><span>01</span><span>02</span><span>03</span><span>04</span></div>
    </div>
    <div class="lab-mascot" aria-hidden="true"><img src="/images/brand/raccoon-trishula.webp" width="1024" height="1024" alt="" decoding="async"></div>
    <div class="lab-workflow-wrap">
      <span class="lab-workflow-title">{escape(t["workflow"])}</span>
      <div class="lab-workflow-visual">
        <svg class="lab-connections" viewBox="0 0 400 90" preserveAspectRatio="none" aria-hidden="true" focusable="false"><path data-link d="M50 45 H150"/><path data-link d="M150 45 H250"/><path data-link d="M250 45 H350"/><circle data-pulse cx="50" cy="45" r="5"/></svg>
        <ol class="lab-workflow" aria-label="{escape(t["workflow"])}">{nodes}</ol>
      </div>
      <span class="lab-validation" data-validation role="status" aria-live="polite"></span>
    </div>
    <div class="lab-terminal" aria-label="{escape(t["terminal"])}">
      <div class="lab-terminal-head"><span class="lab-terminal-dots" aria-hidden="true">● ● ●</span><span>{escape(t["terminal"])}</span><span class="lab-status" data-status role="status">{escape(t["ready"])}</span></div>
      <div class="lab-logs" data-logs><div class="lab-log-command"><span aria-hidden="true">$ </span>raccoon demo --web</div><div class="lab-log-placeholder">{escape(t["ready"])}</div></div>
    </div>
  </div>
</div>'''

def render(t):
    p = ROOT / t["path"]
    html = p.read_text(encoding="utf-8")
    pattern = r'<section class="hero(?: home-lab-hero)?" id="studio">.*?</section>'
    match = re.search(pattern, html, re.S)
    if not match or len(re.findall(pattern, html, re.S)) != 1:
        raise ValueError(f"{p}: expected exactly one homepage hero")
    left = re.search(r'<div class="hero-left">.*?</div></div>', match[0], re.S)
    if not left:
        raise ValueError(f"{p}: hero content not found")
    copy = left[0]
    accent = escape(t["accent"])
    if f'<span class="home-lab-accent">{accent}</span>' not in copy and 'home-lab-nowrap' not in copy:
        if accent not in copy:
            raise ValueError(f"{p}: expected accent not found")
        copy = copy.replace(accent, f'<span class="home-lab-accent">{accent}</span>', 1)
    if t["path"] == "index.html" and 'home-lab-nowrap' not in copy:
        copy = copy.replace('AI-автоматизація', '<span class="home-lab-nowrap">AI-автоматизація</span>', 1)
    section = '<section class="hero home-lab-hero" id="studio">\n<div class="hero-inner container">\n' + copy + '\n' + panel(t) + '\n</div>\n</section>'
    html = html[:match.start()] + section + html[match.end():]
    if '/styles/home-hero.css' not in html:
        html = html.replace('</head>', '  <link rel="stylesheet" href="/styles/home-hero.css">\n  <script defer src="/script/home-hero.js"></script>\n</head>', 1)
    p.write_text(html, encoding="utf-8")

if __name__ == "__main__":
    for translations in LANGS.values():
        render(translations)
