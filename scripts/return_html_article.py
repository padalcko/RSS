"""Localized TOC, diagrams, FAQ and topical schema for the Return to HTML column."""
from html import escape
import re


def diagram_one(lang, data):
    steps = ''.join(f'<span>{escape(item)}</span>' for item in data['flow'])
    return (f'<figure class="blog-semantic-figure blog-return-html-figure" role="group" aria-label="{escape(data["aria1"], quote=True)}">'
            f'<figcaption>{escape(data["caption1"])}</figcaption>'
            f'<div class="blog-insight blog-insight--steps blog-return-html-flow">{steps}</div></figure>')


def diagram_two(lang, data):
    sides = []
    for key in ('left', 'right'):
        title = data[key + 'Title']
        code = escape(data[key + 'Code'])
        sides.append(f'<section class="blog-return-html-structure"><h3>{escape(title)}</h3><pre><code>{code}</code></pre></section>')
    return (f'<figure class="blog-semantic-figure blog-return-html-figure" role="group" aria-label="{escape(data["aria2"], quote=True)}">'
            f'<figcaption>{escape(data["caption2"])}</figcaption>'
            f'<div class="blog-return-html-compare">{"".join(sides)}</div></figure>')


def faq_html(lang, items, title):
    questions = ''.join(
        f'<section class="web-ai-faq-item"><h3>{escape(item["q"])}</h3><p>{escape(item["a"])}</p></section>'
        for item in items)
    return f'<section class="web-ai-faq" aria-labelledby="return-html-faq-title"><h2 id="return-html-faq-title">{escape(title)}</h2>{questions}</section>'


def enhance(body, lang, article):
    data = article['diagrams'][lang]
    for marker, figure in (('RETURN_HTML_DIAGRAM_1', diagram_one(lang, data)),
                           ('RETURN_HTML_DIAGRAM_2', diagram_two(lang, data))):
        token = f'<p>[[{marker}]]</p>'
        assert body.count(token) == 1, (lang, marker)
        body = body.replace(token, figure, 1)

    toc_items = []
    index = 0
    def heading(match):
        nonlocal index
        index += 1
        title = match.group(1)
        ident = f'return-html-section-{index}'
        toc_items.append(f'<li><a href="#{ident}">{title}</a></li>')
        return f'<h2 id="{ident}">{title}</h2>'
    body = re.sub(r'<h2>(.*?)</h2>', heading, body)
    assert len(toc_items) == 8, (lang, len(toc_items))
    toc = f'<details class="blog-semantic-toc"><summary>{escape(article["translations"][lang]["toc"])}</summary><ol>{"".join(toc_items)}</ol></details>'
    first_heading = body.find('<h2 id="return-html-section-1">')
    assert first_heading >= 0
    body = body[:first_heading] + toc + body[first_heading:]
    faq = faq_html(lang, article['faq'][lang], article['translations'][lang]['faqTitle'])
    body += faq
    return body


def faq_schema(lang, url, article):
    return {'@type': 'FAQPage', '@id': url + '#faq', 'mainEntity': [
        {'@type': 'Question', 'name': item['q'],
         'acceptedAnswer': {'@type': 'Answer', 'text': item['a']}}
        for item in article['faq'][lang]
    ]}


def structured_data(lang, article):
    return {
        'genre': article['genre'][lang],
        'about': [{'@type': 'Thing', 'name': name} for name in article['about']],
        'mentions': [{'@type': 'Thing', 'name': name} for name in article['mentions']],
    }
