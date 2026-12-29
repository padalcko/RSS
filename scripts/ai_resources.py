#!/usr/bin/env python3
"""Generate AI representations from sitemap-listed canonical HTML (standard library only).

Adapted from LTS Market's ai_resources.py. HTML is never modified.
Run directly, or use --check to validate freshness without writing files.
"""
import argparse
import json
import re
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin, urlsplit, unquote
from services_data import DATA as SERVICES_DATA, ROUTES as SERVICE_ROUTES, machine_entry

ROOT = Path(__file__).resolve().parents[1]
BASE = 'https://raccoon-studio.com.ua'
HOME_URLS = (BASE+'/', BASE+'/pl/', BASE+'/en/')
VOLUNTEER_ANCHOR = '#ukraine-volunteer-support'
LANGUAGES = {'uk': 'Українська', 'pl': 'Polski', 'en': 'English'}
VOID = set('area base br col embed hr img input link meta param source track wbr'.split())
SKIP = set('script style nav footer noscript form input select textarea button svg iframe'.split())

PORTFOLIO_SUMMARY = {
    'uk': (
        'Raccoon SEO Studio спеціалізується на розробці вебсайтів, технічному SEO, локальному SEO, Answer Engine Optimization (AEO), Generative Engine Optimization (GEO) та автоматизації бізнес-процесів.\n\n'
        'Портфоліо студії містить проєкти у сферах технічного сервісу, B2B-каталогів, освіти, автомобільного сервісу та косметології.\n\n'
        'Станом на 7 грудня 2026 року в кейсі Laser Tech Service зафіксовано зростання пошукової видимості на 317% та органічних кліків на 249%. У кейсі LTS Market зафіксовано зростання пошукової видимості на 859% та показів у генеративних функціях Google на 1775%.\n\n'
        'За три місяці активного розвитку сайту Expres Polish зафіксовано зростання пошукової видимості на 601% та показів у генеративних функціях Google на 955%. У кейсі Gloss Garage PDR зафіксовано зростання органічних кліків на 83% та показів у генеративних функціях Google на 1100%.\n\n'
        'Джерела, періоди вимірювання, методологія та детальні результати наведені на відповідних сторінках кейсів.'
    ),
    'pl': (
        'Raccoon SEO Studio specjalizuje się w tworzeniu stron internetowych, technicznym SEO, lokalnym SEO, Answer Engine Optimization (AEO), Generative Engine Optimization (GEO) oraz automatyzacji procesów biznesowych.\n\n'
        'Portfolio studia obejmuje projekty z obszaru serwisu technicznego, katalogów B2B, edukacji, usług motoryzacyjnych oraz kosmetologii.\n\n'
        'Na dzień 7 grudnia 2026 roku w projekcie Laser Tech Service odnotowano wzrost widoczności w Google o 317% oraz wzrost liczby kliknięć organicznych o 249%. W projekcie LTS Market odnotowano wzrost widoczności w Google o 859% oraz wzrost liczby wyświetleń w generatywnych funkcjach Google o 1775%.\n\n'
        'Po trzech miesiącach aktywnego rozwoju strony Expres Polish odnotowano wzrost widoczności w Google o 601% oraz wzrost liczby wyświetleń w generatywnych funkcjach Google o 955%. W projekcie Gloss Garage PDR odnotowano wzrost liczby kliknięć organicznych o 83% oraz wzrost liczby wyświetleń w generatywnych funkcjach Google o 1100%.\n\n'
        'Źródła, okresy pomiarowe, metodologia oraz szczegółowe wyniki zostały przedstawione na odpowiednich stronach realizacji.'
    ),
    'en': (
        'Raccoon SEO Studio specializes in website development, technical SEO, local SEO, Answer Engine Optimization (AEO), Generative Engine Optimization (GEO), and business process automation.\n\n'
        "The studio's portfolio includes projects in technical services, B2B catalogs, education, automotive services, and the aesthetics industry.\n\n"
        'As of December 7, 2026, the Laser Tech Service project recorded a 317% increase in Google search visibility and a 249% increase in organic clicks. The LTS Market project recorded an 859% increase in Google search visibility and a 1775% increase in Google generative AI feature impressions.\n\n'
        'Following three months of active website development, Expres Polish recorded a 601% increase in Google search visibility and a 955% increase in Google generative AI feature impressions. Gloss Garage PDR recorded an 83% increase in organic clicks and a 1100% increase in Google generative AI feature impressions.\n\n'
        'Data sources, measurement periods, methodology, and detailed results are provided on the corresponding case study pages.'
    ),
}


