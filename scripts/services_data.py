"""Approved price lists and localized copy for the services pages."""
import json
from pathlib import Path

ROUTES = {'uk': '/services/', 'pl': '/pl/uslugi/', 'en': '/en/services/'}
HOME_PATHS = {'uk': '/', 'pl': '/pl/', 'en': '/en/'}
MARKETS = {'UAH': 'UA', 'PLN': 'PL', 'EUR': 'EU'}
DEFAULT_CURRENCIES = dict(zip(ROUTES, MARKETS))

DIRECTIONS = ('web-development', 'technical-seo', 'ai-automation', 'performance-support')


def display_price(amount, currency):
    if currency == 'EUR':
        return f'€{amount:,}'
    unit = 'грн' if currency == 'UAH' else 'zł'
    return f'{amount:,}'.replace(',', '\u00a0') + '\u00a0' + unit


def load_catalog():
    catalog = json.loads((Path(__file__).parent / 'content/services.json').read_text())
    for lang, copy in catalog['copy'].items():
        currency = DEFAULT_CURRENCIES[lang]
        prices = {
            item['id']: display_price(item['prices'][currency], currency).replace('\u00a0', ' ')
            for item in catalog['services']
        }
        copy['summary'] = [paragraph.format_map(prices) for paragraph in copy['summary']]
        copy['faq'] = [(question, answer.format_map(prices)) for question, answer in copy['faq']]
    return catalog


DATA = load_catalog()


def machine_entry(item):
    return {
        'id': item['id'],
        'category': item.get('category', 'packages'),
        'name': item['name'] if isinstance(item['name'], dict) else dict.fromkeys(ROUTES, item['name']),
        'pricing': {code: {'amount': price, 'type': 'starting-price'} for code, price in item['prices'].items()},
        'billing': item['billing'],
        'provider': 'Raccoon SEO Studio',
        'estimateOnly': True,
        **({'description': item['description']} if 'description' in item else {'features': item['features']}),
    }
