#!/usr/bin/env python3
"""Build the three static services pages and connect their shared navigation."""
from html import escape as e
from hashlib import sha256
import json
import re
import xml.etree.ElementTree as ET

from ai_resources import BASE, ROOT, Parser, local_path
from gtm import inject_gtm
from services_data import DATA, DEFAULT_CURRENCIES, DIRECTIONS, HOME_PATHS, MARKETS, ROUTES, display_price

COPY = {
    'uk': dict(home='Головна', label='Послуги', breadcrumb='Хлібні крихти', catalog='Послуги та ціни',
               currency='Валюта', name='Послуга', price='Початкова ціна', billing='Оплата', action='Вибір',
               oneTime='Разова оплата', landing='Що входить у базову розробку Landing Page',
               landingNote='Базова підготовка SEO/GEO/AEO не означає повноцінного щомісячного просування.',
               seoWork='Напрямки робіт', blogWork='Що входить у ведення блогу',
               examples='Приклади автоматизацій', faq='Поширені запитання', project='Детальніше про проєкт',
               related='Матеріали за темою', close='Закрити',
               count='Вибрано', hourlyTotal='Вартість погодинних робіт'),
    'pl': dict(home='Strona główna', label='Usługi', breadcrumb='Ścieżka nawigacji', catalog='Usługi i ceny',
               currency='Waluta', name='Usługa', price='Cena wyjściowa', billing='Rozliczenie', action='Wybór',
               oneTime='Jednorazowo', landing='Co obejmuje podstawowa wersja landing page',
               landingNote='Podstawowe przygotowanie SEO/GEO/AEO nie zastępuje pełnego miesięcznego pozycjonowania.',
               seoWork='Zakres prac', blogWork='Co obejmuje prowadzenie bloga',
               examples='Przykłady automatyzacji', faq='Najczęściej zadawane pytania', project='Szczegóły projektu',
               related='Powiązane artykuły', close='Zamknij',
               count='Wybrano', hourlyTotal='Koszt prac rozliczanych godzinowo'),
    'en': dict(home='Home', label='Services', breadcrumb='Breadcrumb', catalog='Services and pricing',
               currency='Currency', name='Service', price='Starting price', billing='Billing', action='Selection',
               oneTime='One-time', landing='What basic landing page development includes',
               landingNote='Basic SEO/GEO/AEO setup does not include full monthly search optimization.',
               seoWork='Areas of work', blogWork='What blog management includes',
               examples='Automation examples', faq='Frequently asked questions', project='Project details',
               related='Related articles', close='Close',
               count='Selected', hourlyTotal='Total for hourly work'),
}
OG_LOCALES = {'uk': 'uk_UA', 'pl': 'pl_PL', 'en': 'en_GB'}
ARTICLES = {
    'web-development': [
        ('zapusk-novoho-saitu-seo', 'start-nowej-strony-seo', 'new-website-seo-launch'),
        ('try-pravyla-seo', 'trzy-zasady-seo', 'three-seo-rules'),
    ],
    'technical-seo': [
        ('semantychne-seo-sutnosti-topical-authority', 'seo-semantyczne-encje-topical-authority', 'semantic-seo-entities-topical-authority'),
        ('geo-prosuvannia-chatgpt-google-ai', 'pozycjonowanie-geo-w-polsce', 'geo-optimization-europe-ai-search'),
        ('seo-2026-google-ai-search',) * 3,
        ('3-pomylky-seo', '3-bledy-seo', '3-seo-mistakes'),
    ],
    'ai-automation': [
        ('n8n-avtomatyzatsiia-biznesu', 'automatyzacja-biznesu-n8n', 'n8n-business-automation'),
        ('yak-stvoryty-ai-agenta-n8n', 'jak-stworzyc-agenta-ai-n8n', 'how-to-build-ai-agent-n8n'),
        ('yak-pratsiuiut-ai-ahenty', 'jak-dzialaja-agenci-ai', 'how-ai-agents-work'),
    ],
    'performance-support': [
        ('5-lazy-seo-techniques',) * 3,
        ('nakrutka-seo-trafiku', 'falszywy-ruch-seo', 'fake-seo-traffic'),
    ],
}
BILLING_UNITS = {'monthly': 'MON', 'hourly': 'HUR'}
PROVIDER = {'@id': BASE + '/#organization'}