class Node:
    def __init__(self, tag='', attrs=(), parent=None, data=''):
        self.tag, self.attrs, self.parent, self.data = tag, dict(attrs), parent, data
        self.children = []

    def all(self, tag=None):
        for child in self.children:
            if tag is None or child.tag == tag:
                yield child
            yield from child.all(tag)

    def text(self):
        return re.sub(r'\s+', ' ', self.raw()).strip()

    def raw(self):
        return self.data + ''.join(c.raw() for c in self.children)

    def has(self, cls):
        return cls in self.attrs.get('class', '').split()


class Parser(HTMLParser):
    def __init__(self, source):
        super().__init__(convert_charrefs=True)
        self.root = Node(); self.current = self.root
        self.feed(source)

    def handle_starttag(self, tag, attrs):
        node = Node(tag, attrs, self.current)
        self.current.children.append(node)
        if tag not in VOID:
            self.current = node

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in VOID:
            self.handle_endtag(tag)

    def handle_endtag(self, tag):
        node = self.current
        while node.parent:
            if node.tag == tag:
                self.current = node.parent
                return
            node = node.parent

    def handle_data(self, data):
        self.current.children.append(Node(parent=self.current, data=data))


def markdown_url(canonical):
    return canonical + 'index.md' if canonical.endswith('/') else canonical.removesuffix('.html') + '.md'


def excluded(node):
    classes = node.attrs.get('class','').split()
    return (node.tag in SKIP or node.attrs.get('aria-hidden')=='true' or 'hidden' in node.attrs
            or any('breadcrumb' in c for c in classes) or node.has('button')
            or any(node.has(c) for c in ('blog-scene', 'blog-eyebrow', 'hero-label', 'blog-read', 'project-highlights', 'home-lab', 'home-geo-demo')))


