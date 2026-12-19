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


NEW_LABELS = {
    'uk': {'workflow': 'Схема workflow', 'time': 'Загальний час виконання', 'minutes': 'хвилин',
           'cost': 'Вартість успішного результату', 'uah': 'UAH', 'rework': 'Цикл повторної роботи',
           'fpy': 'First Pass Yield', 'accepted': 'прийнятих результатів', 'of': 'зі'},
    'pl': {'workflow': 'Schemat workflow', 'time': 'Łączny czas wykonania', 'minutes': 'minut',
           'cost': 'Koszt zaakceptowanego wyniku', 'uah': 'UAH', 'rework': 'Cykl ponownej pracy',
           'fpy': 'First Pass Yield', 'accepted': 'zaakceptowanych wyników', 'of': 'ze'},
    'en': {'workflow': 'Workflow', 'time': 'Total completion time', 'minutes': 'minutes',
           'cost': 'Cost per successful result', 'uah': 'UAH', 'rework': 'Rework cycle',
           'fpy': 'First Pass Yield', 'accepted': 'accepted results', 'of': 'of'},
}


def _figure(caption, steps):
    chain = '<ol>' + ''.join('<li>' + escape(step) + '</li>' for step in steps) + '</ol>'
    return '<figure class="blog-semantic-figure blog-semantic-workflow"><figcaption>' + escape(caption) + '</figcaption>' + chain + '</figure>'


def _metric(caption, labels, values, unit, displays=None):
    maximum = max(values)
    displays = displays or [str(value) for value in values]
    rows = ''.join(
        '<li><span>' + escape(label) + '</span><strong>' + escape(display) + '</strong>'
        '<span class="blog-metric-bar" role="img" aria-label="' + escape(label + ': ' + display + (' ' + unit if unit else ''), quote=True) + '"><span style="width:' + str(round(number / maximum * 100)) + '%"></span></span></li>'
        for label, display, number in zip(labels, displays, values))
    return '<figure class="blog-semantic-figure blog-metric-figure"><figcaption>' + escape(caption) + '</figcaption><ul>' + rows + '</ul></figure>'


def enhance(body, lang, article=None):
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
    article_id = article.get('id') if article else ''
    labels = NEW_LABELS[lang]
    if article_id == 'raccoon-ai-business-automation-examples':
        import re
        def workflow(match):
            steps = [part.strip().rstrip('.') for part in re.split(r'\s*→\s*', match.group(1)) if part.strip()]
            return _figure(labels['workflow'], steps)
        body = re.sub(r'<p><strong>(?:Схема workflow|Schemat workflow|Workflow):</strong></p>\s*<p>([^<]*(?:→[^<]*)+)</p>', workflow, body)
        roi = {
            'uk': ('Розрахунковий економічний ефект', ['Економія часу', 'Підтримка системи', 'Чистий ефект', 'Розробка'], ['10 500 грн/міс.', '2 000 грн/міс.', '8 500 грн/міс.', '25 500 грн'], [10500, 2000, 8500, 25500]),
            'pl': ('Szacowany efekt ekonomiczny', ['Oszczędność czasu', 'Utrzymanie systemu', 'Efekt netto', 'Opracowanie'], ['10 500 UAH/mies.', '2 000 UAH/mies.', '8 500 UAH/mies.', '25 500 UAH'], [10500, 2000, 8500, 25500]),
            'en': ('Illustrative economic effect', ['Time savings', 'System maintenance', 'Net effect', 'Development'], ['10,500 UAH/month', '2,000 UAH/month', '8,500 UAH/month', '25,500 UAH'], [10500, 2000, 8500, 25500]),
        }[lang]
        figure_html = _metric(roi[0], roi[1], roi[3], '', roi[2])
        body = body.replace('<h2>' + escape({'uk':'Скільки часу може економити автоматизація?','pl':'Ile czasu może oszczędzić automatyzacja?','en':'How Much Time Can Automation Save?'}[lang]) + '</h2>',
                            '<h2>' + escape({'uk':'Скільки часу може економити автоматизація?','pl':'Ile czasu może oszczędzić automatyzacja?','en':'How Much Time Can Automation Save?'}[lang]) + '</h2>' + figure_html)
    if article_id == 'raccoon-ai-productivity-paradox':
        body = body.replace('<h2>' + escape({'uk':'4. Як правильно вимірювати продуктивність AI','pl':'4. Jak prawidłowo mierzyć produktywność AI?','en':'4. How Should AI Productivity Be Measured?'}[lang]) + '</h2>',
            '<h2>' + escape({'uk':'4. Як правильно вимірювати продуктивність AI','pl':'4. Jak prawidłowo mierzyć produktywność AI?','en':'4. How Should AI Productivity Be Measured?'}[lang]) + '</h2>' +
            _metric(labels['time'], ['Manual' if lang == 'en' else ('Ручна робота' if lang == 'uk' else 'Praca ręczna'), 'Effective AI' if lang == 'en' else ('Ефективний AI' if lang == 'uk' else 'Efektywna AI'), 'Ineffective AI' if lang == 'en' else ('Неефективний AI' if lang == 'uk' else 'Nieefektywna AI')], [40, 20, 52], labels['minutes'], ['40', '20', '52']))
        body = body.replace('<h2>' + escape({'uk':'5. Вартість успішно виконаного завдання','pl':'5. Koszt skutecznie wykonanego zadania','en':'5. Cost per Successfully Completed Task'}[lang]) + '</h2>',
            '<h2>' + escape({'uk':'5. Вартість успішно виконаного завдання','pl':'5. Koszt skutecznie wykonanego zadania','en':'5. Cost per Successfully Completed Task'}[lang]) + '</h2>' +
            _metric(labels['cost'], ['System A', 'System B'], [62.5, 31.58], 'UAH', ['62,50 UAH', '31,58 UAH'] if lang != 'en' else ['62.50 UAH', '31.58 UAH']))
        body = body.replace('<h2>' + escape({'uk':'6. Чому бізнесу потрібен контроль першої спроби','pl':'6. Dlaczego warto mierzyć skuteczność pierwszej próby?','en':'6. Why First-Pass Success Matters'}[lang]) + '</h2>',
            '<h2>' + escape({'uk':'6. Чому бізнесу потрібен контроль першої спроби','pl':'6. Dlaczego warto mierzyć skuteczność pierwszej próby?','en':'6. Why First-Pass Success Matters'}[lang]) + '</h2>' +
            _metric(labels['fpy'] + ': 70 ' + labels['accepted'] + ' ' + labels['of'] + ' 100', ['Accepted', 'Other'] if lang == 'en' else (['Прийняті', 'Інші'] if lang == 'uk' else ['Zaakceptowane', 'Pozostałe']), [70, 30], '', ['70', '30']))
        body = body.replace('<h2>' + escape({'uk':'3. Прихована вартість повторних ітерацій','pl':'3. Ukryty koszt kolejnych iteracji','en':'3. The Hidden Cost of Repeated Iterations'}[lang]) + '</h2>',
            '<h2>' + escape({'uk':'3. Прихована вартість повторних ітерацій','pl':'3. Ukryty koszt kolejnych iteracji','en':'3. The Hidden Cost of Repeated Iterations'}[lang]) + '</h2>' +
            _figure(labels['rework'], ['Завдання','AI','Перевірка','Помилка','Виправлення','Повторна перевірка'] if lang == 'uk' else (['Zadanie','AI','Weryfikacja','Błąd','Poprawka','Ponowna weryfikacja'] if lang == 'pl' else ['Task','AI','Review','Error','Correction','Review again'])))
    return body.split('<h2>CTA</h2>', 1)[0]
