"""Render the supplied n8n knowledge-base tutorial within the existing blog template."""
from html import escape
import re


def inline(text):
    return re.sub(r'`([^`]+)`', lambda m: '<code>'+m[1]+'</code>', escape(text))


def render(text, figures, table_html):
    lines = text.splitlines()
    output = []
    i = 0
    while i < len(lines):
        line = lines[i]
        if not line.strip():
            i += 1
            continue
        if line.startswith('```'):
            language = line[3:]
            code = []
            i += 1
            while i < len(lines) and lines[i] != '```':
                code.append(lines[i])
                i += 1
            assert i < len(lines), 'Unclosed code fence'
            output.append('<pre><code class="language-'+escape(language, quote=True)+'">'+escape('\n'.join(code))+'</code></pre>')
            i += 1
            continue
        figure = re.fullmatch(r'\[SVG ([1-7])\]', line)
        if figure:
            f = figures[figure[1]]
            output.append(f'<figure class="blog-figure"><img src="{f["src"]}" alt="{escape(f["alt"], quote=True)}" width="{f["width"]}" height="{f["height"]}" loading="lazy" decoding="async"><figcaption>{escape(f["caption"])}</figcaption></figure>')
            i += 1
            continue
        heading = re.match(r'^(#{2,3}) (.*)$', line)
        if heading:
            level = len(heading[1])
            output.append(f'<h{level}>{inline(heading[2])}</h{level}>')
            i += 1
            continue
        block = []
        while i < len(lines) and lines[i].strip():
            block.append(lines[i])
            i += 1
        if line.startswith('| '):
            output.append(table_html('\n'.join(block)))
        elif line.startswith('- '):
            assert all(item.startswith('- ') for item in block)
            output.append('<ul>'+''.join('<li>'+inline(item[2:])+'</li>' for item in block)+'</ul>')
        elif re.match(r'^1\. ', line):
            output.append('<ol>'+''.join('<li>'+inline(re.sub(r'^\d+\. ', '', item))+'</li>' for item in block)+'</ol>')
        else:
            output.append('<p>'+inline('\n'.join(block))+'</p>')
    return '\n'.join(output)


def faq_schema(text, url):
    faq = text.split('\n## FAQ\n', 1)[1]
    pairs = re.findall(r'### (.*?)\n\n(.*?)(?=\n\n### |\Z)', faq, re.S)
    assert len(pairs) == 20
    return {'@type': 'FAQPage', '@id': url+'#faq', 'url': url,
            'mainEntity': [{'@type': 'Question', 'name': question,
                            'acceptedAnswer': {'@type': 'Answer', 'text': answer.strip()}}
                           for question, answer in pairs]}
