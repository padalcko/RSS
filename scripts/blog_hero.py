"""Shared, decorative blog hero artwork; no article or site chrome changes."""
from html import escape


def render(lang, copy, breadcrumbs):
    # Preserve the canonical localized H1 text, only accent the name visually.
    titles = {
        'uk': ('Блог ', 'SEO-Єнота', ''),
        'pl': ('Blog ', 'SEO Szopa', ''),
        'en': ('', "SEO Raccoon's", ' Blog'),
    }
    before, accent, after = titles[lang]
    assert before + accent + after == copy['name']
    heading = f'{escape(before)}<span>{escape(accent)}</span>{escape(after)}'
    # The scene is a direct crop of the approved render. No regenerated mascot.
    # SVG replaces the illustrative percentage and provides actual animated layers.
    return f'''<section class="blog-hero"><div class="container">{breadcrumbs}<div class="blog-hero-grid"><div class="blog-hero-copy"><p class="blog-eyebrow">RACCOON SEO STUDIO</p><h1>{heading}</h1><p class="blog-subtitle">{escape(copy['subtitle'])}</p></div>
<div class="blog-scene" aria-hidden="true">
  <img class="workspace-art" src="/images/blog/raccoon-workspace-v1.webp" width="1109" height="426" alt="" fetchpriority="high" decoding="async">
  <svg class="workspace-overlay" viewBox="0 0 1109 426" aria-hidden="true" focusable="false" xmlns="http://www.w3.org/2000/svg">
    <image class="workspace-chart" href="/images/blog/raccoon-workspace-chart.webp" x="76" y="86" width="212" height="73"/>
    <text class="workspace-demo" x="264" y="72" text-anchor="middle">DEMO</text>
    <g class="workspace-terminal">
      <text class="workspace-command" x="808" y="314">&gt; npm run build</text>
      <text class="workspace-result" x="808" y="342">✓ Build passed</text>
    </g>
    <g class="workspace-data" fill="#fff" stroke="#9b87f7" stroke-width="2">
      <circle class="workspace-pulse pulse-a" cx="315" cy="113" r="4"/>
      <circle class="workspace-pulse pulse-b" cx="340" cy="177" r="4"/>
      <circle class="workspace-pulse pulse-c" cx="678" cy="202" r="5"/>
      <circle class="workspace-pulse pulse-d" cx="705" cy="112" r="4"/>
      <circle class="workspace-pulse pulse-e" cx="734" cy="280" r="4"/>
      <circle class="workspace-pulse pulse-f" cx="760" cy="280" r="4"/>
      <circle class="workspace-flow flow-a" cx="786" cy="112" r="4"/>
      <circle class="workspace-flow flow-b" cx="879" cy="112" r="4"/>
      <circle class="workspace-status" cx="920" cy="203" r="15" fill="none" stroke="#68b982" stroke-width="3"/>
    </g>
    <g class="workspace-steam" fill="none" stroke="#fff" stroke-width="2.6" stroke-linecap="round">
      <path d="M684 322 C671 310 692 299 682 286 S676 267 685 253"/>
      <path d="M691 321 C705 305 685 295 696 281 S704 263 698 253"/>
    </g>
    <path class="workspace-glint" d="M616 39 L616 61 M611 50 L621 50" fill="none" stroke="#fff5cb" stroke-width="2.5" stroke-linecap="round"/>
  </svg>
</div></div></div></section>'''