HERO_ART = """<svg class="services-hero-art" viewBox="0 0 430 316" width="430" height="316"
    xmlns="http://www.w3.org/2000/svg" aria-hidden="true" focusable="false">
  <circle cx="221" cy="158" r="151" fill="var(--cloud)"/>
  <circle cx="221" cy="158" r="126" fill="none" stroke="var(--border-color)"/>
  <g transform="rotate(-7 212 151)">
    <rect x="76" y="52" width="276" height="198" rx="13" fill="var(--white)" stroke="var(--border-color)" stroke-width="2"/>
    <path d="M76 85h276" stroke="var(--border-color)" stroke-width="2"/>
    <path d="M92 68h1m9 0h1m9 0h1" fill="none" stroke="var(--primary-color)" stroke-width="4" stroke-linecap="round"/>
    <path d="M102 113h111m-111 32h95m-95 32h111m-111 32h78" fill="none" stroke="var(--border-color)" stroke-width="9" stroke-linecap="round"/>
    <path d="M273 113h48m-48 32h48m-48 32h48m-48 32h48" fill="none" stroke="var(--primary-color)" stroke-width="9" stroke-linecap="round"/>
  </g>
  <rect x="313" y="209" width="61" height="61" rx="13" fill="var(--primary-color)"/>
  <path d="m329 240 10 10 19-21" fill="none" stroke="white" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>
</svg>"""
PLUS = '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path class="services-plus" d="M5 12h14M12 5v14"/><path class="services-check" d="m5 12 4 4 10-10"/></svg>'
TICK = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="m5 12 4 4 10-10"/></svg>'
ARROW = '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M4 12h15m-6-6 6 6-6 6"/></svg>'


def section(source, tag, pattern=''):
    return re.search(rf'<{tag}\b{pattern}[^>]*>.*?</{tag}>', source, re.S)[0]


def alternate_links():
    return {**ROUTES, 'x-default': ROUTES['uk']}


def json_script(value):
    return json.dumps(value, ensure_ascii=False).replace('<', '\\u003c')


def versioned(path):
    digest = sha256((ROOT / path.lstrip('/')).read_bytes()).hexdigest()[:12]
    return f'{path}?v={digest}'


def offer(item, lang, currency):
    name = item['name'][lang] if isinstance(item['name'], dict) else item['name']
    spec = {'@type': 'PriceSpecification', 'minPrice': item['prices'][currency], 'priceCurrency': currency}
    if item['billing'] in BILLING_UNITS:
        spec.update({'@type': 'UnitPriceSpecification', 'unitCode': BILLING_UNITS[item['billing']]})
    service = {'@type': 'Service', 'name': name, 'provider': PROVIDER}
    if 'description' in item:
        service['description'] = item['description'][lang]
    return {'@type': 'Offer', 'name': name, 'itemOffered': service, 'priceSpecification': spec}


