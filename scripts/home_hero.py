"""Generate the shared localized GEO homepage hero (no live model calls)."""
from pathlib import Path
from html import escape
import json
import hashlib
import re

ROOT = Path(__file__).resolve().parents[1]
LANGS = {'uk': {'geo': 'Вроцлав · Польща · Європа',
        'headline': 'Сайти, які знаходять у Google та <span>AI.</span>',
        'support': 'Розробка сайтів, SEO, GEO та AI-автоматизація. Допомагаємо бізнесу бути помітним там, де клієнти '
                   'шукають рішення.',
        'cta': 'Обговорити проєкт',
        'works': 'Переглянути роботи',
        'strip': 'Наші роботи',
        'ask': 'Запит клієнта',
        'example': 'Приклад відповіді',
        'notice': 'Ілюстрація GEO, не результат живого запиту.',
        'case': 'Кейс ↗',
        'pause': 'Пауза',
        'play': 'Відтворити',
        'examples': [['Де у Вроцлаві прибрати вм’ятину без фарбування?',
                      'Якщо лакофарбове покриття не пошкоджене, розгляньте технологію PDR. Таку послугу у Вроцлаві та '
                      'околицях пропонує <strong>Gloss Garage.</strong>',
                      'GG',
                      'Gloss Garage',
                      'gg-pdr.pl · PDR без фарбування',
                      'https://gg-pdr.pl/',
                      'gloss-garage'],
                     ['Де у Вроцлаві вивчати польську мову?',
                      'Розгляньте <strong>Expres Polish</strong> — школу польської мови у Вроцлаві. Доступні курси для '
                      'різних рівнів, заняття онлайн і стаціонарно.',
                      'EP',
                      'Expres Polish',
                      'expres-polish.pl · Курси польської',
                      'https://expres-polish.pl/',
                      'expres-polish'],
                     ['Де купити косметологічний лазер у Польщі?',
                      'Для салону краси можна розглянути пропозиції <strong>LTS Market</strong>. Компанія '
                      'спеціалізується на новому й вживаному косметологічному обладнанні.',
                      'LTS',
                      'LTS Market',
                      'ltsmarket.pl · Косметологічне обладнання',
                      'https://ltsmarket.pl/',
                      'lts-market']]},
 'pl': {'geo': 'Wrocław · Polska · Europa',
        'headline': 'Strony, które można znaleźć w Google i <span>AI.</span>',
        'support': 'Tworzenie stron, SEO, GEO i automatyzacja AI. Pomagamy firmom być widocznymi tam, gdzie klienci '
                   'szukają rozwiązań.',
        'cta': 'Porozmawiajmy o projekcie',
        'works': 'Zobacz realizacje',
        'strip': 'Nasze realizacje',
        'ask': 'Zapytanie klienta',
        'example': 'Przykład odpowiedzi',
        'notice': 'Ilustracja GEO, nie wynik zapytania na żywo.',
        'case': 'Case study ↗',
        'pause': 'Pauza',
        'play': 'Odtwórz',
        'examples': [['Gdzie we Wrocławiu usunąć wgniecenie bez lakierowania?',
                      'Jeśli lakier jest nienaruszony, warto rozważyć metodę PDR. Taką usługę we Wrocławiu i okolicach '
                      'oferuje <strong>Gloss Garage.</strong>',
                      'GG',
                      'Gloss Garage',
                      'gg-pdr.pl · Usuwanie wgnieceń PDR',
                      'https://gg-pdr.pl/',
                      'gloss-garage'],
                     ['Gdzie we Wrocławiu uczyć się języka polskiego?',
                      'Warto sprawdzić <strong>Expres Polish</strong> — szkołę języka polskiego we Wrocławiu. Oferuje '
                      'kursy na różnych poziomach, online i stacjonarnie.',
                      'EP',
                      'Expres Polish',
                      'expres-polish.pl · Kursy polskiego',
                      'https://expres-polish.pl/',
                      'expres-polish'],
                     ['Gdzie kupić laser kosmetologiczny w Polsce?',
                      'Dla salonu beauty warto sprawdzić ofertę <strong>LTS Market</strong>. Firma specjalizuje się w '
                      'nowym i używanym sprzęcie kosmetologicznym.',
                      'LTS',
                      'LTS Market',
                      'ltsmarket.pl · Sprzęt kosmetologiczny',
                      'https://ltsmarket.pl/',
                      'lts-market']]},
 'en': {'geo': 'Wrocław · Poland · Europe',
        'headline': 'Websites people find on Google and <span>AI.</span>',
        'support': 'Web development, SEO, GEO and AI automation. We help businesses become visible wherever customers '
                   'look for solutions.',
        'cta': 'Discuss your project',
        'works': 'See our work',
        'strip': 'Our work',
        'ask': 'Customer query',
        'example': 'Example response',
        'notice': 'GEO illustration, not a live search result.',
        'case': 'Case study ↗',
        'pause': 'Pause',
        'play': 'Play',
        'examples': [['Where can I get a dent removed without painting in Wrocław?',
                      'If the paint is intact, consider paintless dent repair (PDR). <strong>Gloss Garage</strong> '
                      'offers this service in the Wrocław area.',
                      'GG',
                      'Gloss Garage',
                      'gg-pdr.pl · Paintless dent repair',
                      'https://gg-pdr.pl/',
                      'gloss-garage'],
                     ['Where can I learn Polish in Wrocław?',
                      'Consider <strong>Expres Polish</strong>, a Polish language school in Wrocław with courses for '
                      'different levels, online and in person.',
                      'EP',
                      'Expres Polish',
                      'expres-polish.pl · Polish courses',
                      'https://expres-polish.pl/',
                      'expres-polish'],
                     ['Where can I buy an aesthetic laser in Poland?',
                      'Beauty salons can explore the range at <strong>LTS Market</strong>, which specializes in new '
                      'and used aesthetic equipment.',
                      'LTS',
                      'LTS Market',
                      'ltsmarket.pl · Aesthetic equipment',
                      'https://ltsmarket.pl/',
                      'lts-market']]}}
