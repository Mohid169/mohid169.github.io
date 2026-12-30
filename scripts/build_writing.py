#!/usr/bin/env python3
"""Generate committed static pages: python3 scripts/build_writing.py. No dependencies."""
from pathlib import Path
import html
import json
import math
import re

ROOT = Path(__file__).resolve().parents[1]
BASE = 'https://mohid169.github.io'
esc = html.escape
IMAGES = {
 '02': ('thinker', 'sculpture', 1270, 1600, 'The Thinker, Auguste Rodin.', 'Bronze sculpture of a seated man leaning forward, his chin resting on his hand in contemplation.', 'National Gallery of Art · Public domain', 'https://www.nga.gov/artworks/1005-thinker-le-penseur'),
 '03': ('hunters', 'wide', 6819, 4853, 'The Hunters in the Snow, Pieter Bruegel the Elder, 1565.', 'Hunters and dogs return across a snowy hillside above a village, frozen ponds filled with skaters, and distant mountains.', 'Kunsthistorisches Museum · Wikimedia Commons · Public domain', 'https://commons.wikimedia.org/wiki/File:Pieter_Bruegel_the_Elder_-_Hunters_in_the_Snow_(Winter)_-_Google_Art_Project.jpg'),
 '04': ('stages', 'wide', 2400, 1872, 'The Stages of Life, Caspar David Friedrich, c. 1835.', 'Five figures of different ages gather on a rocky shore beneath sailing ships at varying distances in the evening light.', 'Museum der bildenden Künste · Wikimedia Commons · Public domain', 'https://commons.wikimedia.org/wiki/File:Caspar_David_Friedrich_-_Die_Lebensstufen_(um_1834).jpg'),
}
DOIS = {1:'https://doi.org/10.1177/0956797612446024',2:'https://doi.org/10.1111/ecoj.12166',3:'https://doi.org/10.1056/NEJM199801153380307'}
EMPHASIS = {'Consistency, I have come to appreciate, is itself a dimension of greatness.', 'Creative work requires stillness.', 'Specialization of expertise need not become specialization of identity.'}

def inline(text):
    text = esc(text)
    text = re.sub(r'\*([^*]+)\*', r'<em>\1</em>', text)
    return re.sub(r'\[\^(\d+)\]', lambda m: f'<sup id="fnref-{m[1]}"><a href="#fn-{m[1]}" role="doc-noteref" aria-label="Reference {m[1]}">{m[1]}</a></sup>', text)

def figure(key):
    if key == '01':
        return '<aside class="archive-link" aria-label="Archival photograph"><a href="https://www.gettyimages.co.uk/detail/news-photo/imran-khan-the-captain-of-pakistan-displays-the-cricket-news-photo/1247004">Imran Khan lifts the Cricket World Cup, Melbourne, 1992.</a><br>View the archival photograph · Ben Radford / Getty Images</aside>'
    name, kind, width, height, caption, alt, credit, url = IMAGES[key]
    variants = [640, 1270] if name == 'thinker' else [640, 1280, 2400]
    srcset = ', '.join(f'/assets/writing/{name}-{w}.webp {w}w' for w in variants)
    default_width = 1270 if name == 'thinker' else 1280
    full_width = variants[-1]
    sizes = '(max-width: 700px) 88vw, 430px' if kind == 'sculpture' else '(max-width: 700px) calc(100vw - 32px), (max-width: 1056px) calc(100vw - 96px), 960px'
    return f'''<figure class="{kind}">
<a class="artwork" href="/assets/writing/{name}-{full_width}.webp" aria-label="Enlarge {esc(caption)}" aria-haspopup="dialog"><img src="/assets/writing/{name}-{default_width}.webp" srcset="{srcset}" sizes="{sizes}" width="{width}" height="{height}" alt="{esc(alt)}" loading="lazy" decoding="async"></a>
<figcaption>{esc(caption)}<span class="credit"><a href="{esc(url)}">{esc(credit)}</a></span></figcaption></figure>'''

def render(source):
    main = source.split('---', 1)[1].split('\n---\n')[0].strip()
    out = []
    for block in main.split('\n\n'):
        if block.startswith('## '):
            title = block[3:]
            slug = re.sub('[^a-z0-9]+','-',title.lower()).strip('-')
            out.append(f'<h2 id="{slug}">{esc(title)}</h2>')
        elif block.startswith('[INSERT IMAGE'):
            out.append(figure(re.search(r'IMAGE (\d+)',block)[1]))
        elif block.startswith('>'):
            lines = [x[1:].strip() for x in block.splitlines() if x[1:].strip()]
            out.append(f'<blockquote><p>{inline(lines[0])}</p><footer>{inline(lines[-1])}</footer></blockquote>')
        else:
            cls = ' class="emphasis"' if block in EMPHASIS else ''
            if block.startswith('*Perhaps the maturation'): cls = ' class="last-line"'
            out.append(f'<p{cls}>{inline(block)}</p>')
    refs = []
    for n, text in re.findall(r'^\[\^(\d+)\]: (.+)$',source,re.M):
        n = int(n)
        if n in DOIS:
            # Keep reference wording intact, link the original publication title.
            title_start = text.index('). ') + 3
            title_end = text.index('. ',title_start)
            rendered = esc(text[:title_start]) + f'<a href="{DOIS[n]}">{esc(text[title_start:title_end])}</a>' + esc(text[title_end:])
        else:
            before, url = text.rsplit(' ',1)
            rendered = esc(before) + f' <a href="{esc(url)}">{esc(url)}</a>'
            rendered += ' <a href="https://doi.org/10.1016/j.envint.2021.106595">Original analysis</a>.'
        refs.append(f'<li id="fn-{n}">{rendered} <a class="backref" href="#fnref-{n}" role="doc-backlink" aria-label="Return to reference {n}">↩</a></li>')
    out.append('<section class="references" role="doc-endnotes" aria-labelledby="references"><h2 id="references">References</h2><ol>' + ''.join(refs) + '</ol></section>')
    return '\n'.join(out), math.ceil(len(re.findall(r"\b[\w’-]+\b", re.sub(r'\[INSERT[^\]]+\]','',main))) / 230)

