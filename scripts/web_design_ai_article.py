"""Localized diagrams and visible FAQ for the web design and AI article."""
from html import escape
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ARTICLE = next(a for a in json.loads((ROOT / 'scripts/content/blog/articles.json').read_text())
               if a['id'] == 'web-design-ai-era')


def box(text, dashed=False):
    cls = 'web-ai-step web-ai-step--optional' if dashed else 'web-ai-step'
    return f'<span class="{cls}">{escape(text)}</span>'


def diagram_one(lang, data):
    rows = []
    for key, title in zip(('traditional', 'ai'), data['titles'], strict=True):
        steps = data[key]
        items = []
        for index, step in enumerate(steps):
            optional = key == 'ai' and index == len(steps) - 1
            items.append(box(step, optional))
            if index < len(steps) - 1:
                optional_arrow = key == 'ai' and index == len(steps) - 2
                items.append('<span class="web-ai-arrow web-ai-arrow--optional" aria-hidden="true">→</span>' if optional_arrow else '<span class="web-ai-arrow" aria-hidden="true">→</span>')
        rows.append(f'<section class="web-ai-flow" aria-label="{escape(title, quote=True)}"><h3>{escape(title)}</h3><div class="web-ai-flow-steps">{"".join(items)}</div></section>')
    return f'<figure class="web-ai-diagram web-ai-diagram--flow"><div class="web-ai-flow-grid">{"".join(rows)}</div><figcaption>{escape(data["cap1"])}</figcaption></figure>'


def diagram_two(data):
    return (f'<figure class="web-ai-diagram web-ai-diagram--architecture"><div class="web-ai-architecture">'
            f'{box(data["knowledge"])}<span class="web-ai-down" aria-hidden="true">↓</span>{box(data["architecture"])}'
            f'<span class="web-ai-down" aria-hidden="true">↓</span><div class="web-ai-branches">'
            f'{box(data["human"])}{box(data["machine"])}</div></div><figcaption>{escape(data["cap2"])}</figcaption></figure>')


def faq_html(lang, items):
    questions = ''.join(f'<section class="web-ai-faq-item"><h3>{escape(item["q"])}</h3><p>{escape(item["a"])}</p></section>' for item in items)
    title = {'uk': 'Поширені запитання', 'pl': 'Najczęstsze pytania', 'en': 'Frequently asked questions'}[lang]
    return f'<section class="web-ai-faq" aria-labelledby="web-ai-faq-title"><h2 id="web-ai-faq-title">{title}</h2>{questions}</section>'


def enhance(body, lang):
    data = ARTICLE['diagrams'][lang]
    body = body.replace('<p>[[DIAGRAM_1]]</p>', diagram_one(lang, data))
    body = body.replace('<p>[[DIAGRAM_2]]</p>', diagram_two(data))
    marker = '<p>[[FAQ]]</p>'
    assert body.count(marker) == 1, f'{lang}: FAQ insertion point missing or duplicated'
    body = body.replace(marker, faq_html(lang, ARTICLE['faq'][lang]), 1)
    assert '[[DIAGRAM_' not in body and '[[FAQ]]' not in body
    return body


def schema(lang, url):
    return {'@type': 'FAQPage', '@id': url + '#faq', 'mainEntity': [
        {'@type': 'Question', 'name': item['q'], 'acceptedAnswer': {'@type': 'Answer', 'text': item['a']}}
        for item in ARTICLE['faq'][lang]
    ]}
