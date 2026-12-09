from html import escape

FIGURES = {
'uk':[
('Зростання річного обсягу токенів OpenRouter з 127 трильйонів до 3,13 квадрильйона','Попередній період: 127 трлн токенів; звітний період: 3 130 трлн. Джерело: OpenRouter, Figure II.1.'),
('Частка агентних API-ключів у трафіку OpenRouter за листопад 2026 року','Частка агентних ключів: 79% токенів, 54% витрат і 21% генерацій. Це окремі показники, які не підсумовуються. Джерело: OpenRouter, Figure III.3.'),
('Зниження ефективної ціни мільйона платних токенів на OpenRouter','0,88 долара на початку січня та 0,14 долара за тиждень 23 листопада 2026 року. Джерело: OpenRouter, Figure V.1.'),
('Частка вхідних токенів, прочитаних із кешу','Agentic API-ключі: 55% у грудні 2025 року та 91% у листопаді 2026 року. Human API-ключі: 20% та 27%. Human — класифікація ключів за поведінкою, а не підрахунок людей. Джерело: OpenRouter, Figure III.5.'),
('Маршрутизація запиту між моделями та контролем якості','Авторська концептуальна схема Raccoon SEO Studio: запит проходить через AI Router до відповідної моделі, контроль якості та результат; передбачені резервний маршрут і ліміти витрат.'),
('Зростання частки токенів моделей із відкритими вагами','31% на початку грудня 2025 року та 78% за тиждень 23 листопада 2026 року. Джерело: OpenRouter, Figure IV.1.'),
('Структуровані ресурси сайту для пошукових систем, AI-систем і бізнес-агентів','Авторська схема Raccoon SEO Studio: сайт надає семантичний HTML, JSON-LD, базу знань, Markdown і машиночитані файли. Схема не обіцяє індексацію або цитування.')],
'pl':[
('Wzrost rocznego wolumenu tokenów OpenRouter ze 127 bilionów do 3,13 biliarda','Poprzedni okres: 127 bln tokenów; okres raportu: 3130 bln. Źródło: OpenRouter, Figure II.1.'),
('Udział agentowych kluczy API w ruchu OpenRouter w listopadzie 2026 r.','Udział kluczy agentowych: 79% tokenów, 54% wydatków i 21% generacji. To odrębne wskaźniki i nie sumują się do całości. Źródło: OpenRouter, Figure III.3.'),
('Spadek efektywnej ceny miliona płatnych tokenów w OpenRouter','0,88 USD na początku stycznia i 0,14 USD w tygodniu 23 listopada 2026 r. Źródło: OpenRouter, Figure V.1.'),
('Udział tokenów wejściowych odczytanych z cache','Klucze agentowe: 55% w grudniu 2025 r. i 91% w listopadzie 2026 r. Klucze human: 20% i 27%. Human to klasyfikacja kluczy na podstawie zachowania, a nie liczba osób. Źródło: OpenRouter, Figure III.5.'),
('Routing zapytania między modelami i kontrolą jakości','Autorska koncepcja Raccoon SEO Studio: zapytanie trafia przez AI Router do odpowiedniego modelu, kontroli jakości i wyniku; schemat uwzględnia model zapasowy oraz limity kosztów.'),
('Wzrost udziału tokenów modeli z otwartymi wagami','31% na początku grudnia 2025 r. i 78% w tygodniu 23 listopada 2026 r. Źródło: OpenRouter, Figure IV.1.'),
('Ustrukturyzowane zasoby strony dla wyszukiwarek, systemów AI i agentów biznesowych','Autorski schemat Raccoon SEO Studio: witryna udostępnia semantyczny HTML, JSON-LD, bazę wiedzy, Markdown i pliki czytelne maszynowo. Diagram nie gwarantuje indeksowania ani cytowania.')],
'en':[
('OpenRouter annual token volume grew from 127 trillion to 3.13 quadrillion','Previous period: 127 trillion tokens; report period: 3,130 trillion. Source: OpenRouter, Figure II.1.'),
('Share of agentic API keys in OpenRouter traffic in November 2026','Agentic keys accounted for 79% of tokens, 54% of spend and 21% of generations. These are separate measures and do not sum to a whole. Source: OpenRouter, Figure III.3.'),
('Decline in the effective price per million paid tokens on OpenRouter','$0.88 in early January and $0.14 in the week of November 23, 2026. Source: OpenRouter, Figure V.1.'),
('Share of input tokens read from cache','Agentic API keys: 55% in December 2025 and 91% in November 2026. Human keys: 20% and 27%. Human is a behavior-based key classification, not a count of people. Source: OpenRouter, Figure III.5.'),
('Routing a request between models and quality control','Raccoon SEO Studio conceptual diagram: an AI Router sends a request to a suitable model, quality control and a result, with fallback routing and cost limits.'),
('Growth in the share of tokens handled by open-weight models','31% in early December 2025 and 78% in the week of November 23, 2026. Source: OpenRouter, Figure IV.1.'),
('Structured website resources for search engines, AI systems and business agents','Raccoon SEO Studio conceptual diagram: a website provides semantic HTML, JSON-LD, a knowledge base, Markdown and machine-readable files. It does not promise indexing or citations.')]
}
FILES=['growth','agentic-traffic','token-cost','cache','model-router','open-weight','ai-ready-web']
FAQ={
'uk':[('Що таке State of AI 2026?','Це дослідження OpenRouter щодо використання мовних моделей, агентних систем та економіки AI через власну API-платформу.'),('Чим AI-агент відрізняється від чат-бота?','Агент може виконувати багатокрокові завдання та використовувати зовнішні інструменти, тоді як традиційний чат-бот переважно генерує відповіді.'),('Чи став AI дешевшим у 2026 році?','На OpenRouter ефективна вартість платних токенів суттєво знизилася. Повна вартість автоматизації залежить від архітектури та обсягу роботи.'),('Що таке мультимодельна архітектура?','Це система, яка використовує різні AI-моделі залежно від типу завдання.'),('Чим RAG відрізняється від кешування?','RAG отримує релевантну інформацію із зовнішніх джерел, а кешування оптимізує повторну обробку контексту.'),('Чи замінять AI-агенти SEO?','Ні. Технічна доступність, якість контенту та достовірність інформації залишаються важливими.'),('Чи гарантує llms.txt видимість у ChatGPT?','Ні. Це допоміжний формат представлення інформації, а не гарантія цитування.'),('Як оцінити окупність AI-автоматизації?','Порівняти вартість успішно виконаних завдань, вивільнений час, витрати на розробку, підтримку та контроль якості.')],
'pl':[('Czym jest State of AI 2026?','To raport OpenRouter dotyczący wykorzystania modeli językowych, agentów AI i ekonomii sztucznej inteligencji na tej platformie.'),('Czym agent AI różni się od chatbota?','Agent może realizować wieloetapowe zadania i korzystać z narzędzi, podczas gdy chatbot przede wszystkim generuje odpowiedzi.'),('Czy AI stała się tańsza w 2026 roku?','Efektywne ceny płatnych tokenów na OpenRouter spadły. Całkowity koszt automatyzacji zależy od architektury i zakresu pracy.'),('Czym jest architektura wielomodelowa?','To system wykorzystujący różne modele AI zależnie od rodzaju zadania.'),('Czym RAG różni się od cache?','RAG pobiera informacje z zewnętrznych źródeł, a cache optymalizuje ponowne przetwarzanie kontekstu.'),('Czy agenci AI zastąpią SEO?','Nie. Dostępność techniczna, jakość treści i wiarygodność informacji pozostają istotne.'),('Czy llms.txt gwarantuje widoczność w ChatGPT?','Nie. Jest to pomocniczy format udostępniania informacji.'),('Jak obliczyć opłacalność automatyzacji AI?','Należy porównać koszt skutecznych zadań, odzyskany czas, koszty wdrożenia, utrzymania i kontroli jakości.')],
'en':[('What is State of AI 2026?','An OpenRouter report examining language model usage, AI agents and inference economics across its platform.'),('How does an AI agent differ from a chatbot?','An agent can execute multi-step tasks and use external tools, while a traditional chatbot primarily generates responses.'),('Did AI become cheaper in 2026?','Effective paid-token prices declined on OpenRouter. Total automation costs depend on workflow architecture and workload.'),('What is multi-model AI architecture?','A system that uses different AI models depending on task requirements.'),('How does RAG differ from caching?','RAG retrieves relevant external information, while caching optimizes repeated context processing.'),('Will AI agents replace SEO?','No. Technical accessibility, content quality and information reliability remain important.'),('Does llms.txt guarantee visibility in ChatGPT?','No. It is an optional information format, not a guarantee of citation.'),('How can businesses calculate AI automation ROI?','By comparing successful task costs, recovered time, implementation expenses, maintenance and quality-control costs.')]
}
CALC={
'uk':dict(title='Умовний калькулятор ефекту AI-автоматизації',labels=['Завдань на день','Ручна робота (хв/завдання)','Перевірка AI (хв/завдання)','Робочих днів на місяць','Вартість години (PLN)','Витрати AI на місяць (PLN)','Підтримка на місяць (PLN)','Вартість впровадження (PLN)'],outputs=['Вивільнений час','Еквівалент робочих днів','Вартість вивільненого часу','Розрахунковий місячний ефект','Умовний строк окупності'],note='Це умовна математична модель, а не прогноз прибутку. Фактичний ефект залежить від якості, впровадження, підтримки та використання вивільненого часу.',payback='місяців',zero='Не задано вартість впровадження.',nonpositive='Місячний ефект має бути позитивним.'),
'pl':dict(title='Orientacyjny kalkulator efektu automatyzacji AI',labels=['Zadań dziennie','Praca ręczna (min/zadanie)','Kontrola AI (min/zadanie)','Dni roboczych w miesiącu','Koszt godziny (PLN)','Miesięczny koszt AI (PLN)','Utrzymanie miesięczne (PLN)','Koszt wdrożenia (PLN)'],outputs=['Odzyskany czas','Równowartość dni roboczych','Wartość odzyskanego czasu','Szacowany efekt miesięczny','Orientacyjny czas zwrotu'],note='To warunkowy model matematyczny, a nie prognoza zysku. Rzeczywisty efekt zależy od jakości, wdrożenia, utrzymania i wykorzystania odzyskanego czasu.',payback='mies.',zero='Nie podano kosztu wdrożenia.',nonpositive='Miesięczny efekt musi być dodatni.'),
'en':dict(title='Illustrative AI automation impact calculator',labels=['Tasks per day','Manual time (min/task)','AI review (min/task)','Working days per month','Hourly rate (PLN)','Monthly AI cost (PLN)','Monthly maintenance (PLN)','Implementation cost (PLN)'],outputs=['Recovered time','Equivalent working days','Value of recovered time','Estimated monthly net value','Illustrative payback period'],note='This is an illustrative mathematical model, not a profit forecast. Actual impact depends on quality, implementation, maintenance and how recovered time is used.',payback='months',zero='Implementation cost not specified.',nonpositive='Monthly net value must be positive.')}
DEFAULTS=[30,10,2,22,50,100,0,0]; MIN=[5,2,0,1,30,0,0,0]; MAX=[100,30,15,31,200,1000,2000,30000]

