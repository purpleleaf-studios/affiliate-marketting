#!/usr/bin/env python
"""Unattended article publisher for the Bench Log (user 2026-12-19: "i dont want to attend it but i want it
to run regularly"). Written by Claude.

An article is a small text file written by the weekly run (scripts/run_article_prompt.md):

    slug: rtx-3090-vs-5070-ti-comfyui-video
    title: ...
    description: ...            (search snippet, 120-170 chars)
    summary: ...                (2-3 sentences for the home page)
    stamp: tested · gpus · 3 cards
    meta: 19 Dec 2026 · RTX 3090 24 GB · RTX 5070 Ti 16 GB
    sources: E:\\CLAUDE\\...\\README.md | E:\\CLAUDE\\...\\results.json
    ---
    <p>Body as a small HTML fragment ...</p>

Affiliate links are written as {{aff:product-key|link text}}. They render as plain text until the user has joined
the programme and put the tag in config/affiliates.json; from then on every article, old ones included, gets the
link on the next run (`rerender`). A page with affiliate links gets the "Werbung" notice automatically, and links
to a programme are refused unless the Datenschutz names it.

Usage:
  python scripts/publish_article.py check   <file>          gate only, exit 1 with reasons
  python scripts/publish_article.py publish <file> [--no-push]
  python scripts/publish_article.py rerender [--no-push]     re-render published articles (new affiliate tags)
"""
import html, io, json, os, re, shutil, subprocess, sys
from datetime import datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = 'https://hoppingproject.netlify.app'
LOG_DIR = os.path.join(ROOT, 'src', 'pages', 'log')
PUBLISHED = os.path.join(ROOT, 'articles', 'published')
TEMPLATE_PAGE = os.path.join(LOG_DIR, 'nod-right-numbers-backwards-conclusion.astro')
AFF_CONFIG = os.path.join(ROOT, 'config', 'affiliates.json')
DATENSCHUTZ = os.path.join(ROOT, 'src', 'pages', 'datenschutz.astro')
INDEX_MARKER = '  <!-- ENTRIES:TOP -->\n'
SITEMAP_MARKER = '  <!-- SITEMAP:TOP -->\n'
REQUIRED = ['slug', 'title', 'description', 'summary', 'stamp', 'meta', 'sources']
ALLOWED_TAGS = {'p', 'h2', 'h3', 'ul', 'ol', 'li', 'strong', 'em', 'code', 'a', 'table', 'thead', 'tbody',
                'tr', 'th', 'td', 'blockquote', 'br'}

# Things that must never appear on the public site (prompt rules repeated as a hard check).
PRIVATE = [
    (r'\b\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}\b', 'IP address'),
    (r'[A-Za-z]:\\', 'Windows path'), (r'(?<![<\w])/(home|mnt|c|e|Users)/', 'file path'),
    (r'[\w.+-]+@[\w-]+\.[\w.]+', 'email address'), (r'localhost|127\.0\.0\.1', 'localhost'),
    (r':\d{4,5}\b', 'port number'), (r'\b(aiserver|pc1|pc2|PC-Main|tailscale|ssh)\b', 'machine or host name'),
    (r'\b(NOVA|Proof Pack)\b', 'client name'), (r'\b(sk-|ghp_|hf_|AIza)[A-Za-z0-9]', 'key-like string'),
    (r'(?i)\b(nsfw|adult|anna)\b', 'private topic or person'),
]
STYLE = [
    (r'[\u2014\u2013]', 'long dash'), (r'[\U0001F300-\U0001FAFF\u2600-\u27BF]', 'emoji'),
    (r'(?i)game.?changer|revolutionar|dive in|unlock|fast-paced world|in conclusion|delve', 'hype phrase'),
]


def parse(path):
    raw = io.open(path, encoding='utf-8').read().replace('\r\n', '\n')
    if '\n---\n' not in raw:
        raise ValueError('no "---" line between header and body')
    head, body = raw.split('\n---\n', 1)
    a = {}
    for line in head.splitlines():
        if ':' in line:
            k, v = line.split(':', 1)
            a[k.strip().lower()] = v.strip()
    a['sources'] = [s.strip() for s in a.get('sources', '').split('|') if s.strip()]
    a['body'] = body.strip()
    return a


def load_aff():
    if not os.path.exists(AFF_CONFIG):
        return {'programmes': {}, 'products': {}}
    return json.load(io.open(AFF_CONFIG, encoding='utf-8'))


