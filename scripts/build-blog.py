#!/usr/bin/env python3
"""Build localized static blog pages, reusing the home page chrome.

Content and stable publication dates: scripts/content/blog/.
Add an entry to articles.json and localized Markdown (paragraphs, H2/H3) to publish.
Run after editing shared home page chrome. No runtime dependencies or CMS.
"""
from pathlib import Path
from gtm import inject_gtm
from site_header import render_header
from blog_hero import render as render_blog_hero
from blog_authors import (name as author_name, schema as author_schema,
                          component as author_component, reference as author_reference,
                          author as author_data, update_page as update_author_page)
from html import escape as e
import json, math, re

ROOT = Path(__file__).resolve().parents[1]
CONTENT = ROOT / 'scripts/content/blog'
BASE = 'https://raccoon-studio.com.ua'
ARTICLES = sorted(json.loads((CONTENT / 'articles.json').read_text()), key=lambda a: a['published'], reverse=True)
COPY = {
 'uk': dict(name='Блог SEO-Єнота', subtitle='SEO, AI, розробка сайтів та автоматизація. Пишемо про те, що перевіряємо на практиці.', categories=['Усі статті','SEO','Штучний інтелект','Автоматизація','Розробка сайтів','Кейси'], search='Пошук статей...', empty='Статей не знайдено. Спробуйте інший запит або категорію.', home='Головна', crumbs='Навігаційний шлях', read='Читати статтю', minutes='хв читання', cta='Плануєте запуск нового сайту або хочете зрозуміти, чому чинний сайт не отримує трафіку? Raccoon SEO Studio допомагає з технічним SEO, розробкою та оптимізацією сайтів.', button='Обговорити проєкт', services='Послуги студії', image='Ілюстрація запуску сайту: структура сторінки, аналітика та перевірка індексації', mascot='Фірмовий єнот Raccoon SEO Studio в технологічній композиції', pagination='Сторінки блогу', previous='Попередня', next='Наступна', results='Знайдено статей', related='Пов’язані статті'),
 'pl': dict(name='Blog SEO Szopa', subtitle='SEO, AI, tworzenie stron i automatyzacja. Piszemy o tym, co sprawdzamy w praktyce.', categories=['Wszystkie artykuły','SEO','Sztuczna inteligencja','Automatyzacja','Tworzenie stron','Realizacje'], search='Szukaj artykułów...', empty='Nie znaleziono artykułów. Spróbuj innego zapytania lub kategorii.', home='Strona główna', crumbs='Ścieżka nawigacji', read='Czytaj artykuł', minutes='min czytania', cta='Planujesz uruchomienie nowej strony lub chcesz sprawdzić, dlaczego obecna witryna nie zdobywa ruchu? Raccoon SEO Studio zajmuje się technicznym SEO, tworzeniem i optymalizacją stron internetowych.', button='Porozmawiajmy o projekcie', services='Usługi studia', image='Ilustracja uruchomienia strony: struktura strony, analityka i kontrola indeksowania', mascot='Firmowy szop Raccoon SEO Studio w technologicznej kompozycji', pagination='Strony bloga', previous='Poprzednia', next='Następna', results='Znalezione artykuły', related='Powiązane artykuły'),
 'en': dict(name="SEO Raccoon's Blog", subtitle='SEO, AI, web development and automation. We write about what we actually test.', categories=['All articles','SEO','Artificial Intelligence','Automation','Web Development','Case Studies'], search='Search articles...', empty='No articles found. Try another search or category.', home='Home', crumbs='Breadcrumbs', read='Read article', minutes='min read', cta='Planning a new website or trying to understand why your existing site gets little organic traffic? Raccoon SEO Studio works with technical SEO, web development and website optimization.', button='Discuss Your Project', services='Studio services', image='Website launch illustration: page structure, analytics and indexing checks', mascot='The Raccoon SEO Studio brand raccoon in a technology composition', pagination='Blog pages', previous='Previous', next='Next', results='Articles found', related='Related articles')
}
KEYS = ['all','seo','ai','automation','development','cases']

