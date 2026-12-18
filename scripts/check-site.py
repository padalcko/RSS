#!/usr/bin/env python3
"""Static site regression checks. Run from any directory: python3 scripts/check-site.py."""
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin, urlsplit, unquote
import hashlib
import sys
import json
import re
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
BASE = 'https://raccoon-studio.com.ua/'

class Page(HTMLParser):
    def __init__(self, path):
        super().__init__(convert_charrefs=True)
        self.text = path.read_text()
        self.tags = []
        self.feed(self.text)
    def handle_starttag(self, tag, attrs):
        self.tags.append((tag, dict(attrs), self.getpos()[0]))
    def select(self, tag, **attrs):
        return [a for t, a, _ in self.tags if t == tag and all(a.get(k) == v for k, v in attrs.items())]

pages = {str(p.relative_to(ROOT)): Page(p) for p in ROOT.rglob('*.html')}
indexable = {f: p for f, p in pages.items() if Path(f).name != '404.html'}
errors = []

def check(condition, message):
    if not condition:
        errors.append(message)

# Pin approved pixels even when an existing URL is overwritten.
symbol = '/images/brand/raccoon-trishula.webp'
schema_icon = '/images/brand/raccoon-trishula-512.png'
approved = {
    'images/brand/raccoon-trishula.webp': 'f491061e944fba9e6acc68eca851471c944fa9b963dbfe04394c538529ef3e20',
    'images/brand/raccoon-trishula-512.png': '0cde92417884544898c6c70757767f318e483775b839d6106b9837823de49cc0',
    'favicon.ico': 'da157c40b07deb4b9181e6b35ea5977278ba76c2ad9b7130ba037fbd47141a6b',
    'images/brand/raccoon-favicon.ico': 'da157c40b07deb4b9181e6b35ea5977278ba76c2ad9b7130ba037fbd47141a6b',
    'images/brand/raccoon-icon-16.png': '503abda1f665663cbbd2dd99326a8e80f2d6209c5315bf0b1b09e5aaa1458af2',
    'images/brand/raccoon-icon-180.png': '94a5df056beff8a9a24e1702dc3f80bfbc887fd53e4ccd2abe51a1122f621dd2',
    'images/brand/raccoon-icon-192.png': 'a8d82e3dcd973d68887891e738c7cc9fbc3f7d7f52d30e311dcdfc0b98032d45',
    'images/brand/raccoon-icon-32.png': 'dad94ebc848b865ffbcf1206cda74e33a583a70a610b78df811a080d14e0b067',
    'images/brand/raccoon-icon-48.png': 'd6200fa23f9a714dafc5117649fc8dd63cea8e60ee1cafd38befdb8830dd6bd4',
    'images/brand/raccoon-icon-64.png': '668e0cb882999d648210b6aefdb9868c59feb2205c25847887c85113c94d2e0a',
    'images/og-image.jpg': 'b56d34e27b7fef4fe790247b96f71a581e80a180802b173b7635a43bbcd2e755',
    'images/blog/raccoon-workspace-v1.webp': 'd41a3789c366dbc5ea542f5083594ecd2bee11ad49e29c4976fe5f915c530b81',
}
for path, digest in approved.items():
    asset = ROOT / path
    check(asset.is_file() and hashlib.sha256(asset.read_bytes()).hexdigest() == digest,
          f'Missing or changed brand asset: {path}')

manifest = json.loads((ROOT / 'site.webmanifest').read_text())
check({urlsplit(i['src']).path for i in manifest['icons']} ==
      {'/images/brand/raccoon-icon-192.png', schema_icon}, 'Unexpected manifest icons')