def aff_url(key, aff):
    """URL for a product if its programme is live (tag set and named in the Datenschutz), else None."""
    prod = aff['products'].get(key)
    if not prod:
        return None
    prog = aff['programmes'].get(prod['programme'], {})
    if not prog.get('tag'):
        return None
    ds = io.open(DATENSCHUTZ, encoding='utf-8').read()
    if prog.get('datenschutz_keyword', '\0') not in ds:
        return None
    q = re.sub(r'\s+', '+', prod.get('query', ''))
    return prog['link'].format(query=q, tag=prog['tag'], asin=prod.get('asin', ''))


def render_body(body, aff):
    used = []

    def sub(m):
        key, text = m.group(1).strip(), m.group(2).strip()
        url = aff_url(key, aff)
        if not url:
            return html.escape(text, quote=False)
        used.append(key)
        return '<a href="%s" rel="sponsored nofollow noopener" target="_blank">%s</a>*' % (html.escape(url), html.escape(text, quote=False))
    out = re.sub(r'\{\{aff:([^|}]+)\|([^}]+)\}\}', sub, body)
    return out, used


def text_of(fragment):
    t = re.sub(r'\{\{aff:[^|}]+\|([^}]+)\}\}', r'\1', fragment)
    return html.unescape(re.sub(r'<[^>]+>', ' ', t))


def gate(a, aff, new=True):
    """Return a list of reasons the article must not go out. Empty list = OK."""
    errs = []
    for k in REQUIRED:
        if not a.get(k):
            errs.append('missing field: %s' % k)
    slug = a.get('slug', '')
    if not re.fullmatch(r'[a-z0-9]+(-[a-z0-9]+){2,12}', slug):
        errs.append('slug must be 3-13 lowercase words joined by hyphens')
    if new and os.path.exists(os.path.join(LOG_DIR, slug + '.astro')):
        errs.append('slug already published')
    if not (110 <= len(a.get('description', '')) <= 180):
        errs.append('description must be 110-180 characters (is %d)' % len(a.get('description', '')))
    if not re.match(r'\d{1,2} [A-Z][a-z]{2} \d{4} ', a.get('meta', '') + ' '):
        errs.append('meta must start with a date like "19 Dec 2026"')
    body = a.get('body', '')
    for tag in set(re.findall(r'</?([a-zA-Z0-9]+)', body)):
        if tag.lower() not in ALLOWED_TAGS:
            errs.append('tag not allowed in body: <%s>' % tag)
    if re.search(r'<a\s', body) and re.search(r'<a\s(?![^>]*href="https://)', body):
        errs.append('every link must be https')
    if re.search(r'href="[^"]*(amazon\.|amzn\.|tag=|ref=|aff)', body, re.I):
        errs.append('affiliate links must use {{aff:key|text}}, never a raw link')
    for key in re.findall(r'\{\{aff:([^|}]+)\|', body):
        if key.strip() not in aff['products']:
            errs.append('unknown affiliate product key: %s' % key)
    words = len(text_of(body).split())
    if not (600 <= words <= 1800):
        errs.append('body must be 600-1800 words (is %d)' % words)
    public = '\n'.join([a.get('title', ''), a.get('description', ''), a.get('summary', ''), a.get('stamp', ''),
                        a.get('meta', ''), text_of(body)])
    for rx, why in PRIVATE + STYLE:
        m = re.search(rx, public)
        if m:
            errs.append('%s: "%s"' % (why, m.group(0)))
    # Every number on the page must be in a source the run actually read.
    src_text, missing = '', []
    for s in a.get('sources', []):
        if not s.lower().startswith('e:\\claude\\') or re.search(r'(?i)sensitive|pc 2|nsfw|personal', s):
            errs.append('source not allowed: %s' % s)
        elif not os.path.exists(s):
            missing.append(s)
        else:
            src_text += io.open(s, encoding='utf-8', errors='replace').read() + '\n'
    if missing:
        errs.append('sources not found: %s' % ', '.join(missing))
    norm_src = src_text.replace(',', '')
    meta_wo_date = re.sub(r'^\d{1,2} [A-Z][a-z]{2} \d{4}', '', a.get('meta', ''))
    checked = '\n'.join([a.get('title', ''), a.get('description', ''), a.get('summary', ''), a.get('stamp', ''),
                         meta_wo_date, text_of(body)])
    untraced = sorted({n for n in re.findall(r'\d+(?:[.,]\d+)*', checked)
                       if not (len(n) == 1) and n.replace(',', '') not in norm_src})
    if untraced:
        errs.append('numbers not found in any source: %s' % ', '.join(untraced[:15]))
    return errs


