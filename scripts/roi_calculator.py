from html import escape
LABELS={
'uk':['Калькулятор окупності автоматизації','Завдання на місяць','Хвилин ручної роботи','Хвилин перевірки','Вартість години, UAH','Впровадження, UAH','Витрати на місяць, UAH','Реалізація економії, %','Зекономлений час','Валова користь','Реалізована користь','Чистий ефект / місяць','Окупність','Завдань для покриття витрат','Завдань для окупності за 12 місяців','Чистий результат за рік','ROI за 12 місяців','Сценарій A','Сценарій B'],
'pl':['Kalkulator zwrotu z automatyzacji','Zadań miesięcznie','Minut pracy ręcznej','Minut weryfikacji','Koszt godziny, UAH','Wdrożenie, UAH','Koszty miesięczne, UAH','Realizacja oszczędności, %','Zaoszczędzony czas','Korzyść brutto','Zrealizowana korzyść','Efekt netto / miesiąc','Okres zwrotu','Zadań na pokrycie kosztów','Zadań do zwrotu w 12 miesięcy','Wynik netto za rok','ROI za 12 miesięcy','Scenariusz A','Scenariusz B'],
'en':['Automation payback calculator','Tasks per month','Manual minutes','Review minutes','Hourly cost, UAH','Implementation, UAH','Monthly costs, UAH','Savings realization, %','Time saved','Gross benefit','Realized benefit','Net effect / month','Payback period','Tasks to cover costs','Tasks for 12-month payback','Net result for year','ROI over 12 months','Scenario A','Scenario B']}
KEYS=['tasks','manual','review','hourly','setup','monthly','realisation']
OUT=['hours','gross','realised','net','payback','breakEven','target12','yearNet','roi12']
def enhance(body,lang):
 labels=LABELS[lang]; fields=''.join(f'<label>{escape(label)}<input type="number" min="0" step="any" data-roi-input="{key}"></label>' for label,key in zip(labels[1:8],KEYS))
 outputs=''.join(f'<p>{escape(label)}: <output data-roi-output="{key}">—</output></p>' for label,key in zip(labels[8:17],OUT))
 buttons=f'<div class="roi-presets"><button type="button" data-roi-preset="A">{labels[17]}</button><button type="button" data-roi-preset="B">{labels[18]}</button></div>'
 widget=f'<section class="roi-calculator" data-roi-calculator lang="{lang}"><h3>{labels[0]}</h3><div class="roi-fields">{fields}</div>{buttons}<div class="roi-results">{outputs}</div><p role="status" data-roi-output="status" aria-live="polite"></p></section>'
 return body.replace('[ROI_CALCULATOR]',widget)
