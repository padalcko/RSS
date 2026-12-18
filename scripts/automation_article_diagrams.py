"""Render the supplied automation-series schemes with existing semantic figure styles."""
from html import escape

LABELS = {
    'uk': {
        'cost': 'Оптимізація повної вартості автоматизації', 'task': 'Бізнес-завдання',
        'technology': 'Вибір відповідної технології', 'execution': 'Контрольоване виконання',
        'validate': 'Перевірка результату', 'total': 'Вимірювання загальних витрат',
        'accepted': 'Вартість прийнятого результату', 'invalid': 'Некоректний результат',
        'retry': 'Обмежений повтор або перевірка людиною', 'extra': 'Повторні спроби збільшують загальну вартість.',
        'life': 'Життєвий цикл перевірки результату агента', 'partial': 'Частковий результат: контрольований повтор або ручна перевірка',
        'failed': 'Помилка або обов’язкова перевірка не пройдена', 'optional': 'Погодження APPROVED потрібне лише там, де програмної перевірки недостатньо.',
        'independent': 'Незалежна перевірка результату агента', 'output': 'Результат AI-агента',
        'check': 'Незалежна перевірка', 'status': 'Бізнес-статус',
        'checks': ['Повнота', 'Актуальність', 'Структура', 'Походження', 'Якість']},
    'pl': {
        'cost': 'Optymalizacja pełnego kosztu automatyzacji', 'task': 'Zadanie biznesowe',
        'technology': 'Wybór odpowiedniej technologii', 'execution': 'Kontrolowane wykonanie',
        'validate': 'Weryfikacja wyniku', 'total': 'Pomiar kosztu całkowitego',
        'accepted': 'Koszt zaakceptowanego wyniku', 'invalid': 'Nieprawidłowy wynik',
        'retry': 'Ograniczona ponowna próba lub kontrola człowieka', 'extra': 'Ponowne próby zwiększają koszt całkowity.',
        'life': 'Cykl weryfikacji wyniku agenta', 'partial': 'Wynik częściowy: kontrolowana ponowna próba lub ręczna kontrola',
        'failed': 'Błąd lub niezaliczona obowiązkowa kontrola', 'optional': 'Akceptacja APPROVED jest potrzebna tylko wtedy, gdy walidacja programistyczna nie wystarcza.',
        'independent': 'Niezależna weryfikacja wyniku agenta', 'output': 'Wynik agenta AI',
        'check': 'Niezależna weryfikacja', 'status': 'Status biznesowy',
        'checks': ['Kompletność', 'Aktualność', 'Struktura', 'Pochodzenie', 'Jakość']},
    'en': {
        'cost': 'Optimising total automation cost', 'task': 'Business task',
        'technology': 'Select appropriate technology', 'execution': 'Controlled execution',
        'validate': 'Validate result', 'total': 'Measure total cost',
        'accepted': 'Cost per accepted result', 'invalid': 'Invalid result',
        'retry': 'Limited retry or human review', 'extra': 'Retries increase total cost.',
        'life': 'Agent result validation lifecycle', 'partial': 'Partial result: controlled retry or human review',
        'failed': 'Failure or required checks not passed', 'optional': 'APPROVED is optional when programmatic validation is sufficient.',
        'independent': 'Independent agent result validation', 'output': 'AI agent output',
        'check': 'Independent validation', 'status': 'Business status',
        'checks': ['Completeness', 'Freshness', 'Structure', 'Provenance', 'Quality']},
}


def figure(caption, steps, details):
    chain = '<ol>' + ''.join('<li>' + escape(step) + '</li>' for step in steps) + '</ol>'
    branches = '<ul class="blog-semantic-branches">' + ''.join(
        '<li class="blog-semantic-branch"><strong>' + escape(detail) + '</strong></li>' for detail in details) + '</ul>'
    return '<figure class="blog-semantic-figure blog-semantic-workflow"><figcaption>' + escape(caption) + '</figcaption>' + chain + branches + '</figure>'


def enhance(body, lang):
    d = LABELS[lang]
    cost = figure(d['cost'], [d[k] for k in ('task', 'technology', 'execution', 'validate', 'total', 'accepted')],
                  [d['validate'] + ' → ' + d['invalid'] + ' → ' + d['retry'] + ' → ' + d['validate'], d['extra']])
    lifecycle = figure(d['life'], ['STARTED', 'COMPLETED', 'VALIDATED', 'APPROVED'],
                       ['STARTED → PARTIAL → ' + d['partial'], 'STARTED → FAILED → ' + d['failed'],
                        'COMPLETED → FAILED → ' + d['failed'], d['optional']])
    independent = figure(d['independent'], [d['output'], d['check'], d['status']],
                         [d['check'] + ': ' + ', '.join(d['checks']), d['status'] + ': VALIDATED / PARTIAL / FAILED'])
    for key, rendered in (('cost-optimization', cost), ('agent-validation-lifecycle', lifecycle),
                          ('independent-validation', independent)):
        body = body.replace('<p>[SCHEME: ' + key + ']</p>', rendered)
    return body.split('<h2>CTA</h2>', 1)[0]
