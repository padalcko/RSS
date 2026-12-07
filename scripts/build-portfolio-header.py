#!/usr/bin/env python3
"""Synchronize the localized site headers and portfolio result highlights."""
from hashlib import sha256
from html import escape
import re
import xml.etree.ElementTree as ET
from urllib.parse import urlsplit

from ai_resources import Parser, ROOT, local_path
from services_data import HOME_PATHS
from site_header import ERROR_ROUTES, HEADER, page_language_routes, render_header

PORTFOLIO = {lang: home + 'portfolio/' for lang, home in HOME_PATHS.items()}
SEARCH = 'search_visibility_growth_percent'
CLICKS = 'organic_clicks_growth_percent'
GOOGLE_AI = 'google_generative_ai_impressions_growth_percent'
SESSIONS = 'ai_assistant_sessions'
CHATGPT = 'chatgpt_acquired_active_users'
DEVELOPMENT = 'active_development_months'
HIGHLIGHTS = {
    'laser-tech-service': (SEARCH, CLICKS, SESSIONS),
    'lts-market': (SEARCH, GOOGLE_AI, CHATGPT),
    'expres-polish': (SEARCH, GOOGLE_AI, DEVELOPMENT),
    'gloss-garage': (CLICKS, GOOGLE_AI, DEVELOPMENT),
}
LABELS = {
    'uk': {SEARCH: 'Пошукова видимість', CLICKS: 'Органічні кліки', GOOGLE_AI: 'Покази в Google AI',
           SESSIONS: 'Сеансів із AI-асистентів', CHATGPT: 'Користувачів із ChatGPT',
           DEVELOPMENT: 'Активного розвитку', 'details': 'Детальні результати'},
    'pl': {SEARCH: 'Widoczność w Google', CLICKS: 'Kliknięcia organiczne', GOOGLE_AI: 'Wyświetlenia w Google AI',
           SESSIONS: 'Sesji z asystentów AI', CHATGPT: 'Użytkowników z ChatGPT',
           DEVELOPMENT: 'Aktywnego rozwoju', 'details': 'Szczegółowe wyniki'},
    'en': {SEARCH: 'Search visibility', CLICKS: 'Organic clicks', GOOGLE_AI: 'Google AI impressions',
           SESSIONS: 'AI assistant sessions', CHATGPT: 'Users from ChatGPT',
           DEVELOPMENT: 'Of active development', 'details': 'Detailed results'},
}
HERO_HIGHLIGHTS = re.compile(r'\n[ \t]*<div class="case-hero-results">.*?</dl>.*?</div>', re.S)
CARD_HIGHLIGHTS = re.compile(r'\n[ \t]*<dl class="project-highlights">.*?</dl>', re.S)
CARD_LINK = re.compile(
    r'^([ \t]*)(?:<div class="client-project-actions">\n[ \t]*)?'
    r'<a\b[^>]*class="(?:project-visit|client-project-btn)"[^>]*>', re.M)


def highlights(keys, metrics, labels):
    items = []
    for key in keys:
        metric = metrics[key]
        growth = ' class="project-highlight-growth"' if key.endswith('_percent') else ''
        items.append(f'<div><dt>{escape(labels[key])}</dt><dd{growth}>'
                     f'<data value="{escape(metric.attrs["value"])}">{escape(metric.text())}</data></dd></div>')
    return '<dl class="project-highlights">' + ''.join(items) + '</dl>'


def add_card_results(source, metrics_by_route, labels):
    source = CARD_HIGHLIGHTS.sub('', source)

    def insert(match):
        route = re.search(r'href="([^"]+)"', match[0])[1]
        if route not in metrics_by_route:
            return match[0]
        keys, metrics = metrics_by_route[route]
        summary = highlights(keys[:2], metrics, labels)
        return match[1] + summary + '\n' + match[0]

    return CARD_LINK.sub(insert, source)


def build():
    sitemap = ET.parse(ROOT / 'sitemap.xml')
    routes = {urlsplit(node.text).path for node in sitemap.findall('{*}url/{*}loc')}
    routes.update(ERROR_ROUTES.values())
    homepages = {lang: local_path(route).read_text() for lang, route in HOME_PATHS.items()}
    assets = {'href': '/styles/style.css', 'src': '/script/script.js'}
    versions = {asset: sha256(local_path(asset).read_bytes()).hexdigest()[:12] for asset in assets.values()}
    metrics_by_route = {}
    pages = {}

    for route in sorted(routes):
        path = local_path(route)
        source = path.read_text()
        tree = Parser(source).root
        lang = next(tree.all('html')).attrs['lang']
        home = HOME_PATHS[lang]
        updated = source
        if route != home:
            language_routes = ERROR_ROUTES if route in ERROR_ROUTES.values() else page_language_routes(tree)
            section = PORTFOLIO[lang] if route.startswith(home + 'cases/') else None
            if route.startswith(home + 'blog/'):
                section = home + 'blog/'
            header = render_header(homepages[lang], route, language_routes, section)
            updated = HEADER.sub(lambda _: header, updated, count=1)

        if route.startswith(home + 'cases/'):
            slug = route.rstrip('/').rsplit('/', 1)[-1]
            if keys := HIGHLIGHTS.get(slug):
                results = next(node for node in tree.all('section') if node.attrs.get('id') == 'project-results')
                metrics = {node.attrs['data-result-key']: node for node in results.all('data')
                           if 'data-result-key' in node.attrs}
                metrics_by_route[route] = (keys, metrics)
                summary = highlights(keys, metrics, LABELS[lang])
                block = (f'<div class="case-hero-results">{summary}'
                         f'<a href="#project-results">{LABELS[lang]["details"]}</a></div>')
                updated = HERO_HIGHLIGHTS.sub('', updated)
                updated = re.sub(r'(<p class="case-hero-description">.*?</p>)',
                                 lambda match: match[0] + '\n              ' + block, updated, count=1, flags=re.S)

        if route in PORTFOLIO.values():
            for attr, asset in assets.items():
                updated = re.sub(rf'{attr}="{re.escape(asset)}(?:\?v=[0-9a-f]+)?"',
                                 f'{attr}="{asset}?v={versions[asset]}"', updated, count=1)
        pages[route] = (path, lang, source, updated)

    for route, (path, lang, source, updated) in pages.items():
        if route in (HOME_PATHS[lang], PORTFOLIO[lang]):
            updated = add_card_results(updated, metrics_by_route, LABELS[lang])
        if updated != source:
            path.write_text(updated)
    print(f'Synchronized {len(routes)} localized page headers and portfolio highlights.')


if __name__ == '__main__':
    build()