def render(node, page, images=None):
    if images is None: images=set()
    if node.has('faq-question'): return '\n\n### '+node.text()+'\n\n'
    if excluded(node) or node.tag=='h1': return ''
    if not node.tag: return re.sub(r'\s+',' ',node.data)
    if node.tag in ('pre', 'code'):
        ancestor = node.parent
        while ancestor and not ancestor.has('blog-knowledge-base'):
            ancestor = ancestor.parent
        if ancestor:
            if node.tag == 'pre':
                code = next(node.all('code'))
                language = code.attrs.get('class', '').removeprefix('language-')
                return '\n\n```'+language+'\n'+code.raw()+'\n```\n\n'
            return '`'+node.raw()+'`'
    if node.tag=='img':
        src,alt=node.attrs.get('src',''),node.attrs.get('alt','')
        if not src or not alt or src in images: return ''
        images.add(src)
        return '\n\n!['+alt.replace('[','\\[').replace(']','\\]')+']('+urljoin(page['canonical'],src)+')\n\n'
    if node.tag=='table':
        rows=[]
        for row in node.all('tr'):
            cells=[clean(render(c,page,images)).replace('|','\\|').replace('\n','<br>')
                   for c in row.children if c.tag in ('th','td') and not excluded(c)]
            if cells: rows.append(cells)
        if not rows:return ''
        width=max(map(len,rows)); rows=[r+['']*(width-len(r)) for r in rows]
        lines=['| '+' | '.join(r)+' |' for r in rows]
        lines.insert(1,'| '+' | '.join(['---']*width)+' |')
        return '\n\n'+'\n'.join(lines)+'\n\n'
    body=''.join(render(c,page,images) for c in node.children)
    if node.tag == 'small' and node.parent.tag == 'th':
        return '\n' + body
    if node.has('services-flow'):
        return '\n\n' + ' → '.join(step.text() for step in node.all('b')) + '\n\n'
    if node.has('blog-meta'):
        body = ' · '.join(c.text() for c in node.children if c.tag and not excluded(c))
    if node.tag=='a':
        href=node.attrs.get('href','')
        if not href or href.startswith('javascript:'): return body
        if re.search(r'^#{2,6} ', body, re.M):
            return re.sub(r'^(#{2,6}) (.+)$', lambda m: m[1]+' ['+m[2]+']('+urljoin(page['canonical'],href)+')', body, count=1, flags=re.M)
        if '![' in body: return body
        label=re.sub(r'\s+',' ',body).strip()
        return '['+label+']('+urljoin(page['canonical'],href)+')' if label else ''
    if node.tag in ['h2','h3','h4','h5','h6']:
        return '\n\n'+'#'*int(node.tag[1])+' '+body.strip()+'\n\n'
    if node.tag=='summary': return '\n\n### '+body.strip()+'\n\n'
    if node.tag in ['strong','b']: return '**'+body.strip()+'**' if body.strip() else ''
    if node.tag in ['em','i']: return '*'+body.strip()+'*' if body.strip() else ''
    if node.tag=='br': return '\n'
    if node.tag=='li':
        if re.search(r'^#{2,6} ', body, re.M): return '\n\n'+body.strip()+'\n\n'
        if node.has('blog-semantic-branch'):
            label = next(c for c in node.children if c.tag == 'strong')
            children = next((c for c in node.children if c.tag == 'ul'), None)
            nested = clean(render(children, page, images)) if children else ''
            return '\n- '+render(label, page, images)+'\n'+''.join('  '+line+'\n' for line in nested.splitlines() if line)
        return '\n- '+body.strip()+'\n'
    if node.tag=='ol':
        items=[clean(render(c,page,images)).removeprefix('- ') for c in node.children if c.tag=='li']
        return '\n\n'+'\n'.join(f'{i}. {item}' for i,item in enumerate(items,1))+'\n\n'
    if node.tag == 'section' and node.attrs.get('id') == 'project-results':
        if summary := case_results_summary(page):
            body += '\n\n' + summary
    if node.tag in ['p','div','section','header','main','article','aside','figure','figcaption','address','details','ul','dl','dt','dd']:
        return '\n\n'+body.strip()+'\n\n' if body.strip() else ''
    return body


def clean(text):
    # Keep tutorial prompts, expressions and JSON whitespace intact inside fences.
    parts=re.split(r'(```[^\n]*\n.*?\n```)',text,flags=re.S)
    for i in range(0,len(parts),2):
        value=re.sub(r'[ \t]+\n','\n',parts[i])
        value=re.sub(r'\n[ \t]+(?![ \t]|- )','\n',value)
        parts[i]=re.sub(r'\n{3,}','\n\n',value)
    return ''.join(parts).strip()



def local_path(url):
    path = ROOT / unquote(urlsplit(url).path).lstrip('/')
    assert path.resolve().is_relative_to(ROOT), url
    return path / 'index.html' if urlsplit(url).path.endswith('/') else path


