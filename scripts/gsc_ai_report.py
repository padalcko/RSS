"""Existing blog diagrams and TOC for the supplied Search Console publication."""
from html import escape as e
import re


def steps(labels):
    return '<div class="web-ai-flow-steps">' + '<span class="web-ai-down" aria-hidden="true">↓</span>'.join(
        '<span class="web-ai-step">'+e(label)+'</span>' for label in labels) + '</div>'


def enhance(body, data):
    diagrams = data['diagrams']
    funnel = diagrams[0]['text'].removesuffix('.').split(' → ')
    assert len(funnel) == 7
    contents = [
        '<ol class="gsc-funnel">'+''.join('<li><span class="web-ai-step">'+e(label)+'</span></li>' for label in funnel)+'</ol>',
        '<p>'+e(data['demo'])+'</p>'
        '<div class="gsc-share-bar" role="img" aria-label="'+e(data['withLink']+': 30%; '+data['withoutLink']+': 70%', quote=True)+'"><span>30%</span><span>70%</span></div>'
        '<ul><li>'+e(data['withLink'])+': 300 (30%).</li><li>'+e(data['withoutLink'])+': 700 (70%).</li></ul>'
        '<p>'+e(data['range'])+'</p><ol class="gsc-share-ranges">'+''.join(
            '<li'+(' class="gsc-share-selected"' if i == 1 else '')+'>'+('<strong>'+label+'</strong>' if i == 1 else label)+'</li>'
            for i, label in enumerate(['0–20%', '20–40%', '40–60%', '60–80%', '80–100%']))+'</ol>',
        '<ol class="gsc-framework">'+''.join('<li><span class="web-ai-step"><strong>'+e(label)+'</strong><br>'+e(metrics)+'</span></li>'
            for label, metrics in zip(data['framework'], data['metrics'], strict=True))+'</ol>'
    ]
    pipeline = diagrams[3]['text'].removesuffix('.').split(' → ')
    sources = pipeline[0].split(' + ')
    assert len(pipeline) == 6 and len(sources) == 3
    groups=[('<span class="web-ai-down" aria-hidden="true">+</span>'.join(
        '<span class="web-ai-step">'+e(label)+'</span>' for label in sources)),
        steps(pipeline[1:4]),steps(pipeline[4:])]
    contents.append('<div class="gsc-monitor-grid">'+''.join(
        '<div class="web-ai-flow"><p><strong>'+e(title)+'</strong></p>'+content+'</div>'
        for title,content in zip(data['stages'],groups,strict=True))+'</div>')
    for i, (diagram, content) in enumerate(zip(diagrams, contents, strict=True), 1):
        marker='<p>'+e(diagram['text'])+'</p>'
        assert body.count(marker) == 1, (i, marker)
        # Preserve the supplied text as the diagram's complete textual equivalent.
        figure='<figure class="blog-semantic-figure gsc-report-diagram" aria-label="'+e(diagram['heading'], quote=True)+'">'+content+'<figcaption>'+e(diagram['text'])+'</figcaption></figure>'
        body=body.replace(marker,figure,1)
    items=[]
    def heading(match):
        ident='gsc-section-'+str(len(items)+1)
        items.append('<li><a href="#'+ident+'">'+match[1]+'</a></li>')
        return '<h2 id="'+ident+'">'+match[1]+'</h2>'
    body=re.sub(r'<h2>(.*?)</h2>',heading,body)
    toc='<details class="blog-semantic-toc"><summary>'+e(data['toc'])+'</summary><ol>'+''.join(items)+'</ol></details>'
    return toc+body


def faq_schema(text, url):
    pairs=re.findall(r'### (.*?)\n\n(.*?)(?=\n\n### |\Z)',text.split('\n## FAQ\n',1)[1],re.S)
    assert len(pairs) == 8
    return {'@type':'FAQPage','@id':url+'#faq','url':url,'mainEntity':[
        {'@type':'Question','name':question,'acceptedAnswer':{'@type':'Answer','text':answer.strip()}}
        for question,answer in pairs]}