def categories(article): return article.get('categories', [article['category']])
def category_label(article,lang): return article['translations'][lang].get('categoryLabel') or ' · '.join(COPY[lang]['categories'][KEYS.index(key)] for key in categories(article))

def table_html(block):
 rows=[[cell.strip() for cell in line.strip().strip('|').split('|')] for line in block.splitlines()]
 assert len(rows)>2 and all(len(row)==len(rows[0]) for row in rows) and all(re.fullmatch(r':?-+:?',cell) for cell in rows[1])
 head=''.join(f'<th scope="col">{e(cell)}</th>' for cell in rows[0])
 body=''.join('<tr>'+''.join(f'<td>{e(cell)}</td>' for cell in row)+'</tr>' for row in rows[2:])
 return f'<figure class="blog-table-scroll"><table><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></figure>'

def home(lang): return '/' if lang == 'uk' else f'/{lang}/'
def route(lang, article=None): return home(lang)+'blog/'+(article['translations'][lang]['slug']+'/' if article else '')
def language_tag(lang,article=None): return (article or {}).get('hreflang',{}).get(lang,lang)
def source(article,lang): return (CONTENT/article['translations'][lang]['source']).read_text().strip()
def words(article,lang): return len(re.findall(r"[^\W_]+(?:[’'’-][^\W_]+)*", source(article,lang)))
def link_first_plain_text(html,label,href):
 parts=re.split(r'(<a\b[^>]*>.*?</a>)',html,flags=re.S)
 for i in range(0,len(parts),2):
  if label in parts[i]:
   parts[i]=parts[i].replace(label,f'<a href="{e(href,quote=True)}">{label}</a>',1)
   break
 return ''.join(parts)
def minutes(article,lang): return max(1,math.ceil(words(article,lang)/200))
def date_label(date,lang):
 y,m,d=date.split('-')
 return f'{d}.{m}.{y}' if lang != 'en' else f'{d}/{m}/{y}'

def breadcrumbs(lang,article=None):
 c=COPY[lang]; items=[(c['home'],home(lang)),(c['name'],route(lang))]
 if article: items.append((article['translations'][lang]['title'],route(lang,article)))
 html='<nav class="blog-breadcrumbs" aria-label="'+c['crumbs']+'"><ol>'
 html+=''.join('<li>'+ (f'<a href="{url}">{e(name)}</a>' if i<len(items)-1 else f'<span aria-current="page">{e(name)}</span>')+'</li>' for i,(name,url) in enumerate(items))+'</ol></nav>'
 schema={'@type':'BreadcrumbList','itemListElement':[{'@type':'ListItem','position':i+1,'name':name,'item':BASE+url} for i,(name,url) in enumerate(items)]}
 return html,schema

def localized_visual(article, lang):
 return {**article, **{k: v for k, v in article["translations"][lang].items() if k in ("image", "socialImage")}}

def card(article,lang,link_title=None):
 article=localized_visual(article,lang)
 t=article['translations'][lang]; c={**COPY[lang], 'author':author_name(article,lang)}
 excerpt=t.get('excerpt',t['description'])
 author=f"<span>{c['author']}</span>"
 html=f'''<li class="blog-card" data-category="{' '.join(categories(article))}" data-search="{e(t['title']+' '+excerpt,quote=True)}"><a href="{route(lang,article)}"><img src="{article['image']}" alt="{e(t.get('imageAlt',c['image']))}" width="{article.get('imageWidth',1200)}" height="{article.get('imageHeight',675)}" loading="lazy" decoding="async"><div class="blog-card-copy"><span class="blog-category">{category_label(article,lang)}</span><h2>{e(link_title or t['title'])}</h2><p>{e(excerpt)}</p><p class="blog-meta">{author}<time datetime="{article['published']}">{date_label(article['published'],lang)}</time><span>{minutes(article,lang)} {c['minutes']}</span></p><span class="blog-read">{c['read']} <span aria-hidden="true">↗</span></span></div></a></li>'''

 return re.sub(r'<img[^>]*>', '', html, count=1) if not article['image'] else html