def schema_graph(lang, copy, title, description):
    url = BASE + ROUTES[lang]
    identifiers = [url + '#' + category for category in DIRECTIONS]
    breadcrumb = {'@type': 'BreadcrumbList', '@id': url + '#breadcrumbs', 'itemListElement': [
        {'@type': 'ListItem', 'position': 1, 'name': COPY[lang]['home'], 'item': BASE + HOME_PATHS[lang]},
        {'@type': 'ListItem', 'position': 2, 'name': COPY[lang]['label'], 'item': url},
    ]}
    page = {'@type': 'WebPage', '@id': url, 'url': url, 'name': title, 'description': description,
            'inLanguage': lang, 'publisher': PROVIDER, 'breadcrumb': {'@id': breadcrumb['@id']},
            'mainEntity': [{'@id': identifier} for identifier in identifiers]}
    faq = {'@type': 'FAQPage', '@id': url + '#faq', 'inLanguage': lang, 'mainEntity': [
        {'@type': 'Question', 'name': question, 'acceptedAnswer': {'@type': 'Answer', 'text': answer}}
        for question, answer in copy['faq']
    ]}
    currency = DEFAULT_CURRENCIES[lang]
    graph = [page, breadcrumb, faq]
    for category, identifier in zip(DIRECTIONS, identifiers):
        group = DATA['categories'][category]
        catalog = {'@type': 'OfferCatalog', 'name': group['copy'][lang]['title'], 'itemListElement': [
            offer(item, lang, currency) for item in DATA['services'] if item['category'] == category
        ]}
        if category == 'technical-seo':
            blog = DATA['categories']['content-blog']['copy'][lang]
            catalog['itemListElement'].append({'@type': 'OfferCatalog', 'name': blog['title'], 'itemListElement': [
                offer(item, lang, currency) for item in DATA['services'] if item['category'] == 'content-blog'
            ]})
        graph.append({'@type': 'Service', '@id': identifier, 'url': identifier,
                      'name': group['copy'][lang]['title'], 'description': group['copy'][lang]['intro'],
                      'serviceType': group['name'], 'provider': PROVIDER, 'hasOfferCatalog': catalog})
    graph.append({'@type': 'OfferCatalog', '@id': url + '#packages', 'name': copy['packagesTitle'],
                  'itemListElement': [offer(item, lang, currency) for item in DATA['packages']]})
    return {'@context': 'https://schema.org', '@graph': graph}


def money(item, currency):
    amount = item['prices'][currency]
    return f'<data value="{amount}" data-service-price="{item["id"]}">{display_price(amount, currency)}</data>'


def price_rows(lang, category, ui):
    labels = COPY[lang]
    currency = DEFAULT_CURRENCIES[lang]
    desc = DATA['categories'][category]['copy'][lang]['title']
    billing = {'monthly': ui['perMonth'], 'hourly': ui['perHour'], 'one-time': labels['oneTime']}
    rows = []
    for item in DATA['services']:
        if item['category'] != category:
            continue
        name, ident = e(item['name'][lang]), item['id']
        rows.append(f'''<tr>
  <th scope="row"><span>{name}</span><small>{e(item['description'][lang])}</small></th>
  <td class="services-row-price"><small>{e(ui['from'])}</small> {money(item, currency)}
    <small>{e(billing[item['billing']])}</small></td>
  <td class="services-row-action" data-config-only hidden><button type="button" class="services-add"
      data-service-select="{ident}" aria-pressed="false" aria-label="{e(ui['add'])} — {name}"
      aria-describedby="estimate-{ident}">{PLUS}</button><span id="estimate-{ident}" class="services-row-status" hidden></span></td>
</tr>''')
    return f'''<div class="services-price-list"><table aria-label="{e(desc)}">
      <thead><tr class="visually-hidden"><th scope="col">{labels['name']}</th><th scope="col">{labels['price']} / {labels['billing']}</th><th scope="col" data-config-only hidden>{labels['action']}</th></tr></thead>
      <tbody>{''.join(rows)}</tbody>
    </table></div>'''


def bullet_list(entries, icon=''):
    return '<ul class="services-checklist">' + ''.join(f'<li>{icon}<span>{e(entry)}</span></li>' for entry in entries) + '</ul>'


def related_links(lang, category):
    items = []
    for group in ARTICLES[category]:
        slug = group[list(ROUTES).index(lang)]
        url = HOME_PATHS[lang] + 'blog/' + slug + '/'
        tree = Parser(local_path(url).read_text()).root
        items.append(f'<li><a href="{url}">{e(next(tree.all("h1")).text())}</a></li>')
    return f'<div class="services-related"><h3>{COPY[lang]["related"]}</h3><ul>{"".join(items)}</ul></div>'


