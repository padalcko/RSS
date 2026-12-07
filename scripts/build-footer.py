#!/usr/bin/env python3
"""Synchronize static footers from the three localized homepages."""

import re
import xml.etree.ElementTree as ET

from ai_resources import ROOT, local_path


FOOTER = re.compile(r'<footer\b[^>]*>.*?</footer>', re.S)
HTML_LANGUAGE = re.compile(r'<html\b[^>]*\blang="([^"]+)"')
HOME = {'uk': ROOT, 'pl': ROOT / 'pl', 'en': ROOT / 'en'}


def build():
    templates = {
        language: FOOTER.search((directory / 'index.html').read_text())[0]
        for language, directory in HOME.items()
    }
    sitemap = ET.parse(ROOT / 'sitemap.xml')
    pages = {local_path(element.text) for element in sitemap.findall('{*}url/{*}loc')}
    pages.update(directory / '404.html' for directory in HOME.values())
    updated = 0
    for path in sorted(pages):
        source = path.read_text()
        language = HTML_LANGUAGE.search(source)[1]
        result, count = FOOTER.subn(lambda _: templates[language], source)
        if count != 1:
            raise ValueError(f'Expected one footer in {path.relative_to(ROOT)}, found {count}')
        if result != source:
            path.write_text(result)
            updated += 1
    print(f'Footer synchronized across {len(pages)} pages; {updated} updated.')


if __name__ == '__main__':
    build()