def listing(lang):
 c=COPY[lang]; bc,_=breadcrumbs(lang)
 filters=''.join(f'<button type="button" data-category="{key}" aria-pressed="{str(i==0).lower()}">{e(label)}</button>' for i,(key,label) in enumerate(zip(KEYS,c['categories'])))
 return f'''{render_blog_hero(lang,c,bc)}
<section class="section blog-listing"><div class="container" data-blog><div class="blog-tools" hidden><label class="blog-search"><span>{c['search']}</span><input type="search" placeholder="{c['search']}" aria-controls="blog-results" autocomplete="off"></label><div class="blog-filters" role="group" aria-label="{e(c['categories'][0])}">{filters}</div></div><p class="blog-count" aria-live="polite" data-label="{c['results']}"></p><ul id="blog-results" class="blog-grid">{''.join(card(a,lang) for a in ARTICLES if lang in a['translations'])}</ul><p class="blog-empty" hidden>{c['empty']}</p><nav class="blog-pagination" aria-label="{c['pagination']}" hidden><button type="button" data-page="previous">{c['previous']}</button><span aria-live="polite"></span><button type="button" data-page="next">{c['next']}</button></nav></div></section>'''

def article_body(article,lang):
 article=localized_visual(article,lang)
 t=article['translations'][lang]; c={**COPY[lang], 'author':author_name(article,lang)}; bc,_=breadcrumbs(lang,article)
 blocks=source(article,lang).split('\n\n')
 intro=blocks.pop(0)
 if article.get('sourceIncludesH1') and intro.startswith('# '):
  if not blocks:
   raise ValueError(f"Article {article['id']} has a source H1 but no following introduction")
  intro=blocks.pop(0)
 intro=re.sub(r"^#\s+", "", intro)
 signature=None
 if article.get('signatureAsAuthorBox'):
  if article.get('semanticGuide'):
   signature=[blocks[-2].removeprefix('**').removesuffix('**'), blocks[-1].strip('*')]
   assert signature[0]==c['author'], (article['id'],lang,signature)
   blocks=blocks[:-2]
  else:
   signature=blocks[-3:]
   assert signature==[c['author'],'Raccoon SEO Studio','Wrocław, 2026'], (article['id'],lang,signature)
   blocks=blocks[:-3]
 body='\n'.join(table_html(b) if article.get('tables') and b.startswith('| ') else f'<h3>{e(b[4:])}</h3>' if b.startswith('### ') else f'<h2>{e(b[3:])}</h2>' if b.startswith('## ') else f'<p>{e(b)}</p>' for b in blocks)
 if article.get('decisionMap'):
  labels=article['decisionMap'][lang]
  decision_map=(f'<figure class="blog-decision-map"><figcaption>{e(labels["caption"])}</figcaption>'
   f'<ol><li>{e(labels["start"])}<ul><li>{e(labels["noProcess"])}'
   f'<ul><li>{e(labels["human"])}. {e(labels["control"])}</li></ul></li>'
   f'<li>{e(labels["fixedPath"])}<ul><li>{e(labels["yes"])} — {e(labels["interpretation"])}'
   f'<ul><li>{e(labels["no"])} — {e(labels["workflow"])}</li>'
   f'<li>{e(labels["yes"])} — {e(labels["llm"])}</li></ul></li>'
   f'<li>{e(labels["no"])} — {e(labels["agentCriterion"])}'
   f'<ul><li>{e(labels["yes"])} — {e(labels["agent"])}</li>'
   f'<li>{e(labels["no"])} — {e(labels["human"])}. {e(labels["control"])}</li></ul></li></ul></li></ul></li></ol></figure>')
  body=body.replace('<p>[DECISION_MAP]</p>',decision_map)
 if article.get('sources'):
  body=body.replace('<p>[SOURCES]</p>','')
 if article.get('knowledgeBase'):
  from knowledge_base_article import render
  body=render('\n\n'.join(blocks),t['knowledgeFigures'],table_html)
 if article.get('inlineFigures'):
  figures={'N8N_WORKFLOW':('n8n-email-assistant-workflow.webp',2172,724,'blog-figure'), 'TELEGRAM_REPORT':('ai-email-assistant-telegram-report.webp',1192,1320,'blog-figure blog-figure--telegram')}
  def figure(m):
   filename,width,height,cls=figures[m[1]]
   return f'<figure class="{cls}"><img src="/images/blog/{filename}" alt="{m[2]}" width="{width}" height="{height}" loading="lazy" decoding="async"><figcaption>{m[3]}</figcaption></figure>'
  body=re.sub(r'<p>\[INSERT_IMAGE_(N8N_WORKFLOW|TELEGRAM_REPORT)\]</p>\n<p>Alt: (.*?)</p>\n<p>Figcaption: (.*?)</p>',figure,body)
 related=[a for a in ARTICLES if a['id']!=article['id'] and lang in a['translations'] and (a['id'] in article['relatedIds'] if 'relatedIds' in article else a['category']==article['category'])][:3]
 if article.get('semanticGuide'):
  by_id={a['id']:a for a in ARTICLES}
  related=[by_id[key] for key in article['relatedIds']]
 if article.get('orderedLists'):
  body=re.sub(r'<p>(1\. .*?)</p>', lambda m: '<ol>'+''.join('<li>'+re.sub(r'^\d+\. ', '', line)+'</li>' for line in m[1].splitlines())+'</ol>', body, flags=re.S)
 if article.get('unorderedLists'):
  body=re.sub(r'<p>(- .*?)</p>', lambda m: '<ul>'+''.join('<li>'+line[2:]+'</li>' for line in m[1].splitlines())+'</ul>', body, flags=re.S)
 if article.get('commerceInsights'):
  insights=t['commerceInsights']
  def metrics(title,values):
   return '<aside class="blog-insight" aria-label="'+e(title)+'"><dl>'+''.join('<dt>'+e(label)+'</dt><dd>'+e(value)+'</dd>' for value,label in values)+'</dl></aside>'
  sales=metrics(insights['salesTitle'],insights['sales'])
  trust=metrics(insights['trustTitle'],insights['trust'])
  steps='<aside class="blog-insight blog-insight--steps" aria-label="'+e(insights['stepsTitle'])+'">'+''.join('<span>'+e(step)+'</span>' for step in insights['steps'])+'</aside>'
  for heading,visual in zip(insights['headings'],(sales,steps,trust)):
   marker='<h2>'+e(heading)+'</h2>'
   assert marker in body, (article['id'],lang,heading)
   body=body.replace(marker,marker+visual,1)
 if t.get('audio'):
  audio=t['audio']
  player=f'''<aside class="blog-audio" aria-labelledby="audio-heading"><h2 id="audio-heading">{e(audio['heading'])}</h2><p>{e(audio['name'])}</p><p>{e(audio['caption'])}</p><audio controls preload="metadata" aria-label="{e(audio['name'])}"><source src="{audio['src']}" type="audio/mp4">{e(audio['fallback'])}</audio></aside>'''
  body=body.replace('<h2>',player+'<h2>',1)
 if article.get('inlineCode'): body=re.sub(r'`([^`]+)`',r'<code>\1</code>',body)
 if article.get('inlineStrong'): body=re.sub(r'\*\*(.+?)\*\*',r'<strong>\1</strong>',body)
 if article.get('inlineEmphasis'): body=re.sub(r'\*(.+?)\*',r'<em>\1</em>',body)
 if article.get('automationDiagrams'):
  from automation_article_diagrams import enhance
  body=enhance(body,lang,article)
 intro_html=e(intro)
 linked_targets=set()
 for link in t.get('inlineLinks',[]):
  target=(link['text'],link['href'])
  if target in linked_targets:
   continue
  linked_targets.add(target)
  label=e(link['text'])
  updated=link_first_plain_text(body,label,link['href'])
  if updated!=body:
   body=updated
  else:
   updated_intro=link_first_plain_text(intro_html,label,link['href'])
   if updated_intro!=intro_html:
    intro_html=updated_intro
   else:
    # Stale link labels must not block a full publication build or force edits
    # to supplied article copy. Only render links whose localized text exists.
    continue
 if article.get('semanticGuide'):
  from semantic_blog import enhance_body
  path=article['downloadPath']
  body=enhance_body(body,t['guide'],path,(ROOT/path.lstrip('/')).stat().st_size)
 if article.get('webDesignAI'):
  from web_design_ai_article import enhance
  body=enhance(body,lang)
 if article.get('returnHtml'):
  from return_html_article import enhance
  body=enhance(body,lang,article)
 if article.get('gscReport'):
  from gsc_ai_report import enhance
  body=enhance(body,t['gsc'])
 if article.get('ga4Reconciliation'):
  from ga4_reconciliation_article import enhance
  body=enhance(body,lang,t)
 if article.get('stateAi2026'):
  from state_ai_2026 import enhance
  body=enhance(body,lang)
 if article.get('roiCalculator'):
  from roi_calculator import enhance
  body=enhance(body,lang)
 cta_button=(f"<a class=\"nav-cta\" style=\"color: var(--white)\" href=\"{home(lang)}#contacts\">{e(t.get('button',c['button']))}</a>" if article.get('contactLink') else f"<button type=\"button\" class=\"nav-cta js-open-modal\">{e(t.get('button',c['button']))}</button>")
 cta_heading=f"<h2>{e(t['ctaTitle'])}</h2>" if t.get('ctaTitle') else ''
 cta_html=f'<aside class="blog-cta">{cta_heading}<p>{e(t.get("cta",c["cta"]))}</p><div>{cta_button}<a href="{e(t.get("serviceHref",home(lang)+"#services"),quote=True)}">{e(t.get("serviceLinkLabel",c["services"]))}</a></div></aside>' if article.get('showCta',True) else ''
 related_html=f'<section class="blog-related"><h2>{c["related"]}</h2><ul class="blog-grid">'+''.join(card(a,lang,t.get('relatedTitles',{}).get(a['id'])) for a in related)+'</ul></section>' if related else ''
 if t.get('serviceLinkText'):
  text=e(t['serviceLinkText'])
  body=body.replace(text, f'<a href="{home(lang)}#services">{text}</a>', 1)
 sources_html=('<section class="blog-prose blog-sources"><h2>'+e(t['sourcesHeading'])+'</h2><ul>'+''.join(f'<li><a href="{e(url,quote=True)}">{e(label)}</a></li>' for url,label in zip(article['sources'],t['sourceLabels']))+'</ul></section>') if article.get('sources') else ''
 author_html=author_component(article,lang)
 html=f'''<div class="container blog-article-container">{bc}<article><header class="blog-article-heading"><p class="blog-category">{category_label(article,lang)}</p><h1>{e(t['title'])}</h1><p class="blog-intro" data-article-intro>{intro_html}</p><div class="blog-meta"><span>{c['author']}</span><time datetime="{article['published']}">{date_label(article['published'],lang)}</time><span>{minutes(article,lang)} {c['minutes']}</span></div></header><img class="blog-article-image" src="{article['image']}" alt="{e(t.get('imageAlt',c['image']))}" width="{article.get('imageWidth',1200)}" height="{article.get('imageHeight',675)}" fetchpriority="high" decoding="async"><div class="blog-prose" data-article-body>{body}</div>{sources_html}{author_html}</article>{cta_html}{related_html}</div>'''

 if article.get('knowledgeBase'): html=html.replace('class="blog-prose" data-article-body','class="blog-prose blog-knowledge-base" data-article-body')
 return re.sub(r'<img class="blog-article-image"[^>]*>', '', html) if not article['image'] else html

