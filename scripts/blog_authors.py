"""One author registry and component for all localized blog output."""
from html import escape
import json
from pathlib import Path
import re

DATA = json.loads((Path(__file__).parent / 'content/blog/authors.json').read_text())


def author(article):
    return DATA['authors'][article['authorId']]


def name(article, lang):
    return author(article)['names'][lang]


def job_title(article, lang):
    data = author(article)
    return data.get('jobTitles', {}).get(lang, data.get('jobTitle'))


def schema(article, lang, base):
    data = author(article)
    entity = {'@type': data['type'], '@id': base + data['id'],
              'name': data['names'][lang], 'image': base + data['image']}
    title = job_title(article, lang)
    if title:
        entity['jobTitle'] = title
    if data.get('organization'):
        entity['worksFor'] = {'@id': base + DATA['authors'][data['organization']]['id']}
    if data.get('sameAs'):
        entity['sameAs'] = data['sameAs']
    return entity


def reference(article, base):
    return {'@id': base + author(article)['id']}


def component(article, lang):
    data = author(article)
    professional_title = job_title(article, lang)
    title = '<p>' + escape(professional_title) + '</p>' if professional_title else ''
    organization = ('<p>' + escape(DATA['authors'][data['organization']]['names'][lang]) + '</p>') if data.get('organization') and data.get('showOrganization', True) else ''
    return (f'<aside class="blog-author"><h2>{escape(DATA["labels"][lang])}</h2>'
            f'<img class="blog-author-photo" src="{escape(data["image"], quote=True)}" width="96" height="96" alt="{escape(data["names"][lang], quote=True)}" loading="lazy" decoding="async">'
            f'<p>{escape(data["names"][lang])}</p>{title}{organization}</aside>')


def update_page(html, lang, base, article=None, articles=()):
    """Author-only generation preserves article prose, chrome and unrelated metadata."""
    if article:
        html, count = re.subn(r'<aside class="blog-author">.*?</aside>',
                              lambda m: component(article, lang), html, flags=re.S)
        assert count == 1, (article['id'], lang, 'author component')
        def byline(match):
            content, count = re.subn(r'<span>.*?</span>', lambda m: '<span>'+escape(name(article, lang))+'</span>', match[0], count=1)
            assert count == 1
            return content
        html, count = re.subn(r'<header class="blog-article-heading">.*?</header>', byline, html, flags=re.S)
        assert count == 1
    metadata_author = article or {'authorId': 'raccoon-seo-studio'}
    html = re.sub(r'<meta name="author"[^>]*>', lambda m: '<meta name="author" content="'+escape(name(metadata_author, lang), quote=True)+'">', html)
    by_route = {('/' if lang == 'uk' else '/'+lang+'/')+'blog/'+a['translations'][lang]['slug']+'/': a for a in articles}
    def card(match):
        content = match[0]
        route = re.search(r'<a href="([^"]+)"', content)[1]
        target = by_route[route]
        return re.sub(r'(<p class="blog-meta"><span>).*?(</span>)', lambda m: m[1]+escape(name(target, lang))+m[2], content, count=1, flags=re.S)
    html = re.sub(r'<li class="blog-card".*?</li>', card, html, flags=re.S)
    def structured(match):
        data = json.loads(match[1])
        graph = data['@graph']
        for node in graph:
            if article and author(article)['type'] == 'Organization' and node.get('@id') == base + author(article)['id']:
                node.update(schema(article, lang, base))
            if article and node.get('@type') == 'BlogPosting':
                node['author'] = (schema(article, lang, base) if author(article)['type'] == 'Person' else reference(article, base))
            if not article and node.get('@type') == 'Blog':
                used = {}
                for post in node['blogPost']:
                    target = by_route[post['url'].removeprefix(base)]
                    post['author'] = reference(target, base)
                    if author(target)['type'] == 'Person':
                        entity = schema(target, lang, base)
                        used[entity['@id']] = entity
                existing_ids = {n.get('@id') for n in graph}
                graph.extend(n for key, n in used.items() if key not in existing_ids)
        return '<script type="application/ld+json">'+json.dumps(data, ensure_ascii=False)+'</script>'
    return re.sub(r'<script type="application/ld\+json">(.*?)</script>', structured, html, flags=re.S)