def category_block(lang, category, copy, ui):
    label = COPY[lang]
    content = DATA['categories'][category]['copy'][lang]
    start = f'<h2 id="{category}-title">{e(content["title"])}</h2><p class="services-intro">{e(content["intro"])}</p>'
    rows = price_rows(lang, category, ui)
    if category == 'web-development':
        detail = f'<h3>{label["landing"]}</h3>{bullet_list(copy["landing"], TICK)}<p>{label["landingNote"]}</p>'
    elif category == 'technical-seo':
        blog = DATA['categories']['content-blog']['copy'][lang]
        detail = (
            f'<h3>{label["seoWork"]}</h3>{bullet_list(copy["seoWork"], TICK)}'
            f'<section class="services-blog" id="content-blog" aria-labelledby="content-blog-title">'
            f'<h3 id="content-blog-title">{e(blog["title"])}</h3><p class="services-intro">{e(blog["intro"])}</p>'
            f'{price_rows(lang, "content-blog", ui)}<h4>{label["blogWork"]}</h4><p>{e(copy["blogWork"])}</p></section>'
        )
    elif category == 'ai-automation':
        examples = []
        for example in DATA['examples']:
            flow = ''.join(
                f'<span class="services-flow-step">{ARROW if index else ""}<b>{e(step)}</b></span>'
                for index, step in enumerate(example['flow'][lang])
            )
            examples.append(f'<article><h4>{e(example["name"])}</h4><p class="services-flow">{flow}</p><p>{e(example["copy"][lang])}</p></article>')
        detail = f'<h3>{label["examples"]}</h3><div class="services-examples">{"".join(examples)}</div><p>{e(copy["automationNote"])}</p>'
    else:
        detail = ''
    return f'<section class="services-category" id="{category}" aria-labelledby="{category}-title">{start}{rows}{detail}{related_links(lang, category)}</section>'


def packages_section(lang, copy, ui):
    cards = []
    currency = DEFAULT_CURRENCIES[lang]
    for package in DATA['packages']:
        ident = package['id']
        cards.append(f'''<article class="services-package{' services-featured-package' if ident == 'business-growth' else ''}">
          <h3>{e(package['name'])}</h3>
          <p class="services-package-price"><small>{e(ui['from'])}</small> {money(package, currency)} <small>{e(ui['perMonth'])}</small></p>
          {bullet_list(package['features'][lang], TICK)}
          <button type="button" class="hero-btn" data-config-only data-package-select="{ident}" aria-pressed="false" hidden>{e(copy['packagesButton'])}</button>
        </article>''')
    return f'''<section class="section services-packages" id="packages" aria-labelledby="packages-title">
      <div class="container"><h2 class="section-title" id="packages-title">{e(copy['packagesTitle'])}</h2>
      <p class="section-description">{e(copy['packagesIntro'])}</p>
      <div class="services-package-grid">{''.join(cards)}</div><p class="services-package-note">{e(copy['packagesNote'])}</p></div>
    </section>'''


def projects_section(lang, copy, homepage):
    cards = []
    sources = re.findall(r'<article class="home-case-card[^>]*>.*?</article>', homepage, re.S)
    for project in DATA['projects']:
        path = HOME_PATHS[lang] + 'cases/' + project['id'] + '.html'
        source = next(card for card in sources if f'href="{path}"' in card)
        img = re.search(r'<img\b[^>]*>', source)[0]
        name = e(project['name'])
        cards.append(f'''<article class="home-case-card content-item"><div class="home-case-media content-img">{img}</div>
          <div class="home-case-content content-info"><h3 class="content-title">{name}</h3>
            <p class="content-text">{e(project['copy'][lang])}</p></div>
          <a class="project-visit" href="{path}" aria-label="{COPY[lang]['project']} — {name}">{COPY[lang]['project']} {ARROW}</a></article>''')
    return f'''<section class="section services-projects" aria-labelledby="projects-title"><div class="container">
      <h2 class="section-title" id="projects-title">{e(copy['projectsTitle'])}</h2>
      <div class="services-project-grid">{''.join(cards)}</div>
      <a class="hero-btn services-projects-link" href="{HOME_PATHS[lang]}portfolio/">{e(copy['projectsButton'])}</a>
    </div></section>'''


