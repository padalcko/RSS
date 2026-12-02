"""Render the diagrams and download for the localized semantic SEO guide."""
from html import escape
import re

SECTION_IDS = (
    'key-points', 'keywords', 'entities', 'taxonomy-and-ontology', 'search-intent',
    'topical-clusters', 'christmas-tree-strategy', 'silo', 'topical-authority',
    'geo-and-aeo', 'local-business', 'market-localization', 'content-briefs',
    'ai-agents', 'technical-seo', 'backlinks', 'measurement', 'getting-started',
    'conclusions', 'faq',
)
AGENT_NAME = 'Raccoon Semantic SEO Agent'
AGENT_VERSION = '1.0'


def figure(kind, caption, content):
    return (f'<figure class="blog-semantic-figure blog-semantic-{kind}">'
            f'<figcaption>{escape(caption)}</figcaption>{content}</figure>')


def items(labels):
    return ''.join(f'<li>{escape(label)}</li>' for label in labels)


def graph(caption, *labels):
    # The six outer cells connect to the center on wide screens.
    endpoints = [(50, 16), (83, 16), (83, 50), (50, 84), (16, 84), (16, 50)]
    lines = ''.join(f'<line x1="50" y1="50" x2="{x}" y2="{y}"/>' for x, y in endpoints)
    drawing = f'<svg aria-hidden="true" viewBox="0 0 100 100" preserveAspectRatio="none">{lines}</svg>'
    return figure('graph', caption, '<div class="blog-semantic-graph-grid">'+drawing
                  +'<p>Laser Tech Service</p><ul role="list">'+items(labels)+'</ul></div>')


def tree(caption, root, branches):
    columns = []
    for label, *children in branches:
        descendants = f'<ul>{items(children)}</ul>' if children else ''
        columns.append(f'<li class="blog-semantic-branch"><strong>{escape(label)}</strong>{descendants}</li>')
    return figure('tree', caption, f'<p class="blog-semantic-root">{escape(root)}</p><ul class="blog-semantic-branches">'
                  +''.join(columns)+'</ul>')


def similarity_chart(caption, *labels):
    scores = ('0.94', '0.89', '0.85', '0.78', '0.65', '0.28')
    rows = ''.join(
        f'<li><span>{escape(label)}</span> <meter aria-hidden="true" min="0" max="1" value="{score}"></meter><strong>{score}</strong></li>'
        for label, score in zip(labels, scores, strict=True))
    return figure('similarity', caption, f'<ul>{rows}</ul>')


def download_card(guide, body, path, size):
    icon = ('<svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5">'
            '<path d="M4 3h16v5H4zM5 8v13h14V8m-7 2v7m-3-3 3 3 3-3"/></svg>')
    return (f'<section class="blog-cta blog-semantic-download" aria-labelledby="agent-download">'
            f'<h3 id="agent-download">{escape(guide["heading"])}</h3>'
            f'<p class="blog-semantic-download-name">{icon}<strong>{AGENT_NAME}</strong></p>'
            '<p class="blog-category">n8n · OpenAI · SEO · GEO · AEO</p>'
            f'{body}<p><small>{escape(guide["caption"])} · {size} B</small></p>'
            f'<a class="nav-cta" href="{escape(path)}" download>{escape(guide["label"])}</a></section>')


def enhance_body(body, guide, path, size):
    opening, *parts = re.split(r'<h2>(.*?)</h2>', body)
    headings = parts[::2]
    sections = dict(zip(SECTION_IDS, parts[1::2], strict=True))
    entity_graph, equipment, strategy, silo, authority, workflow, scores = guide['diagrams']

    sections['entities'] += graph(*entity_graph)
    caption, root, diode, co2, ipl = equipment
    ontology = f'<p>{escape(guide["taxonomyBefore"])}</p>'
    assert ontology in sections['taxonomy-and-ontology'], ontology
    sections['taxonomy-and-ontology'] = sections['taxonomy-and-ontology'].replace(
        ontology, tree(caption, root, [(diode, 'LUMOS', 'ALPHA'), (co2,), (ipl,)])+ontology, 1)
    sections['christmas-tree-strategy'] += tree(strategy[0], 'Raccoon SEO Studio', strategy[1:])
    sections['silo'] += tree(silo[0], silo[1], silo[2:])
    sections['topical-authority'], lists = re.subn(
        r'<ul>.*?</ul>', lambda match: figure('authority', authority, match[0]),
        sections['topical-authority'], count=1, flags=re.S)
    assert lists == 1

    download = guide['download']
    agent, marker, download_body = sections['ai-agents'].partition(f'<h3>{escape(download["heading"])}</h3>')
    assert marker
    intro, first_stage = agent.split('<h3>', 1)
    stages = first_stage.split('<h3>')
    assert len(stages) == 7
    stages[3] += similarity_chart(*scores)
    flow = figure('workflow', workflow[0], '<ol>'+items(workflow[1:])+'</ol>')
    sections['ai-agents'] = intro+flow+'<h3>'+'<h3>'.join(stages)+download_card(download, download_body, path, size)

    toc = ''.join(f'<li><a href="#{key}">{heading}</a></li>'
                  for key, heading in zip(SECTION_IDS, headings, strict=True))
    article = '\n'.join(f'<h2 id="{key}">{heading}</h2>{sections[key]}'
                        for key, heading in zip(SECTION_IDS, headings, strict=True))
    body = (f'<details class="blog-semantic-toc"><summary>{escape(guide["toc"])}</summary><ol>{toc}</ol></details>'
            f'{opening}{article}')
    return body.replace('<figure class="blog-table-scroll">', '<figure class="blog-table-scroll" tabindex="0">')


def guide_schema(source, guide, url, base, path):
    questions = []
    faq = source.rsplit('\n## ', 1)[1]
    for question, answer in re.findall(r'^### (.+)\n\n([^\n]+)', faq, re.M):
        questions.append({'@type':'Question', 'name':question,
                          'acceptedAnswer':{'@type':'Answer', 'text':answer}})
    assert len(questions) == 6
    software = {'@type':'SoftwareApplication', '@id':base+path+'#software',
                'name':AGENT_NAME, 'softwareVersion':AGENT_VERSION,
                'applicationCategory':'BusinessApplication', 'description':guide['download']['description'],
                'downloadUrl':base+path, 'author':{'@id':base+'/#organization'},
                'offers':{'@type':'Offer', 'price':0, 'priceCurrency':'PLN'}}
    return [{'@type':'FAQPage', '@id':url+'#faq', 'mainEntity':questions}, software]
