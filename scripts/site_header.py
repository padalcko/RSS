"""Render the existing localized homepage header on internal pages."""
import re
from urllib.parse import urlsplit

from services_data import HOME_PATHS

HEADER = re.compile(r'<header\b[^>]*>.*?</header>', re.S)
LANGUAGE_LINK = re.compile(r'href="[^"]+"( class="language-link" lang="(uk|pl|en)")')
NAV_LINK = re.compile(r'class="nav-link(?: active)?" href="([^"]+)"(?: aria-current="[^"]+")?')


def render_header(homepage, route, language_routes, section=None):
    header = HEADER.search(homepage)[0]
    header = header.replace('class="header"', 'class="header header--studio"', 1)

    def language(match):
        return f'href="{language_routes[match[2]]}"{match[1]}'

    def nav(match):
        href = match[1]
        if href != (section or route):
            return f'class="nav-link" href="{href}"'
        current = 'page' if href == route else 'true'
        return f'class="nav-link active" href="{href}" aria-current="{current}"'

    return NAV_LINK.sub(nav, LANGUAGE_LINK.sub(language, header))


def page_language_routes(page):
    return {link.attrs['hreflang'].split('-')[0]: urlsplit(link.attrs['href']).path
            for link in page.all('link') if link.attrs.get('hreflang')}


ERROR_ROUTES = {lang: home + '404.html' for lang, home in HOME_PATHS.items()}