def faq_section(lang, copy):
    items = []
    for index, (question, answer) in enumerate(copy['faq'], 1):
        items.append(f'''<details class="faq-item">
          <summary aria-controls="faq-answer-{index}" aria-expanded="false">{e(question)}</summary>
          <div class="faq-answer" id="faq-answer-{index}"><p>{e(answer)}</p></div></details>''')
    return f'''<section class="section faq-section" id="faq" aria-labelledby="faq-title"><div class="container">
      <h2 class="section-title" id="faq-title">{COPY[lang]['faq']}</h2>
      <div class="faq-list"><div class="faq-column">{''.join(items[:6])}</div><div class="faq-column">{''.join(items[6:])}</div></div>
    </div></section>'''


def configurator(lang, ui):
    currency = DEFAULT_CURRENCIES[lang]
    form_button = f'<button type="button" class="hero-btn js-open-modal" data-services-inquiry disabled>{e(ui["submit"])}</button>'
    return f'''<aside class="services-configurator" id="service-configurator" data-config-only hidden>
      <dialog class="services-dialog" aria-labelledby="configurator-title">
        <div class="services-config-card">
          <div class="services-config-heading"><h2 id="configurator-title">{e(ui['project'])}</h2>
            <button type="button" data-services-close aria-label="{COPY[lang]['close']}">×</button></div>
          <p class="services-config-selected">{e(ui['selected'])}</p>
          <p data-services-empty>{e(ui['empty'])}</p>
          <ul class="services-selection" data-services-selection></ul>
          <dl class="services-totals" aria-live="polite" aria-atomic="true">
            <div><dt>{e(ui['once'])}</dt><dd data-total="oneTime">{display_price(0, currency)}</dd></div>
            <div><dt>{e(ui['monthly'])}</dt><dd data-total="monthly">{display_price(0, currency)}</dd></div>
            <div data-hourly-total hidden><dt>{COPY[lang]['hourlyTotal']}</dt><dd data-total="hourly">{display_price(0, currency)}</dd></div>
          </dl>
          <p class="services-estimate">{e(ui['estimate'])}</p>
          <div class="services-config-actions">{form_button}
            <button type="button" class="services-clear" data-services-clear disabled>{e(ui['clear'])}</button></div>
        </div>
      </dialog>
    </aside>
    <div class="services-mobile-bar" data-services-mobile hidden>
      <div class="services-mobile-totals"><span data-services-count></span><span>{e(ui['once'])}: <strong data-total="oneTime"></strong></span>
        <span data-mobile-monthly hidden>{e(ui['monthly'])}: <strong data-total="monthly"></strong></span></div>
      <div class="services-mobile-actions"><button type="button" class="services-secondary" data-services-view>{e(ui['view'])}</button>{form_button}</div>
    </div>'''