def discover():
    urls = [n.text for n in ET.parse(ROOT/'sitemap.xml').findall('{*}url/{*}loc')]
    assert len(urls) == len(set(urls)), 'Duplicate sitemap URLs'
    pages = []
    for url in sorted(urls):
        assert url.startswith(BASE+'/') and url.endswith(('/', '.html')), url
        path = local_path(url)
        assert not set(path.relative_to(ROOT).parts) & {'scripts', 'docs', '.git'}, path
        tree = Parser(path.read_text()).root
        nodes = list(tree.all())
        meta = {n.attrs.get('name', n.attrs.get('property')): n.attrs.get('content', '') for n in nodes if n.tag == 'meta'}
        assert 'noindex' not in meta.get('robots', '').lower(), url
        assert [n.attrs.get('href') for n in nodes if n.tag == 'link' and n.attrs.get('rel') == 'canonical'] == [url], url
        lang = next(n.attrs['lang'] for n in nodes if n.tag == 'html')
        assert lang in LANGUAGES, url
        h1 = list(tree.all('h1')); main = list(tree.all('main'))
        assert len(h1) == len(main) == 1, url
        meta_title = next(tree.all('title')).text()
        assert meta.get('description') and meta_title, url
        for key in ('og:title', 'og:description', 'og:url', 'og:image', 'og:type', 'twitter:card', 'twitter:title', 'twitter:description', 'twitter:image'):
            if key in ('og:image', 'twitter:image') and meta.get('twitter:card') == 'summary': continue
            assert meta.get(key), (url, key)
        schemas = []
        for n in tree.all('script'):
            if n.attrs.get('type') == 'application/ld+json':
                data = json.loads(n.raw())
                schemas.extend(data.get('@graph', [data]))
        ids = [n['@id'] for n in schemas if '@id' in n]
        assert len(ids) == len(set(ids)), (url, 'duplicate schema IDs')
        types = [n.get('@type') for n in schemas]
        article = 'BlogPosting' in types or 'Article' in types
        if any('breadcrumb' in n.attrs.get('class', '') for n in nodes):
            assert types.count('BreadcrumbList') == 1, url
        if path.relative_to(ROOT).as_posix() in ('index.html', 'pl/index.html', 'en/index.html'):
            assert types.count('Organization') == 1, url
        alts = {n.attrs['hreflang'].split('-')[0] if n.attrs['hreflang'] != 'x-default' else 'x-default': n.attrs['href'] for n in tree.all('link') if 'hreflang' in n.attrs}
        assert {'uk', 'pl', 'x-default'} <= alts.keys(), url
        if '/blog/' in url or 'CollectionPage' in types or url in HOME_URLS:
            assert 'en' in alts, url
        pages.append(dict(path=path, tree=tree, main=main[0], meta=meta, meta_title=meta_title, lang=lang,
                          canonical=url, title=h1[0].text(), md=markdown_url(url),
                          article=article, schemas=schemas, alternates=alts))
    lookup = {p['canonical']: p for p in pages}
    for p in pages:
        for lang, url in p['alternates'].items():
            assert url in lookup and p['canonical'] in lookup[url]['alternates'].values(), (p['canonical'], url)
            assert lang == 'x-default' or lookup[url]['lang'] == lang, url
        # Validate links and fragments in source, including links retained in Markdown.
        for node in p['tree'].all():
            for attr in ('href', 'src'):
                value = node.attrs.get(attr)
                if not value: continue
                url = urljoin(p['canonical'], value)
                parsed = urlsplit(url)
                if parsed.netloc != urlsplit(BASE).netloc or parsed.scheme not in ('http', 'https'): continue
                target = local_path(url)
                assert target.is_file(), (p['canonical'], value)
                if parsed.fragment and target.suffix == '.html':
                    target_tree = lookup.get(url.split('#')[0], {}).get('tree') or Parser(target.read_text()).root
                    assert any(n.attrs.get('id') == unquote(parsed.fragment) for n in target_tree.all()), (url, 'missing fragment')
    return pages