for file, page in pages.items():
    marks = [i.get('src') for i in page.select('img') if 'brand-mark' in i.get('class', '').split()]
    check(marks == [symbol, symbol], f'{file}: header/footer logo mismatch')
    if file in ('index.html', 'pl/index.html', 'en/index.html') or file.endswith('404.html'):
        check(len(page.select('img', src=symbol)) == 3, f'{file}: mascot mismatch')
    if file in ('services/index.html', 'pl/uslugi/index.html', 'en/services/index.html'):
        # Service pages reference the homepage entity instead of redeclaring it.
        check(BASE + '#organization' in page.text, f'{file}: missing organization reference')
    elif file in indexable:
        logos = re.findall(r'"logo"\s*:\s*\{[^{}]*?"url"\s*:\s*"([^"]+)"', page.text)
        check(set(logos) == {BASE.rstrip('/') + schema_icon}, f'{file}: organization logo mismatch')
    icons = {urlsplit(i['href']).path for i in page.select('link')
             if i.get('rel') in ('icon', 'apple-touch-icon')}
    check(icons == {'/favicon.ico', '/images/brand/raccoon-icon-32.png',
                    '/images/brand/raccoon-icon-48.png', '/images/brand/raccoon-icon-180.png'},
          f'{file}: icon mismatch')

retired = ('raccoon-logo.webp', 'raccoon-icon-512.png', 'raccoon-blog-mascot.webp')
for path in ROOT.rglob('*'):
    if path == Path(__file__).resolve() or '.git' in path.parts or not path.is_file():
        continue
    check(path.name not in retired, f'Restored retired asset: {path}')
    if path.suffix in {'.html', '.css', '.js', '.py', '.svg', '.json', '.webmanifest', '.md', '.txt'}:
        source = path.read_text()
        check(not any(name in source for name in retired), f'Retired logo reference: {path}')

if '--brand-only' in sys.argv:
    print(json.dumps({'pages': len(pages), 'assets': len(approved), 'errors': errors}, indent=2))
    raise SystemExit(bool(errors))

def route(file):
    return '/' + file.removesuffix('index.html')

def local_target(url, file):
    parsed = urlsplit(urljoin(BASE + file, url))
    if parsed.netloc != 'raccoon-studio.com.ua' or parsed.scheme not in ('https', 'http'):
        return None, None
    target = unquote(parsed.path).lstrip('/')
    if not target or target.endswith('/'):
        target += 'index.html'
    return target, unquote(parsed.fragment)

blog_articles = json.loads((ROOT / 'scripts/content/blog/articles.json').read_text())