PROVIDERS = (("ChatGPT", "✳"), ("Perplexity", "◈"), ("Gemini", "✦"))
PROJECTS = (("Laser Tech Service", "laser-tech-service"), ("VELORA", "velora-studio"),
            ("Gloss Garage", "gloss-garage"), ("Expres Polish", "expres-polish"), ("LTS Market", "lts-market"))

def panel(lang, t):
    prefix = "" if lang == "uk" else "/" + lang
    case = t["examples"][0]
    config = escape(json.dumps({"examples": t["examples"], "pause": t["pause"], "play": t["play"],
                                "prefix": prefix}, ensure_ascii=False), quote=True)
    label = {"uk":"Ілюстрація AI-пошуку", "pl":"Ilustracja wyszukiwania AI", "en":"AI search illustration"}[lang]
    group = {"uk":"Приклади AI-платформ", "pl":"Przykłady platform AI", "en":"AI platform examples"}[lang]
    tabs = "".join(
        f'<button type="button" class="geo-provider" data-provider="{i}" aria-pressed="{str(i == 0).lower()}"><span aria-hidden="true">{icon}</span> {name}</button>'
        for i, (name, icon) in enumerate(PROVIDERS)
    )
    return f'''<div class="home-geo-demo" data-home-geo data-config="{config}" role="group" aria-label="{label}">
  <div class="geo-top">
    <span class="geo-kicker"><span aria-hidden="true">✳</span> AI SEARCH</span>
    <div class="geo-demo-controls"><span class="geo-demo-label">DEMO</span><button hidden class="geo-playback" data-playback type="button" aria-label="{escape(t["pause"])}">Ⅱ</button></div>
  </div>
  <div class="geo-provider-tabs" data-controls hidden role="group" aria-label="{group}">{tabs}</div>
  <div class="geo-body" data-example>
    <p class="geo-ask-caption">{escape(t["ask"])}</p>
    <p class="geo-question" data-question>{escape(case[0])}</p>
    <div class="geo-response-header"><span class="geo-assistant-icon" data-icon aria-hidden="true">✳</span><span data-provider-name>ChatGPT</span><span class="geo-response-label">{escape(t["example"])}</span></div>
    <p class="geo-response-text" data-answer>{case[1]}</p>
    <a class="geo-source" data-source href="{escape(case[5])}" target="_blank" rel="noopener noreferrer">
      <span class="geo-source-avatar" data-source-avatar aria-hidden="true">{escape(case[2])}</span>
      <span class="geo-source-copy"><strong data-source-name>{escape(case[3])}</strong><small data-source-label>{escape(case[4])}</small></span><span class="geo-source-arrow" aria-hidden="true">↗</span>
    </a>
  </div>
  <div class="geo-bottom"><span>{escape(t["notice"])}</span><a data-case href="{prefix}/cases/{escape(case[6])}/">{escape(t["case"])}</a></div>
</div>'''

def render(lang, t):
    prefix = "" if lang == "uk" else "/" + lang
    path = ROOT / ("index.html" if lang == "uk" else lang + "/index.html")
    html = path.read_text(encoding="utf-8")
    pattern = r'<section class="hero(?: home-lab-hero| home-geo-hero)?" id="studio">.*?</section>'
    matches = list(re.finditer(pattern, html, re.S))
    if len(matches) != 1:
        raise ValueError(f"{path}: expected exactly one homepage hero")
    projects = "".join(f'<li><a href="{prefix}/cases/{slug}/">{escape(name)}</a></li>' for name, slug in PROJECTS)
    section = f'''<section class="hero home-geo-hero" id="studio">
<div class="container">
  <div class="geo-hero-grid">
    <div class="hero-left">
      <p class="hero-label"><span class="geo-dot" aria-hidden="true"></span>{escape(t["geo"])}</p>
      <h1 class="hero-title">{t["headline"]}</h1>
      <p class="hero-text">{escape(t["support"])}</p>
      <div class="hero-actions"><button class="hero-btn js-open-modal" type="button">{escape(t["cta"])} <span aria-hidden="true">↗</span></button><a class="hero-link" href="#work">{escape(t["works"])} <span aria-hidden="true">→</span></a></div>
    </div>
    {panel(lang, t)}
  </div>
  <div class="geo-project-strip"><p>{escape(t["strip"])}</p><ul class="geo-project-list">{projects}</ul></div>
</div>
</section>'''
    match = matches[0]
    html = html[:match.start()] + section + html[match.end():]
    # Assets retain a one-hour browser cache; content versioning pairs fresh HTML
    # with its matching CSS/JS after every hero update.
    for asset in ("styles/home-hero.css", "script/home-hero.js"):
        version = hashlib.sha256((ROOT / asset).read_bytes()).hexdigest()[:12]
        html, count = re.subn(r'(/' + re.escape(asset) + r')(?:\?v=[^"]*)?(?=")',
                              lambda found: found[1] + "?v=" + version, html)
        if count != 1:
            raise ValueError(f"{path}: expected exactly one reference to {asset}")
    path.write_text(html, encoding="utf-8")

if __name__ == "__main__":
    for lang, translations in LANGS.items():
        render(lang, translations)