def content(lang, source, copy):
    label = COPY[lang]
    ui = copy['ui']
    hero = copy['hero']
    icons = re.findall(r'<div class="features-icon">.*?</div>', source, re.S)[:4]
    directions = ''.join(f'''<li class="features-item"><a href="#{category}" data-service-category="{category}">{icon}
        <h2 class="features-subtitle">{e(DATA['categories'][category]['name'])}</h2>
        <p class="features-text">{e(DATA['categories'][category]['summary'][lang])}</p>
        <span>{label['catalog']} {ARROW}</span></a></li>''' for category, icon in zip(DIRECTIONS, icons, strict=True))
    summary_title, *summary_paragraphs = copy['summary']
    summary = ''.join(f'<p>{e(text)}</p>' for text in summary_paragraphs)
    currency_options = ''.join(f'<option value="{code}"{" selected" if code == DEFAULT_CURRENCIES[lang] else ""}>{code}</option>' for code in MARKETS)
    catalog = ''.join(category_block(lang, category, copy, ui) for category in DIRECTIONS)
    steps = ''.join(f'<li>{icon}<h3>{e(name)}</h3><p>{e(desc)}</p></li>' for icon, (name, desc) in zip(icons, copy['process']['steps'], strict=True))
    cta_title, cta_text, cta_button = copy['cta']
    return f'''<nav class="container services-breadcrumbs" aria-label="{label['breadcrumb']}"><ol>
      <li><a href="{HOME_PATHS[lang]}">{label['home']}</a></li><li aria-current="page">{label['label']}</li>
    </ol></nav>
    <section class="hero services-hero" aria-labelledby="services-title"><div class="hero-inner container"><div class="hero-left">
      <p class="hero-label">{e(hero['eyebrow'])}</p><h1 class="hero-title" id="services-title">{e(hero['title'])}</h1>
      <p class="hero-text">{e(hero['intro'])}</p>
      <div class="hero-actions"><a class="hero-btn" href="#service-catalog">{e(hero['pricing'])}</a>
        <a class="hero-link" href="{HOME_PATHS[lang]}portfolio/">{e(hero['portfolio'])} {ARROW}</a></div>
      </div>{HERO_ART}</div></section>
    <section class="services-directions container" aria-label="{label['catalog']}"><ul class="features-list">{directions}</ul></section>
    <div class="container"><section class="services-summary" aria-labelledby="services-summary-title">
      <h2 class="visually-hidden" id="services-summary-title">{e(summary_title)}</h2>{summary}</section></div>
    <section id="service-catalog" aria-labelledby="catalog-title">
      <div class="container services-catalog-header"><h2 id="catalog-title">{label['catalog']}</h2>
        <label data-config-only hidden>{label['currency']} <select data-services-currency>{currency_options}</select></label></div>
      <div class="container services-catalog-grid"><div class="services-catalog-list">{catalog}</div>{configurator(lang, ui)}</div>
    </section>
    {packages_section(lang, copy, ui)}
    {projects_section(lang, copy, source)}
    <section class="section services-process" aria-labelledby="services-process-title"><div class="container">
      <h2 class="section-title" id="services-process-title">{e(copy['process']['title'])}</h2><ol>{steps}</ol></div></section>
    {faq_section(lang, copy)}
    <section id="lead" class="section project-cta"><div class="container"><h2 class="section-title">{e(cta_title)}</h2>
      <p>{e(cta_text)}</p><button type="button" class="hero-btn js-open-modal">{e(cta_button)}</button></div></section>'''


def page(lang, path):
    homepage = local_path(HOME_PATHS[lang]).read_text()
    copy = DATA['copy'][lang]
    title, description = copy['meta']
    url = BASE + path
    header = section(homepage, 'header')
    header = re.sub(r'href="[^"]+"( class="language-link" lang="(uk|pl|en)")',
                    lambda m: f'href="{ROUTES[m[2]]}"{m[1]}', header)
    header = re.sub(r'class="nav-link" href="(?:' + re.escape(path) + r'|#services|[^"]+#services)"',
                    f'class="nav-link active" href="{path}" aria-current="page"', header)
    footer = section(homepage, 'footer')
    modal = homepage[homepage.index('  <div class="js-backdrop'):homepage.index('  <!-- JS -->')]
    common = '\n'.join(re.findall(r'<link\b(?=[^>]*rel="(?:stylesheet|preconnect|icon|shortcut icon|apple-touch-icon|manifest)")[^>]*>', homepage, re.S))
    skip = section(homepage, 'a', r'[^>]*class="skip-link"')
    meta = {n.attrs.get('property'): n.attrs.get('content') for n in Parser(homepage).root.all('meta')}
    alternate = '\n'.join(f'<link rel="alternate" hreflang="{tag}" href="{BASE}{route}">' for tag, route in alternate_links().items())
    og_alternate = '\n'.join(f'<meta property="og:locale:alternate" content="{og}">' for tag, og in OG_LOCALES.items() if tag != lang)
    configuration = {
        'services': [{**{k: item[k] for k in ('id', 'category', 'prices', 'billing')},
                      'name': item['name'][lang], 'group': item.get('group')} for item in DATA['services']],
        'packages': [{k: item[k] for k in ('id', 'name', 'prices', 'includes', 'partial')} for item in DATA['packages']],
        'messages': {**copy['ui'], **{k: COPY[lang][k] for k in ('count', 'hourlyTotal')}},
        'markets': MARKETS, 'currency': DEFAULT_CURRENCIES[lang],
    }
    return inject_gtm(f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(description)}">