def semantic_html(html):
 """Normalize publication semantics without rewriting existing content or chrome."""
 def publication(m):
  card=m[0]
  if '<article>' not in card:
   card=re.sub(r'(<li\b[^>]*>)',r'\1<article>',card,count=1)
   card=card.replace('</li>','</article></li>')
  return card
 html=re.sub(r'<li\s+class="blog-card".*?</li>',publication,html,flags=re.S)
 def related(m):
  return re.sub(r'(<article>.*?</article>)',lambda card:card[0].replace('<h2>','<h3>').replace('</h2>','</h3>'),m[0],flags=re.S)
 html=re.sub(r'<section class="blog-related">.*?</section>',related,html,flags=re.S)
 html=re.sub(r'(<nav class="blog-pagination"[^>]*>.*?)<span aria-live="polite">',r'\1<span aria-live="polite" aria-current="page">',html,flags=re.S)
 return html

def build_page(lang,article=None):
 c=COPY[lang]; url=BASE+route(lang,article); t=article['translations'][lang] if article else None
 title=t.get('seoTitle',t['title']) if t else c['name']+' | Raccoon SEO Studio'
 description=t['description'] if t else c['subtitle']
 visual=article or next(a for a in ARTICLES if a['id']=='website-launch')
 visual=localized_visual(visual,lang)
 social=BASE+visual['socialImage'] if visual['socialImage'] else ''
 image_alt=visual['translations'][lang].get('imageAlt',c['image'])
 original=(ROOT/(home(lang).strip('/')+'/' if lang!='uk' else '')/'index.html').read_text()
 language_routes={target: route(target, article) for target in COPY}
 header=render_header(original, route(lang,article), language_routes, route(lang))
 footer=re.search(r'<footer\b.*?</footer>',original,re.S)[0].replace('href="#',f'href="{home(lang)}#')
 modal=original[original.index('  <div class="js-backdrop'):original.index('  <!-- JS -->')]
 skip=re.search(r'<a[^>]*class="skip-link".*?</a>',original,re.S)[0]
 # Keep existing font, CSS, favicon and manifest declarations from the source page.
 common='\n'.join(re.findall(r'<link\b(?=[^>]*(?:rel="(?:stylesheet|preconnect|icon|shortcut icon|apple-touch-icon|manifest)"))[^>]*>',original,re.S))
 publisher={'@type':'Organization','@id':BASE+'/#organization','name':'Raccoon SEO Studio','url':BASE+'/','logo':{'@type':'ImageObject','url':BASE+'/images/brand/raccoon-trishula-512.png','width':512,'height':512}}
 if article and author_data(article)['type']=='Organization': publisher.update(author_schema(article,lang,BASE))
 _,bc=breadcrumbs(lang,article)
 author=(author_schema(article,lang,BASE) if author_data(article)['type']=='Person' else author_reference(article,BASE)) if article else None
 schema={'@type':'BlogPosting' if article else 'Blog','@id':url+'#'+('article' if article else 'blog'),'url':url,'name':title,'description':description,'inLanguage':lang,'publisher':{'@id':BASE+'/#organization'}}
 if article: schema.update(headline=t['title'],author=author,datePublished=article['published'],dateModified=article['modified'],image=social,wordCount=words(article,lang),articleSection=[c['categories'][KEYS.index(key)] for key in categories(article)] if article.get('categories') else c['categories'][KEYS.index(article['category'])],mainEntityOfPage={'@type':'WebPage','@id':url},isPartOf={'@type':'Blog','@id':BASE+route(lang)+'#blog','name':c['name']})
 else: schema['blogPost']=[{'@type':'BlogPosting','headline':a['translations'][lang]['title'],'url':BASE+route(lang,a),'author':author_reference(a,BASE),'datePublished':a['published'],'dateModified':a['modified'],**({'image':BASE+localized_visual(a,lang)['socialImage']} if localized_visual(a,lang)['socialImage'] else {})} for a in ARTICLES if lang in a['translations']]
 if article and t.get('keywords'): schema['keywords']=t['keywords']
 if article and article.get('semanticEntities'):
  schema['about']=[{'@type':'Thing','name':name} for name in article['semanticEntities']['about']]
  schema['mentions']=[{'@type':'Thing','name':name} for name in article['semanticEntities']['mentions']]
 if article and article.get('webDesignAI'):
  schema['about']=[{'@type':'Thing','name':name} for name in article['about']]
  schema['mentions']=[{'@type':'Organization' if name in ('Laser Tech Service','VELORA Studio') else 'Thing','name':name} for name in article['mentions']]
 if article and article.get('sources'): schema['citation']=article['sources']
 if article and not social: schema.pop('image',None)
 if article and t.get('audio'):
  audio=t['audio']
  schema['associatedMedia']={'@type':'AudioObject','name':audio['name'],'description':audio['description'],'encodingFormat':'audio/mp4','inLanguage':lang,'contentUrl':BASE+audio['src'],**({'duration':audio['duration']} if audio.get('duration') else {})}
 graph=[publisher,bc,schema]
 if not article:
  authors={a['authorId']:a for a in ARTICLES if lang in a['translations'] and author_data(a)['type']=='Person'}
  graph.extend(author_schema(a,lang,BASE) for a in authors.values())
 if article and article.get('semanticGuide'):
  from semantic_blog import guide_schema
  extra=guide_schema(source(article,lang),t['guide'],url,BASE,article['downloadPath'])
  schema['mentions']={'@id':extra[1]['@id']}
  graph.extend(extra)
 if article and article.get('faqSchema'):
  if article.get('genericFaqSchema'):
   faq_source=source(article,lang)
   faq_section=re.search(r'^## FAQ\s*\n(.*?)(?=^## |\Z)',faq_source,re.S|re.M)
   questions=[]
   if faq_section:
    entries=re.split(r'(?=^### )',faq_section[1],flags=re.M)
    for entry in entries:
     match=re.match(r'^### (.+?)\n\n(.+?)(?=\n\n### |\Z)',entry,re.S)
     if match:
      questions.append({'@type':'Question','name':match[1].strip(),'acceptedAnswer':{'@type':'Answer','text':re.sub(r'\s+',' ',match[2]).strip()}})
   graph.append({'@type':'FAQPage','mainEntity':questions})
  elif article.get('stateAi2026'):
   from state_ai_2026 import faq_schema
   graph.append(faq_schema(lang,url))
  elif article.get('gscReport'):
   from gsc_ai_report import faq_schema
   graph.append(faq_schema(source(article,lang),url))
  elif article.get('ga4Reconciliation'):
   from ga4_reconciliation_article import faq_schema
   graph.append(faq_schema(source(article,lang),url))
  elif article.get('knowledgeBase'):
   from knowledge_base_article import faq_schema
   graph.append(faq_schema(source(article,lang),url))
  elif article.get('returnHtml'):
   from return_html_article import faq_schema
   graph.append(faq_schema(lang,url,article))
  else:
   from web_design_ai_article import schema as faq_schema
   graph.append(faq_schema(lang,url))
 if article and article.get('returnHtml'):
  from return_html_article import structured_data
  schema.update(structured_data(lang,article))
 x_default=article.get('xDefaultLang','uk') if article else 'uk'
 alternates='\n'.join(f'<link rel="alternate" hreflang="{language_tag(l,article)}" href="{BASE+route(l,article)}">' for l in COPY)+f'\n<link rel="alternate" hreflang="x-default" href="{BASE+route(x_default,article)}">'
 locale={'uk':'uk_UA','pl':'pl_PL','en':'en_GB'}
 og_locales='\n'.join(f'<meta property="og:locale:alternate" content="{value}">' for l,value in locale.items() if l!=lang)
 html=f'''<!DOCTYPE html>
<html lang="{lang}"><head>
<meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title><meta name="description" content="{e(description,quote=True)}">
<meta name="author" content="{e(author_name(article or {'authorId':'raccoon-seo-studio'},lang),quote=True)}"><meta name="robots" content="index, follow">
<link rel="canonical" href="{url}">{alternates}
<meta property="og:type" content="{'article' if article else 'website'}"><meta property="og:site_name" content="Raccoon SEO Studio"><meta property="og:locale" content="{locale[lang]}">{og_locales}
<meta property="og:title" content="{e(title,quote=True)}"><meta property="og:description" content="{e(description,quote=True)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{social}"><meta property="og:image:width" content="{visual.get('imageWidth',1200)}"><meta property="og:image:height" content="{visual.get('imageHeight',675)}"><meta property="og:image:alt" content="{e(image_alt)}">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{e(title,quote=True)}"><meta name="twitter:description" content="{e(description,quote=True)}"><meta name="twitter:image" content="{social}"><meta name="twitter:image:alt" content="{e(image_alt)}">
{common}
<link rel="stylesheet" href="/styles/blog.css"><meta name="theme-color" content="#4D5AE5">
{'<link rel="stylesheet" href="/styles/gsc-ai-report.css">' if article and article.get('gscReport') else ''}
<script type="application/ld+json">{json.dumps({'@context':'https://schema.org','@graph':graph},ensure_ascii=False)}</script>
</head><body class="studio-v5 blog-page">
{skip}
{header}
<main id="main-content" tabindex="-1">{article_body(article,lang) if article else listing(lang)}</main>
{footer}
{modal}
<script src="/script/script.js" defer></script>
{'<script src="/script/state-ai-2026-calculator.js" defer></script>' if article and article.get('stateAi2026') else ''}{'<script src="/assets/js/raccoon-roi-calculator.js" defer></script>' if article and article.get('roiCalculator') else ''}
{'' if article else '<script src="/script/blog.js" defer></script>'}
</body></html>
'''
 if not social:
  html=re.sub(r'<meta (?:property="og:image[^"]*"|name="twitter:image[^"]*")[^>]*>', '', html)
  html=html.replace('content="summary_large_image"', 'content="summary"')
 out=ROOT/route(lang,article).strip('/')/'index.html'; out.parent.mkdir(parents=True,exist_ok=True); out.write_text(inject_gtm(semantic_html(html)))


