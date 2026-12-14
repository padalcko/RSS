"""Render the supplied GA4 lead reconciliation article's diagrams and download."""
from html import escape
from pathlib import Path
import re

DOWNLOAD_PATH = '/assets/downloads/raccoon-ga4-lead-reconciliation-demo.json'

DIAGRAMS = {
    'uk': {
        'toc': 'Зміст статті', 'lead': 'Обробка заявки', 'form': 'Форма на сайті',
        'validation': 'Перевірка на сервері', 'accepted': 'Прийнята заявка',
        'storage': 'Основне сховище', 'telegram': 'Сповіщення в Telegram',
        'analytics': 'Аналітична подія (за наявності згоди)',
        'daily': 'Щоденне зіставлення даних', 'schedule': 'Запуск за розкладом',
        'records': 'Бізнес-записи', 'api': 'GA4 Data API', 'comparable': 'Зіставні дані',
        'logic': 'Логіка звірки', 'status': 'Результат',
        'matched': 'Показники збігаються', 'pending': 'Очікування обробки',
        'investigate': 'Потрібна перевірка', 'unavailable': 'Дані недоступні',
        'download': 'Демонстраційний workflow для n8n',
        'demo': 'Демонстраційний файл · синтетичні дані · без підключення до production-систем',
        'size': 'Розмір файлу',
    },
    'pl': {
        'toc': 'Spis treści', 'lead': 'Obsługa zgłoszenia', 'form': 'Formularz na stronie',
        'validation': 'Weryfikacja backendu', 'accepted': 'Przyjęte zgłoszenie',
        'storage': 'Główne repozytorium', 'telegram': 'Powiadomienie Telegram',
        'analytics': 'Zdarzenie analityczne (za zgodą)',
        'daily': 'Codzienne uzgadnianie danych', 'schedule': 'Uruchomienie według harmonogramu',
        'records': 'Dane biznesowe', 'api': 'GA4 Data API', 'comparable': 'Porównywalne dane',
        'logic': 'Logika uzgadniania', 'status': 'Status',
        'matched': 'Wartości zgodne', 'pending': 'Oczekiwanie na przetworzenie',
        'investigate': 'Wymaga sprawdzenia', 'unavailable': 'Dane niedostępne',
        'download': 'Demonstracyjny workflow n8n',
        'demo': 'Plik demonstracyjny · dane syntetyczne · bez połączenia z systemami produkcyjnymi',
        'size': 'Rozmiar pliku',
    },
    'en': {
        'toc': 'Contents', 'lead': 'Lead processing', 'form': 'Website form',
        'validation': 'Backend validation', 'accepted': 'Accepted lead',
        'storage': 'Primary storage', 'telegram': 'Telegram notification',
        'analytics': 'Analytics event (subject to consent)',
        'daily': 'Daily reconciliation', 'schedule': 'Schedule trigger',
        'records': 'Business records', 'api': 'GA4 Data API', 'comparable': 'Comparable data',
        'logic': 'Reconciliation logic', 'status': 'Status',
        'matched': 'Matched totals', 'pending': 'Pending',
        'investigate': 'Investigate', 'unavailable': 'Data unavailable',
        'download': 'Demonstration n8n workflow',
        'demo': 'Demonstration file · synthetic data · no production system connections',
        'size': 'File size',
    },
}


def figure(caption, content):
    return (f'<figure class="blog-semantic-figure blog-semantic-workflow">'
            f'<figcaption>{escape(caption)}</figcaption>{content}</figure>')


def list_items(labels):
    return ''.join(f'<li>{escape(label)}</li>' for label in labels)


def lead_diagram(d):
    chain = f'<ol>{list_items((d["form"], d["validation"], d["accepted"]))}</ol>'
    branches = (f'<p class="blog-semantic-root">{escape(d["storage"])}</p>'
                '<ul class="blog-semantic-branches">'
                f'<li class="blog-semantic-branch"><strong>{escape(d["telegram"])}</strong></li>'
                f'<li class="blog-semantic-branch"><strong>{escape(d["analytics"])}</strong></li></ul>')
    return figure(d['lead'], chain + branches)


def daily_diagram(d):
    sources = (f'<p class="blog-semantic-root">{escape(d["schedule"])}</p>'
               '<ul class="blog-semantic-branches">'
               f'<li class="blog-semantic-branch"><strong>{escape(d["records"])}</strong></li>'
               f'<li class="blog-semantic-branch"><strong>{escape(d["api"])}</strong></li></ul>')
    chain = f'<ol>{list_items((d["comparable"], d["logic"], d["status"]))}</ol>'
    states = ('<ul class="blog-semantic-branches">'
              + ''.join(f'<li class="blog-semantic-branch"><strong>{escape(d[k])}</strong></li>'
                        for k in ('matched', 'pending', 'investigate', 'unavailable'))
              + '</ul>')
    return figure(d['daily'], sources + chain + states)


def download_card(d, labels, size):
    icon = ('<svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5">'
            '<path d="M4 3h16v5H4zM5 8v13h14V8m-7 2v7m-3-3 3 3 3-3"/></svg>')
    return (f'<section class="blog-cta blog-semantic-download" aria-label="{escape(d["download"], quote=True)}">'
            f'<h3>{escape(d["download"])}</h3>'
            f'<p class="blog-semantic-download-name">{icon}<strong>raccoon-ga4-lead-reconciliation-demo.json</strong></p>'
            f'<p class="blog-category">{escape(d["demo"])}</p>'
            f'<p><small>{escape(d["size"])}: {size} B</small></p>'
            f'<a class="nav-cta" href="{DOWNLOAD_PATH}" download>{escape(labels["downloadButton"])}</a></section>')


def enhance(body, lang, translation):
    d = DIAGRAMS[lang]
    # The supplied CTA block is rendered by the shared page CTA component below the article.
    body = body.split('<h2>CTA</h2>', 1)[0]
    body = body.replace('<p>[SCHEME: lead-processing]</p>', lead_diagram(d))
    body = body.replace('<p>[SCHEME: daily-reconciliation]</p>', daily_diagram(d))
    marker = '<p>[DOWNLOAD: raccoon-ga4-lead-reconciliation-demo.json]</p>'
    size = (Path(__file__).resolve().parents[1] / DOWNLOAD_PATH.lstrip('/')).stat().st_size
    body = body.replace(marker, download_card(d, translation, size))
    headings = []

    def section_heading(match):
        headings.append(match.group(1))
        return f'<h2 id="section-{len(headings):02d}">{match.group(1)}</h2>'

    body = re.sub(r'<h2>(.*?)</h2>', section_heading, body)
    links = ''.join(f'<li><a href="#section-{i:02d}">{title}</a></li>'
                    for i, title in enumerate(headings, 1))
    toc = (f'<details class="blog-semantic-toc"><summary>{escape(d["toc"])}</summary>'
           f'<ol>{links}</ol></details>')
    return toc + body


def faq_schema(text, url):
    faq = text.split('\n## FAQ\n', 1)[1]
    pairs = re.findall(r'^### ([^\n]+)\n\n(.*?)(?=\n\n### |\n## |\Z)', faq, re.M | re.S)
    assert len(pairs) == 8, f'Expected 8 FAQ entries, found {len(pairs)}'
    return {'@type': 'FAQPage', '@id': url + '#faq', 'url': url,
            'mainEntity': [{'@type': 'Question', 'name': question,
                            'acceptedAnswer': {'@type': 'Answer', 'text': answer.strip()}}
                           for question, answer in pairs]}