titles = []
descriptions = []
image_count = 0
for file, page in pages.items():
    check(len(page.select('h1')) == 1, f'{file}: expected one H1')
    ids = [a['id'] for _, a, _ in page.tags if 'id' in a]
    check(len(ids) == len(set(ids)), f'{file}: duplicate IDs')
    check(len(page.select('main')) == 1, f'{file}: expected one main landmark')
    for tag, attrs, line in page.tags:
        urls = [attrs[k] for k in ('href', 'src') if k in attrs]
        urls += [part.strip().split()[0] for part in attrs.get('srcset', '').split(',') if part.strip()]
        if attrs.get('property') == 'og:image' or attrs.get('name') == 'twitter:image':
            urls.append(attrs.get('content', ''))
        for url in urls:
            target, fragment = local_target(url, file)
            if target is None:
                continue
            check((ROOT / target).is_file(), f'{file}:{line}: missing {url}')
            if fragment and target in pages:
                check(any(a.get('id') == fragment for _, a, _ in pages[target].tags), f'{file}:{line}: missing anchor {url}')
        if tag == 'img':
            image_count += 1
            check('alt' in attrs, f'{file}:{line}: missing image alt')
            check('width' in attrs and 'height' in attrs, f'{file}:{line}: missing image dimensions')
        if tag == 'a' and attrs.get('target') == '_blank':
            check('noopener' in attrs.get('rel', '').split(), f'{file}:{line}: missing noopener')
    if Path(file).name == '404.html':
        check('noindex' in page.select('meta', name='robots')[0]['content'], f'{file}: 404 must be noindex')
        check(not page.select('link', rel='canonical'), f'{file}: 404 must not declare canonical')
        continue
    title = re.search(r'<title>(.*?)</title>', page.text, re.S).group(1).strip()
    titles.append(title)
    metas = page.select('meta', name='description')
    check(len(metas) == 1 and bool(metas[0].get('content')), f'{file}: missing description')
    descriptions.append(metas[0]['content'])
    expected = BASE.rstrip('/') + route(file)
    check(page.select('link', rel='canonical') == [{'rel': 'canonical', 'href': expected}], f'{file}: wrong canonical')
    lang = 'en' if file.startswith('en/') else 'pl' if file.startswith('pl/') else 'uk'
    check(page.select('html')[0]['lang'] == lang, f'{file}: wrong language')
    root_route = route(file)[3:] if lang in ('pl', 'en') else route(file)
    expected_alts = {'uk': BASE.rstrip('/') + root_route, 'pl': BASE.rstrip('/') + '/pl' + root_route, 'x-default': BASE.rstrip('/') + root_route}
    if root_route == '/':
        expected_alts['en'] = BASE + 'en/'
    if '/blog/' in '/' + file:
        article = next((a for a in blog_articles if any(file.endswith('/'+t['slug']+'/index.html') for t in a['translations'].values())), None)
        expected_alts = {(article or {}).get('hreflang', {}).get(l, l): BASE + ('' if l == 'uk' else l + '/') + 'blog/' + (article['translations'][l]['slug']+'/' if article else '') for l in ('uk','pl','en')}
        expected_alts['x-default'] = BASE + 'blog/' + (article['translations']['uk']['slug']+'/' if article else '')
    alts = {a['hreflang']: a['href'] for a in page.select('link', rel='alternate') if 'hreflang' in a}
    check(alts == expected_alts, f'{file}: incorrect language alternatives')
    check(page.select('meta', property='og:url')[0]['content'] == expected, f'{file}: incorrect og:url')
    for alt in alts.values():
        target, _ = local_target(alt, file)
        check(target in indexable, f'{file}: missing language page {alt}')
    check(bool(page.select('link', rel='icon', type='image/png', sizes='32x32')), f'{file}: missing branded PNG favicon')
    check('case-placeholder' not in page.text, f'{file}: placeholder screenshot remains')
    blocks = re.findall(r'<script type="application/ld\+json">(.*?)</script>', page.text, re.S)
    check(bool(blocks), f'{file}: missing JSON-LD')
    structured_nodes = []
    for block in blocks:
        try:
            data = json.loads(block)
            structured_nodes.extend(data.get('@graph', [data]))
        except (ValueError, KeyError, StopIteration) as error:
            errors.append(f'{file}: invalid JSON-LD {error}')
    web_pages = [node for node in structured_nodes if node.get('@type') in ('WebPage', 'Blog', 'BlogPosting')]
    check(bool(web_pages), f'{file}: missing WebPage structured data')
    if web_pages:
        check(web_pages[0]['url'] == expected and web_pages[0]['inLanguage'] == lang, f'{file}: inconsistent structured data')
    if file in ('index.html', 'pl/index.html', 'en/index.html'):
        organizations = [node for node in structured_nodes if node.get('@type') == 'Organization']
        check(len(organizations) == 1, f'{file}: expected one Organization structured-data node')
        if organizations:
            check(len(organizations[0].get('knowsAbout', [])) >= 5, f'{file}: missing organization service areas')
            check(set(organizations[0].get('contactPoint', {}).get('availableLanguage', [])) == {'Ukrainian', 'Polish'}, f'{file}: incorrect organization contact languages')
        faq_pages = [node for node in structured_nodes if node.get('@type') == 'FAQPage']
        check(len(faq_pages) == 1, f'{file}: expected one FAQPage structured-data node')
        if faq_pages:
            check(faq_pages[0].get('url') == expected and faq_pages[0].get('inLanguage') == lang, f'{file}: inconsistent FAQPage structured data')
            check(len(faq_pages[0].get('mainEntity', [])) == 8, f'{file}: expected eight structured FAQ answers')