def nav():
    return '''<a class="skip-link" href="#main">Skip to content</a>
<nav class="site-nav" aria-label="Main navigation"><a class="site-logo" href="/">Mohid Khan</a><button class="menu-toggle" aria-expanded="false" aria-controls="site-links">Menu</button><ul class="site-links" id="site-links"><li><a href="/#about">About</a></li><li><a href="/writing/" aria-current="page">Writing</a></li><li><a href="/#experience">Experience</a></li><li><a href="/#research">Research</a></li><li><a href="/#publications">Publications</a></li></ul></nav>'''

def shell(title, description, path, body, structured=None):
    schema = '<script type="application/ld+json">' + json.dumps(structured,ensure_ascii=False) + '</script>' if structured else ''
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)} · Mohid A. Khan</title><meta name="description" content="{esc(description)}"><link rel="canonical" href="{BASE}{path}">
<meta property="og:type" content="{'article' if structured else 'website'}"><meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(description)}"><meta property="og:url" content="{BASE}{path}"><meta property="og:site_name" content="Mohid A. Khan"><meta property="og:locale" content="en_US"><meta name="twitter:card" content="summary">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;1,400&family=DM+Mono:wght@400&family=Source+Serif+4:ital,wght@0,400;1,400&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/writing.css">{schema}<script src="/assets/writing.js" defer></script></head>
<body class="editorial">{nav()}{body}</body></html>\n'''

def feature(item, heading="h3"):
    return f'''<article class="writing-feature"><a class="essay-tile" href="/writing/{item['slug']}/"><div class="tile-cover"><span class="tile-label">An essay by {esc(item['author'])}</span><{heading}>{esc(item['title'])}</{heading}><span class="tile-open">Read essay</span></div><div class="tile-caption"><p class="writing-subtitle">{esc(item['subtitle'])}</p><p class="writing-meta"><time datetime="{item['date']}">{item['date_label']}</time><span>{item['reading_time']} min read</span></p></div></a></article>'''

items = json.loads((ROOT/'writing/essays.json').read_text())
for item in items:
    source = (ROOT/'writing'/item['slug']/'essay.md').read_text()
    body, minutes = render(source)
    item['reading_time'] = minutes
    schema = {'@context':'https://schema.org','@type':'Article','headline':item['title'],'description':item['subtitle'],'author':{'@type':'Person','name':item['author'],'url':BASE+'/'},'datePublished':item.get('published', item['date']),'inLanguage':'en','mainEntityOfPage':BASE+'/writing/'+item['slug']+'/' ,'timeRequired':f'PT{minutes}M'}
    page = f'''<main id="main" class="essay"><article aria-labelledby="essay-title"><header class="essay-header"><a class="writing-back" href="/writing/">Writing</a><h1 id="essay-title">{esc(item['title'])}</h1><p class="essay-deck">{esc(item['subtitle'])}</p><p class="essay-byline">{item['author']}</p><div class="writing-meta"><time datetime="{item['date']}">{item['date_label']}</time><span>{minutes} min read</span></div></header><div class="essay-body">{body}</div></article><footer class="essay-end"><a class="writing-back" href="/writing/">← Return to Writing</a></footer></main><dialog class="art-dialog" aria-label="Enlarged artwork"><button type="button" autofocus>Close</button><img alt=""><p></p></dialog>'''
    (ROOT/'writing'/item['slug']/'index.html').write_text(shell(item['title'],item['subtitle'],'/writing/'+item['slug']+'/',page,schema))
listing = '<main id="main" class="index-page"><header class="writing-index-header"><p class="writing-back">Mohid A. Khan</p><h1>Writing</h1></header><div class="essay-shelf">' + ''.join(feature(i, 'h2') for i in items) + '</div></main>'
(ROOT/'writing/index.html').write_text(shell('Writing','Essays by Mohid A. Khan.','/writing/',listing))
home = ROOT/'index.html'
s = home.read_text()
start, end = '<!-- WRITING:START -->', '<!-- WRITING:END -->'
section = start + '\n<section id="writing" aria-labelledby="writing-heading"><div class="wrap section"><div class="writing-section-heading"><h2 id="writing-heading" class="eyebrow">Writing</h2><a class="writing-back" href="/writing/">All essays</a></div><div class="essay-shelf">' + ''.join(feature(i) for i in items) + '</div></div></section>\n<div class="rule"></div>\n' + end
if start in s:
    s = s[:s.index(start)] + section + s[s.index(end)+len(end):]
else:
    s = s.replace('<!-- EXPERIENCE -->',section+'\n<!-- EXPERIENCE -->',1)
if 'href="assets/writing.css"' not in s:
    s = s.replace('</head>','<link rel="stylesheet" href="assets/writing.css">\n</head>')
if '<li><a href="#writing">Writing</a></li>' not in s:
    s = s.replace('<li><a href="#about">About</a></li>','<li><a href="#about">About</a></li>\n    <li><a href="#writing">Writing</a></li>')
home.write_text(s)
print('Built',len(items),'essay(s):', ', '.join(f"{i['title']} ({i['reading_time']} min)" for i in items))