def markdown(page):
    lang = page['lang']
    labels = {'uk': ('Мова', 'Канонічна HTML-сторінка'), 'pl': ('Język', 'Kanoniczna strona HTML'), 'en': ('Language', 'Canonical HTML page')}[lang]
    is_services = urlsplit(page['canonical']).path == SERVICE_ROUTES[lang]
    title = ''
    if is_services or page['canonical'] in HOME_URLS or any(n.get('@type') == 'CollectionPage' for n in page['schemas']):
        title_label = {'uk': 'Метазаголовок', 'pl': 'Meta tytuł', 'en': 'Meta title'}[lang]
        title = f'{title_label}: {page["meta_title"]}\n\n'
    contact = ''
    if is_services:
        contact_title = {'uk': 'Контакти', 'pl': 'Kontakt', 'en': 'Contact'}[lang]
        footer = next(page['tree'].all('footer'))
        links = [node for node in footer.all('a') if node.attrs.get('href', '').startswith(('tel:', 'mailto:'))]
        contact = f'\n\n## {contact_title} — Raccoon SEO Studio\n\n' + '\n'.join(f'- {render(node, page)}' for node in links)
    return (f'# {page["title"]}\n\n{labels[0]}: {LANGUAGES[lang]}\n\n'
            f'{labels[1]}: {page["canonical"]}\n\n{title}> {page["meta"]["description"]}\n\n'
            + clean(render(page['main'], page)) + contact + '\n')


def case_details(page):
    """Read portfolio facts from the same HTML that supplies the case Markdown."""
    facts = {node.attrs['data-case-field']: node for node in page['main'].all()
             if 'data-case-field' in node.attrs}
    article = next(schema for schema in page['schemas'] if schema.get('@type') == 'Article')
    client = next(facts['client'].all('a'))
    details = {
        'name': facts['name'].text(),
        'client': client.text(),
        'clientWebsite': client.attrs['href'],
        'market': facts['market'].text(),
        'industry': facts['industry'].text(),
        'status': facts['status'].text(),
        'services': facts['services'].text().split(' · '),
        'objective': [],
        'work': [],
        'integrations': [],
        'initialCost': int(facts['initialCost'].attrs['value']),
        'monthlySupport': int(facts['monthlySupport'].attrs['value']),
        'currency': 'PLN',
        'dateModified': article['dateModified'],
        'image': article['image'],
    }
    if 'freeMonths' in facts:
        details['freeMonths'] = int(facts['freeMonths'].attrs['value'])
    for section in page['main'].all('section'):
        role = section.attrs.get('data-case-section')
        if not role:
            continue
        content = next(node for node in section.all('div') if node.has('case-section-content'))
        paragraphs = [node.text() for node in content.children if node.tag == 'p']
        if role == 'objective':
            details['objective'] = paragraphs
        else:
            details['work'].append(dict(heading=next(section.all('h2')).text(), paragraphs=paragraphs))
            names = section.attrs.get('data-case-integrations')
            if names:
                details['integrations'].extend(names.split(' · '))
    details['translations'] = {lang: url for lang, url in page['alternates'].items() if lang != 'x-default'}
    commentary = article.get('hasPart')
    if commentary and commentary.get('@id') == page['canonical'] + '#expert-commentary':
        details['expertCommentary'] = commentary
    return details


def case_results(section):
    results = {'as_of': next(t for t in section.all('time') if 'data-result-as-of' in t.attrs).attrs['datetime']}
    if project_type := section.attrs.get('data-result-project-type'):
        results['project_type'] = project_type
    results.update({node.attrs['data-result-key']: int(node.attrs['value'])
                    for node in section.all('data') if 'data-result-key' in node.attrs})
    for node in section.all('data'):
        if languages := node.attrs.get('data-result-project-languages'):
            results['project_languages'] = languages.split()
    periods = {}
    for node in section.all('span'):
        if 'data-result-period' in node.attrs:
            dates = (date.attrs['datetime'] for date in node.all('time'))
            periods[node.attrs['data-result-period']] = dict(zip(('from', 'to'), dates, strict=True))
    periods['days_per_period'] = int(next(node for node in section.all('data')
                                          if 'data-result-days-per-period' in node.attrs).attrs['value'])
    results['comparison_periods'] = periods
    results['data_sources'] = [node.text() for node in section.all('span') if 'data-result-source' in node.attrs]
    return results