check(len(set(titles)) == len(titles), 'Duplicate page titles')
check(len(set(descriptions)) == len(descriptions), 'Duplicate descriptions')
ns = {'s': 'http://www.sitemaps.org/schemas/sitemap/0.9', 'x': 'http://www.w3.org/1999/xhtml'}
tree = ET.parse(ROOT / 'sitemap.xml')
locations = [node.text for node in tree.findall('s:url/s:loc', ns)]
check(set(locations) == {BASE.rstrip('/') + route(f) for f in indexable}, 'Sitemap does not match indexable pages')
check(len(locations) == len(set(locations)), 'Duplicate sitemap URLs')
for node in tree.findall('s:url', ns):
    target, _ = local_target(node.find('s:loc', ns).text, 'index.html')
    expected = {a['hreflang']: a['href'] for a in indexable[target].select('link', rel='alternate') if 'hreflang' in a}
    check({a.attrib['hreflang']: a.attrib['href'] for a in node.findall('x:link', ns)} == expected, 'Sitemap hreflang mismatch')
check('Sitemap: ' + BASE + 'sitemap.xml' in (ROOT / 'robots.txt').read_text(), 'robots sitemap link missing')
llms_text = (ROOT / 'llms.txt').read_text()
llms_urls = re.findall(r'\]\((https://raccoon-studio\.com\.ua/[^)]*)\)', llms_text)
check(len(llms_urls) == len(set(llms_urls)), 'Duplicate llms.txt page links')
expected_md = {u + 'index.md' if u.endswith('/') else u.removesuffix('.html') + '.md' for u in locations}
section_links = {BASE + prefix + '#' + section for prefix in ('', 'pl/', 'en/')
                 for section in ('services', 'contacts', 'ukraine-volunteer-support')}
check(set(llms_urls) == set(locations) | expected_md | section_links |
      {BASE + 'llms-full.txt', BASE + 'ai-catalog.json'}, 'llms.txt canonical/Markdown/resource links mismatch')
css = (ROOT / 'styles/style.css').read_text()
for url in re.findall(r'url\([\'"]?([^\)\'"]+)', css):
    target, _ = local_target(url, 'styles/style.css')
    if target:
        check((ROOT / target).is_file(), f'Missing CSS resource: {url}')
check('prefers-reduced-motion' in css, 'Reduced motion rules missing')
redirects = {}
for line in (ROOT / '_redirects').read_text().splitlines():
    if line and not line.startswith('#'):
        source, target, status = line.split()
        check(source not in redirects, f'Duplicate redirect {source}')
        redirects[source] = target
        check((ROOT / target.lstrip('/')).exists() or target in ['/', '/pl/'], f'Missing redirect target {target}')
for source in redirects:
    visited = set()
    current = source
    while current in redirects:
        check(current not in visited, f'Redirect cycle from {source}')
        if current in visited:
            break
        visited.add(current)
        current = redirects[current]
for file in indexable:
    if file.endswith('index.html'):
        continue
    path = '/' + file
    check(redirects.get(path[:-5]) == path, f'Missing clean URL redirect: {path}')
for file in ['index.html', 'pl/index.html', 'en/index.html',
             'portfolio/index.html', 'pl/portfolio/index.html', 'en/portfolio/index.html']:
    page = pages[file]
    prefix = '/' + file.split('/')[0] if file.startswith(('pl/', 'en/')) else ''
    for slug in ['gloss-garage', 'expres-polish', 'laser-tech-service', 'lts-market', 'velora-studio']:
        check(bool(page.select('a', href=f'{prefix}/cases/{slug}/')), f'{file}: missing case {slug}')
        check(any(slug + '-portfolio.webp' in a.get('src', '') for a in page.select('img')), f'{file}: missing cover {slug}')
print(json.dumps({'pages': len(pages), 'indexable': len(indexable), 'images': image_count, 'sitemap_urls': len(locations), 'errors': errors}, ensure_ascii=False, indent=2))
raise SystemExit(bool(errors))