def figure_html(lang, i):
 alt,caption=FIGURES[lang][i]; filename=FILES[i]
 conceptual=i in (4,6)
 label='Conceptual diagram' if lang=='en' else ('Schemat koncepcyjny' if lang=='pl' else 'Концептуальна схема')
 return f'<figure class="state-ai-figure"><img src="/images/blog/state-of-ai-2026-{filename}.svg" alt="{escape(alt,quote=True)}" width="800" height="420" loading="lazy" decoding="async"><figcaption>{"<span class=\"state-ai-source-kind\">"+label+". </span>" if conceptual else ""}{escape(caption)}</figcaption></figure>'

def calculator(lang):
 d=CALC[lang]; fields=[]
 for i,label in enumerate(d['labels']):
  fields.append(f'<label><span>{escape(label)}</span><input type="number" min="{MIN[i]}" max="{MAX[i]}" step="1" value="{DEFAULTS[i]}" data-state-ai-input="{i}"></label>')
 outputs=''.join(f'<div class="state-ai-result state-ai-result--{i}"><dt>{escape(label)}</dt><dd><span data-state-ai-result="{i}"></span>{f"<small data-state-ai-payback-note></small>" if i == 4 else ""}</dd></div>' for i,label in enumerate(d['outputs']))
 return f'<section class="state-ai-calculator" data-state-ai-calculator="{lang}" aria-labelledby="state-ai-calculator-title"><h3 id="state-ai-calculator-title">{escape(d["title"])}</h3><div class="state-ai-fields">{"".join(fields)}</div><dl class="state-ai-results" aria-live="polite">{outputs}</dl><p class="state-ai-note">{escape(d["note"])}</p></section>'

def enhance(body,lang):
 for i in range(7): body=body.replace(f'<p>[FIGURE-{i+1:02}]</p>',figure_html(lang,i))
 body=body.replace('<p>[CALCULATOR]</p>',calculator(lang))
 faq=FAQ[lang]; heading={'uk':'Поширені запитання','pl':'Najczęściej zadawane pytania','en':'Frequently asked questions'}[lang]
 section='<section class="state-ai-faq"><h2>'+heading+'</h2>'+''.join('<h3>'+escape(q)+'</h3><p>'+escape(a)+'</p>' for q,a in faq)+'</section>'
 return body+section

def faq_schema(lang,url):
 return {'@type':'FAQPage','@id':url+'#faq','mainEntity':[{'@type':'Question','name':q,'acceptedAnswer':{'@type':'Answer','text':a}} for q,a in FAQ[lang]]}

def script():
 return '''<script src="/script/state-ai-2026-calculator.js" defer></script>'''