def page(a, body_html, used):
    tpl = io.open(TEMPLATE_PAGE, encoding='utf-8').read()
    style = tpl[tpl.index('<style>'):tpl.index('</style>')] + EXTRA_CSS + '</style>'
    beacon = tpl[tpl.index('<!-- Cloudflare'):tpl.index('</body>')]
    e = lambda s: html.escape(s, quote=True)
    url = '%s/log/%s' % (SITE, a['slug'])
    notice = ('<p class="disclosure">Werbung: links marked * are affiliate links. If you buy through one, I get a '
              'small commission and you pay the same price. I only link parts I have run myself.</p>\n    '
              if used else '')
    return '''---
---
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{t} \u2014 Bench Log</title>
<meta name="description" content="{d}">
<link rel="canonical" href="{u}">
<meta property="og:type" content="article">
<meta property="og:title" content="{t}">
<meta property="og:description" content="{d}">
<meta property="og:url" content="{u}">
<meta property="og:image" content="{site}/og/{slug}.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{t}">
<meta property="og:site_name" content="bench.log">
<meta name="twitter:image" content="{site}/og/{slug}.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="alternate" type="application/rss+xml" title="bench.log" href="{site}/rss.xml">
<link rel="stylesheet" href="/fonts/fonts.css">
{style}
</head>
<body>

<header>
  <a href="/" class="wordmark">bench<span>.log</span></a>
  <nav>
    <a href="/">Log</a>
  </nav>
</header>

<main>
  <span class="stamp">{stamp}</span>
  <h1>{t}</h1>
  <div class="meta">{meta}</div>

  <article>
    {notice}{body}
  </article>

  <aside class="offer">
    <p><strong>Want this running in your company?</strong> Klarverk sets up local AI on your own hardware, so your
    data never leaves the building and DSGVO stays simple. <a href="https://klarverk.de">klarverk.de</a></p>
  </aside>

  <a class="back" href="/">\u2190 Back to the log</a>
</main>

<footer>
  bench.log \u2014 a project of Klarverk, Zirndorf \u00b7
  <a href="/impressum">Impressum</a> \u00b7
  <a href="/datenschutz">Datenschutz</a>
</footer>

{beacon}</body>
</html>
'''.format(t=e(a['title']), d=e(a['description']), u=url, site=SITE, slug=a['slug'], style=style,
           stamp=e(a['stamp']), meta=e(a['meta']), notice=notice, body=body_html, beacon=beacon)


EXTRA_CSS = '''
  article h2 { font-family: 'Space Grotesk', sans-serif; font-weight: 500; font-size: 1.3rem; margin: 34px 0 14px; color: var(--ink); }
  article h3 { font-size: 1.05rem; margin: 26px 0 10px; color: var(--ink); }
  article ul, article ol { color: var(--ink-dim); margin: 0 0 20px 22px; }
  article li { margin-bottom: 6px; }
  article a { color: var(--accent); }
  article table { width: 100%; border-collapse: collapse; margin: 0 0 24px; font-size: 0.92rem; color: var(--ink-dim); }
  article th, article td { border-bottom: 1px solid var(--line); padding: 8px 6px; text-align: left; }
  article th { color: var(--ink); font-weight: 600; }
  article blockquote { border-left: 2px solid var(--accent); padding-left: 16px; margin: 0 0 20px; }
  .disclosure { font-size: 0.85rem !important; color: var(--muted) !important; border: 1px solid var(--line); padding: 10px 12px; }
  .offer { margin-top: 40px; padding: 18px 20px; background: var(--bg-raised); border: 1px solid var(--line); }
  .offer p { color: var(--ink-dim); font-size: 0.95rem; }
  .offer a { color: var(--accent); }
'''


def index_entry(a):
    e = lambda s: html.escape(s, quote=False)
    return ('\n  <article class="entry">\n    <span class="stamp">%s</span>\n    <h2>%s</h2>\n'
            '    <div class="meta">%s</div>\n    <p>%s</p>\n'
            '    <a class="read-more" href="/log/%s">Read the full entry \u2192</a>\n  </article>\n'
            % (e(a['stamp']), e(a['title']), e(a['meta']), e(a['summary']), a['slug']))