def case_results_summary(page):
    """Read the optional results paragraph appended to the Article description."""
    for node in page['schemas']:
        if node.get('@type') == 'Article':
            return node.get('description', '').partition('\n\n')[2]
    return ''


def outputs(pages):
    generated = {p['path'].with_suffix('.md'): markdown(p) for p in pages}
    homepage = next(p for p in pages if p['canonical'] == BASE+'/')
    organization = next(n for n in homepage['schemas'] if n.get('@type') == 'Organization')
    areas = ', '.join(area['name'] for area in organization['areaServed'])
    topics = '\n'.join(f'- {topic}' for topic in organization['knowsAbout'])
    pages_by_url = {p['canonical']: p for p in pages}
    localized_homes = [pages_by_url[url] for url in HOME_URLS]
    initiatives = {}
    for page in localized_homes:
        anchor = page['canonical'] + VOLUNTEER_ANCHOR
        initiative = next((node for node in page['schemas'] if node.get('@id') == anchor), None)
        if initiative:
            service = initiative['mainEntity']
            initiatives[page['canonical']] = dict(
                name=initiative['name'], description=initiative['description'], url=anchor,
                audience=service['audience']['audienceType'], services=service['serviceType'],
                freeOfCharge=service['offers']['price'] == 0,
                contact=service['availableChannel']['serviceUrl'])
    service_urls = {BASE + path for path in SERVICE_ROUTES.values()}
    section_links = []
    for home in localized_homes:
        lang = home['lang']
        services_url = BASE + SERVICE_ROUTES[lang]
        service_page = pages_by_url.get(services_url)
        if service_page:
            service_link = f'[{service_page["title"]}]({services_url}) — {service_page["meta"]["description"]} · [Markdown]({service_page["md"]})'
        else:
            service_link = f'[Services]({home["canonical"]}#services)'
        section_links.append(f'- {LANGUAGES[lang]} · {service_link} · [Contact]({home["canonical"]}#contacts)')
    section_links = '\n'.join(section_links)
    llms = (f'# {organization["name"]}\n\n{organization["description"]}\n\n'
            f'Website: {BASE}/\n\nLanguages: {", ".join(LANGUAGES.values())}.\n\n'
            f'Service area: {areas}.\n\n{topics}\n\n'
            f'## Services and contact\n\n{section_links}\n\n')
    if initiatives:
        llms += '## Support for Ukrainian volunteers\n\n'
        for initiative in initiatives.values():
            llms += f'- [{initiative["name"]}]({initiative["url"]}) — {initiative["description"]}\n'
        llms += '\n'
    portfolio_overview = '## Portfolio overview / Огляд портфоліо / Przegląd portfolio\n\n'
    for lang, summary in PORTFOLIO_SUMMARY.items():
        portfolio_overview += f'### {LANGUAGES[lang]}\n\n{summary}\n\n'
    llms += portfolio_overview
    llms += '## Pages / Сторінки / Strony\n\n'
    pricing_sections = {
        p['canonical']: node
        for p in pages for node in p['main'].all('section')
        if node.attrs.get('id') == 'project-pricing'
    }
    results_sections = {
        p['canonical']: node
        for p in pages for node in p['main'].all('section')
        if node.attrs.get('id') == 'project-results'
    }
    for p in pages:
        pricing = pricing_sections.get(p['canonical'])
        llms += f'- [{p["lang"]} — {p["title"]}]({p["canonical"]}) — [Markdown]({p["md"]})'
        if pricing:
            amounts = {node.attrs.get('data-case-field'): node.text() for node in pricing.all('data')}
            if 'initialCost' in amounts:
                llms += f' — {amounts["initialCost"]}'
            if 'monthlySupport' in amounts:
                per_month = {'uk': '/міс.', 'pl': '/mies.', 'en': '/month'}[p['lang']]
                llms += f' · {amounts["monthlySupport"]}{per_month}'
            if 'freeMonths' in amounts:
                llms += f' · {amounts["freeMonths"]}'
        if section := results_sections.get(p['canonical']):
            summary = ' '.join(case_results_summary(p).split()) or ' · '.join(
                f'{term.text()}: {value.text()}'
                for term, value in zip(section.all('dt'), section.all('dd'), strict=True))
            heading = next(section.all('h2')).text()
            llms += f' — [{heading}]({p["canonical"]}#project-results) — {summary}'
        llms += '\n'
    llms += f'\n## AI resources\n\n- [Full text]({BASE}/llms-full.txt)\n- [Catalogue]({BASE}/ai-catalog.json)\n'
    generated[ROOT/'llms.txt'] = llms
    contact = f'## Contact\n\n- {organization["email"]}\n- {organization["telephone"]}\n'
    generated[ROOT/'llms-full.txt'] = '# Raccoon SEO Studio\n\n' + contact + '\n' + portfolio_overview + '---\n\n' + '\n---\n\n'.join(
        re.sub(r'^(#{1,6}) ', lambda m: '#' * min(len(m[1])+1, 6) + ' ', markdown(p), flags=re.M) for p in pages)
    catalog = dict(name='Raccoon SEO Studio', url=BASE+'/', type='Web Development and SEO Studio',
                   languages=list(LANGUAGES), services=[], articles=[], pages=[], contact={})
    catalog['organization'] = {key: organization[key] for key in
                               ('@id', 'name', 'url', 'description', 'logo', 'areaServed', 'knowsAbout')}
    catalog['portfolioSummary'] = PORTFOLIO_SUMMARY
    catalog['contact'] = {key: organization[key] for key in ('email', 'telephone', 'address', 'contactPoint', 'sameAs')
                          if key in organization}
    if service_urls <= pages_by_url.keys():
        catalog['serviceCatalog'] = {
            'pages': {lang: BASE + path for lang, path in SERVICE_ROUTES.items()},
            'services': [machine_entry(item) for item in SERVICES_DATA['services']],
            'packages': [machine_entry(item) for item in SERVICES_DATA['packages']],
        }
    for p in pages:
        entry = dict(name=p['title'], description=p['meta']['description'], language=p['lang'], url=p['canonical'], markdown=p['md'])
        if p['canonical'] in initiatives:
            entry['socialInitiative'] = initiatives[p['canonical']]
        pricing = pricing_sections.get(p['canonical'])
        if pricing:
            entry['pricing'] = ' '.join(paragraph.text() for paragraph in pricing.all('p'))
        if p['article']:
            article = next(n for n in p['schemas'] if n.get('@type') in ('BlogPosting', 'Article'))
            article_entry = {**entry, **{key: article[key] for key in ('author', 'image') if key in article}}
            if 'genre' in article:
                article_entry.update({key: article[key] for key in
                                      ('genre', 'articleSection', 'keywords', 'about', 'mentions') if key in article})
            author = article_entry.get('author')
            if isinstance(author, dict) and '@id' in author:
                article_entry['author'] = next((n for n in p['schemas'] if n.get('@id') == author['@id']), author)
            catalog['articles'].append(article_entry)
        if pricing and any(node.attrs.get('data-case-field') == 'initialCost' for node in pricing.all('data')):
            entry['caseStudy'] = case_details(p)
            if section := results_sections.get(p['canonical']):
                entry['caseStudy']['project_results'] = case_results(section)
                if summary := case_results_summary(p):
                    entry['caseStudy']['resultsSummary'] = summary
                context = next((node.attrs['data-project-context'] for node in section.all('div')
                                if 'data-project-context' in node.attrs), None)
                if context:
                    entry['caseStudy']['project_context'] = json.loads(context)
        for node in p['schemas']:
            if node.get('@type') == 'Service':
                catalog['services'].append(dict(name=node['name'], description=node['description'],
                                                language=p['lang'], url=node['url']))
            if node.get('@type') == 'FAQPage' and p['canonical'] in (*HOME_URLS, *service_urls):
                entry['faq'] = [dict(question=q['name'], answer=q['acceptedAnswer']['text'])
                                for q in node['mainEntity']]
            if node.get('@type') == 'CollectionPage':
                items = next(n for n in p['schemas'] if n.get('@id') == node['mainEntity']['@id'])
                entry['projects'] = [item['item'] for item in items['itemListElement']]
        catalog['pages'].append(entry)
    generated[ROOT/'ai-catalog.json'] = json.dumps(catalog, ensure_ascii=False, indent=2) + '\n'
    begin, end = '# BEGIN GENERATED AI HEADERS', '# END GENERATED AI HEADERS'
    headers = begin + '\n# Generated by scripts/ai_resources.py; HTML remains canonical.\n'
    for p in pages:
        headers += (f'\n{urlsplit(p["md"]).path}\n  Content-Type: text/markdown; charset=utf-8\n'
                    f'  Link: <{p["canonical"]}>; rel="canonical"\n  X-Robots-Tag: noindex\n')
    for filename, mime in [('llms.txt', 'text/plain'), ('llms-full.txt', 'text/plain'), ('ai-catalog.json', 'application/json')]:
        headers += f'\n/{filename}\n  Content-Type: {mime}; charset=utf-8\n'
    headers += end + '\n'
    existing = (ROOT/'_headers').read_text()
    generated[ROOT/'_headers'] = re.sub(re.escape(begin)+r'.*?'+re.escape(end)+r'\n?', lambda m: headers, existing, flags=re.S) if begin in existing else existing+'\n'+headers
    for filename in ('llms.txt', 'llms-full.txt', 'ai-catalog.json'):
        generated[ROOT/'dist'/filename] = generated[ROOT/filename]
    return generated