def build():
 import sys
 if '--authors-only' in sys.argv:
  for lang in COPY:
   for article in [None]+ARTICLES:
    path=ROOT/route(lang,article).strip('/')/'index.html'
    path.write_text(update_author_page(path.read_text(),lang,BASE,article,ARTICLES))
  print('Updated centralized authors on',sum(len(a['translations']) for a in ARTICLES),'article pages and 3 blog indexes.')
  return
 if '--semantics' in sys.argv:
  for lang in COPY:
   for path in (ROOT/route(lang).strip('/')).rglob('*.html'):
    path.write_text(semantic_html(path.read_text()))
  print('Updated blog semantics from the shared generator; content and chrome retained.')
  return
 # Every regular build is a complete catalog sync. A positional article ID used
 # to take a partial update path, which could leave one localized index stale.
 required_languages=set(COPY)
 ids=[article['id'] for article in ARTICLES]
 if len(ids)!=len(set(ids)):
  raise ValueError('Duplicate blog article IDs in articles.json')
 for article in ARTICLES:
  missing=required_languages-set(article.get('translations',{}))
  if missing:
   raise ValueError(f"Article {article['id']} is missing translations: {', '.join(sorted(missing))}")
  for lang in COPY:
   if not article['translations'][lang].get('slug'):
    raise ValueError(f"Article {article['id']} is missing the {lang} slug")
 slugs=[(lang,article['translations'][lang]['slug']) for article in ARTICLES for lang in COPY]
 if len(slugs)!=len(set(slugs)):
  raise ValueError('Duplicate localized blog slugs in articles.json')
 for lang in COPY:
  build_page(lang)
  for article in ARTICLES:
   build_page(lang,article)
 # Preserve existing sitemap bytes outside this generated block.
 path=ROOT/'sitemap.xml'; sitemap=path.read_text()
 sitemap=re.sub(r'\s*<!-- BLOG START -->.*?<!-- BLOG END -->','',sitemap,flags=re.S)
 entries=[]
 for article in [None]+ARTICLES:
  for lang in COPY:
   links=''.join(f'<xhtml:link rel="alternate" hreflang="{language_tag(l,article)}" href="{BASE+route(l,article)}" />' for l in COPY)
   links+=f'<xhtml:link rel="alternate" hreflang="x-default" href="{BASE+route(article.get("xDefaultLang","uk") if article else "uk",article)}" />'
   entries.append(f'  <url><loc>{BASE+route(lang,article)}</loc>'+ (f'<lastmod>{article["modified"]}</lastmod>' if article else '')+links+'</url>')
 sitemap=sitemap.replace('</urlset>','  <!-- BLOG START -->\n'+'\n'.join(entries)+'\n  <!-- BLOG END -->\n</urlset>'); path.write_text(sitemap)
 print('Built 3 blog indexes with',len(ARTICLES),'articles each and',sum(len(a['translations']) for a in ARTICLES),'article pages.')

if __name__=='__main__':
 build()
 from ai_resources import build as build_ai
 build_ai()