def insert_after(path, marker, payload):
    src = io.open(path, encoding='utf-8').read()
    if payload.strip() in src:
        return
    if src.count(marker) != 1:
        raise SystemExit('ABORT: marker not found exactly once in %s' % path)
    io.open(path, 'w', encoding='utf-8', newline='').write(src.replace(marker, marker + payload))


def run(cmd):
    p = subprocess.run(cmd, cwd=ROOT, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    out = p.stdout.decode('utf-8', 'replace').strip()
    if p.returncode != 0:
        raise SystemExit('FAILED (%d): %s\n%s' % (p.returncode, ' '.join(cmd), out[-2000:]))
    return out


def write_page(a, aff):
    body_html, used = render_body(a['body'], aff)
    io.open(os.path.join(LOG_DIR, a['slug'] + '.astro'), 'w', encoding='utf-8', newline='').write(page(a, body_html, used))
    return used


def og_card(a):
    sys.path.insert(0, os.path.join(ROOT, 'scripts'))
    import generate_og_images as og
    og.render(a['slug'], a['stamp'], a['title'], a['meta'])


def build_and_ship(message, push):
    run([sys.executable, os.path.join(ROOT, 'scripts', 'generate_rss.py')])
    npm = shutil.which('npm') or shutil.which('npm.cmd')
    if not npm:
        raise SystemExit('ABORT: npm not on PATH, cannot verify the build')
    run([npm, 'run', 'build'])
    run(['git', 'add', 'src/pages', 'public', 'articles', 'config'])
    if subprocess.run(['git', 'diff', '--cached', '--quiet'], cwd=ROOT).returncode == 0:
        return 'nothing to commit'
    run(['git', 'commit', '-m', message + '\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>'])
    if push:
        run(['git', 'push', 'origin', 'main'])
        return 'pushed'
    return 'committed, not pushed'


def cmd_check(path):
    a = parse(path)
    errs = gate(a, load_aff())
    print(json.dumps({'ok': not errs, 'errors': errs}, indent=1))
    return 0 if not errs else 1


def cmd_publish(path, push):
    a, aff = parse(path), load_aff()
    errs = gate(a, aff)
    if errs:
        print(json.dumps({'ok': False, 'errors': errs}, indent=1))
        return 1
    used = write_page(a, aff)
    og_card(a)
    insert_after(os.path.join(ROOT, 'src', 'pages', 'index.astro'), INDEX_MARKER, index_entry(a))
    insert_after(os.path.join(ROOT, 'public', 'sitemap.xml'), SITEMAP_MARKER,
                 '  <url>\n    <loc>%s/log/%s</loc>\n    <lastmod>%s</lastmod>\n    <priority>0.8</priority>\n  </url>\n'
                 % (SITE, a['slug'], datetime.now().strftime('%Y-%m-%d')))
    os.makedirs(PUBLISHED, exist_ok=True)
    shutil.move(path, os.path.join(PUBLISHED, a['slug'] + '.txt'))
    res = build_and_ship('Publish: %s' % a['title'], push)
    print(json.dumps({'ok': True, 'slug': a['slug'], 'url': '%s/log/%s' % (SITE, a['slug']),
                      'affiliate_links': used, 'git': res}, indent=1))
    return 0


def cmd_rerender(push):
    aff = load_aff()
    if not os.path.isdir(PUBLISHED):
        print('nothing published yet'); return 0
    changed = []
    for f in sorted(os.listdir(PUBLISHED)):
        a = parse(os.path.join(PUBLISHED, f))
        p = os.path.join(LOG_DIR, a['slug'] + '.astro')
        before = io.open(p, encoding='utf-8').read() if os.path.exists(p) else ''
        write_page(a, aff)
        if io.open(p, encoding='utf-8').read() != before:
            changed.append(a['slug'])
    if not changed:
        print('rerender: no change'); return 0
    print('rerender changed: %s -> %s' % (', '.join(changed), build_and_ship('Refresh affiliate links: %s' % ', '.join(changed), push)))
    return 0


if __name__ == '__main__':
    args = sys.argv[1:]
    push = '--no-push' not in args
    args = [x for x in args if x != '--no-push']
    if args[:1] == ['check'] and len(args) == 2:
        sys.exit(cmd_check(args[1]))
    if args[:1] == ['publish'] and len(args) == 2:
        sys.exit(cmd_publish(args[1], push))
    if args[:1] == ['rerender']:
        sys.exit(cmd_rerender(push))
    print(__doc__); sys.exit(2)