<meta name="robots" content="index, follow">
<link rel="canonical" href="{url}">
{alternate}
<meta property="og:type" content="website">
<meta property="og:site_name" content="Raccoon SEO Studio">
<meta property="og:locale" content="{OG_LOCALES[lang]}">
{og_alternate}
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(description)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{e(meta['og:image'])}">
<meta property="og:image:alt" content="Raccoon SEO Studio">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(title)}">
<meta name="twitter:description" content="{e(description)}">
<meta name="twitter:image" content="{e(meta['og:image'])}">
<meta name="twitter:image:alt" content="Raccoon SEO Studio">
{common}
<link rel="stylesheet" href="{versioned('/styles/services.css')}">
<script type="application/ld+json">{json_script(schema_graph(lang, copy, title, description))}</script>
</head>
<body class="studio-v5 services-page">
{skip}
{header}
<main id="main-content" tabindex="-1">
{content(lang, homepage, copy)}
</main>
{footer}
{modal}
<script type="application/json" id="services-data">{json_script(configuration)}</script>
<script src="{versioned('/script/script.js')}" defer></script>
<script src="{versioned('/script/services.js')}" defer></script>
</body>
</html>
''')


def write_if_changed(path, content):
    if not path.exists() or path.read_text() != content:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content)


def update_sitemap():
    path = ROOT / 'sitemap.xml'
    source = path.read_text()
    begin, end = '<!-- SERVICES START -->', '<!-- SERVICES END -->'
    links = ''.join(f'<xhtml:link rel="alternate" hreflang="{tag}" href="{BASE}{route}" />' for tag, route in alternate_links().items())
    block = '\n'.join(f'  <url><loc>{BASE}{route}</loc>{links}</url>' for route in ROUTES.values())
    source = re.sub(rf'  {begin}.*?{end}\n', '', source, flags=re.S)
    write_if_changed(path, source.replace('</urlset>', f'  {begin}\n{block}\n  {end}\n</urlset>'))
    return path


def update_navigation(sitemap):
    pages = {local_path(node.text) for node in ET.parse(sitemap).findall('{*}url/{*}loc')}
    pages.update(ROOT / home.strip('/') / '404.html' for home in HOME_PATHS.values())
    for path in sorted(pages):
        source = path.read_text()
        lang = re.search(r'<html\b[^>]*\blang="([^"]+)"', source)[1]
        previous = HOME_PATHS[lang] + '#services'
        route = ROUTES[lang]
        def links(match):
            return re.sub(r'href="(?:#services|' + re.escape(previous) + r')"', f'href="{route}"', match[0])
        updated = re.sub(r'<(header|footer)\b[^>]*>.*?</\1>', links, source, flags=re.S)
        if path == local_path(HOME_PATHS[lang]):
            button = f'<a class="hero-btn" href="{route}">{e(DATA["copy"][lang]["homeButton"])}</a>'
            def homepage_button(match):
                if button in match[0]:
                    return match[0]
                return match[0].replace('</ul>', '</ul>\n        <p class="services-home-link">' + button + '</p>', 1)
            updated = re.sub(r'<section\b[^>]*id="services"[^>]*>.*?</section>', homepage_button, updated, count=1, flags=re.S)
        write_if_changed(path, updated)


if __name__ == '__main__':
    for lang, path in ROUTES.items():
        write_if_changed(local_path(path), page(lang, path))
    sitemap = update_sitemap()
    update_navigation(sitemap)
    print(f'Built {len(ROUTES)} services pages, localized navigation and sitemap entries.')