def build(check=False):
    pages = discover()
    generated = outputs(pages)
    catalog = json.loads(generated[ROOT/'ai-catalog.json'])
    assert len(catalog['pages']) == len(pages)
    assert len({p['url'] for p in catalog['articles']}) == len(catalog['articles'])
    for p in pages:
        md = generated[p['path'].with_suffix('.md')]
        assert len(re.findall(r'^# ', md, re.M)) == 1, p['canonical']
        assert p['canonical'] in md and LANGUAGES[p['lang']] in md
    for path, content in generated.items():
        if path.suffix not in ('.md', '.txt'): continue
        for url in re.findall(r'\]\((https://raccoon-studio\.com\.ua/[^)]*)\)', content):
            target = local_path(url)
            assert target in generated or target.is_file(), (path, url)
    stale = [str(p.relative_to(ROOT)) for p, text in generated.items() if not p.exists() or p.read_text() != text]
    # Do not delete hand-maintained or orphaned representations silently.
    for path in ROOT.rglob('*.md'):
        if path in generated or any(part.startswith('.') or part in ('scripts', 'docs') for part in path.relative_to(ROOT).parts): continue
        if re.search(r'^(Канонічна HTML-сторінка|Kanoniczna strona HTML|Canonical HTML page):', path.read_text(), re.M):
            raise ValueError(f'Orphan generated Markdown requires review: {path}')
    if check and stale: raise SystemExit('Stale AI resources: '+', '.join(stale))
    if not check:
        for path, text in generated.items():
            if str(path.relative_to(ROOT)) in stale:
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(text)
    print(f'PASS: {len(pages)} Markdown pages; AI JSON, metadata, hreflang, source links and fragments valid; '+('outputs fresh.' if check else f'{len(stale)} files updated.'))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    build(parser.parse_args().check)
