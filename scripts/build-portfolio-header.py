#!/usr/bin/env python3
"""Use the localized homepage header on each portfolio page."""
from hashlib import sha256
import re

from ai_resources import local_path
from services_data import HOME_PATHS

HEADER = re.compile(r'<header\b[^>]*>.*?</header>', re.S)
LANGUAGE_LINK = re.compile(r'href="[^"]+"( class="language-link" lang="(uk|pl|en)")')
PORTFOLIO = {lang: home + 'portfolio/' for lang, home in HOME_PATHS.items()}


def build():
    assets = {'href': '/styles/style.css', 'src': '/script/script.js'}
    versions = {asset: sha256(local_path(asset).read_bytes()).hexdigest()[:12]
                for asset in assets.values()}
    for lang, route in PORTFOLIO.items():
        template = HEADER.search(local_path(HOME_PATHS[lang]).read_text())[0]
        header = template.replace('class="header"', 'class="header header--studio"', 1)
        header = re.sub(r'\n[ \t]*<ul class="contacts-list">.*?</ul>\n', '\n', header, count=1, flags=re.S)
        header = LANGUAGE_LINK.sub(lambda match: f'href="{PORTFOLIO[match[2]]}"{match[1]}', header)
        header, count = re.subn(r'class="nav-link" href="' + re.escape(route) + '"',
                                f'class="nav-link active" href="{route}" aria-current="page"', header)
        if count != 1:
            raise ValueError(f'Expected one portfolio navigation link in {lang}, found {count}')
        path = local_path(route)
        source = path.read_text()
        updated, count = HEADER.subn(lambda _: header, source, count=1)
        if count != 1:
            raise ValueError(f'Missing portfolio header in {route}')
        for attr, asset in assets.items():
            updated = re.sub(rf'{attr}="{re.escape(asset)}(?:\?v=[0-9a-f]+)?"',
                             f'{attr}="{asset}?v={versions[asset]}"', updated, count=1)
        if updated != source:
            path.write_text(updated)
    print(f'Synchronized {len(PORTFOLIO)} portfolio headers from the homepages.')


if __name__ == '__main__':
    build()
