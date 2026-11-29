"""Guide (Claude Doc HTML export) -> Notion-flavored Markdown, one page per part.

python3 notion_build.py <export.html>   -> out/notion/<n>_<slug>.md and out/notion/pages.json
Pages: main (title, note, how to read), Part 1-5, Back of the book (routine, checklist, cheat sheet, glossary,
Meowdoku map, credits, version history). Pictures become {{IMG:<blob id>|<caption>}} placeholders: the uploader
swaps in Notion file uploads (ids kept in notion_map.json). Links inside the guide (#...) become plain text for now;
outside links stay links. "Back to contents" lines and the Contents list are dropped (Notion has its own navigation)."""
import json, os, re, sys
from bs4 import BeautifulSoup, NavigableString
import _sb

OUT = os.path.join(str(_sb.OUT), 'notion')
BACK = ['Solving routine', 'Stuck checklist', 'Cheat sheet', 'Glossary', 'Coming from Meowdoku', 'Credits and sources',
        'Version history']


def esc(t):
    t = t.replace('\\', '\\\\')
    for ch in '[]*_`<>':
        t = t.replace(ch, '\\' + ch)
    return t


def inline(node):
    out = []
    for c in node.children:
        if isinstance(c, NavigableString):
            out.append(esc(str(c)))
            continue
        n = c.name
        inner = inline(c)
        if n in ('strong', 'b'):
            out.append(f"<b>{inner}</b>" if inner.strip() else inner)
        elif n in ('em', 'i'):
            out.append(f"<i>{inner}</i>" if inner.strip() else inner)
        elif n == 'a':
            href = c.get('href', '')
            out.append(inner if href.startswith('#') or not href else f"[{inner}]({href})")
        elif n == 'img':
            out.append(f"{{{{IMG:{c['src']}|{c.get('alt', '')}}}}}")
        else:
            out.append(inner)
    return ''.join(out)


def is_back(p):
    return p.name == 'p' and 'Back to contents' in p.get_text()


def table(t):
    rows = t.find_all('tr')
    cells = [[inline(td).replace('|', '\\|').replace('\n', ' ').strip() for td in r.find_all(['th', 'td'])] for r in rows]
    n = max(len(r) for r in cells)
    cells = [r + [''] * (n - len(r)) for r in cells]
    md = ['| ' + ' | '.join(cells[0]) + ' |', '|' + '---|' * n]
    md += ['| ' + ' | '.join(r) + ' |' for r in cells[1:]]
    return '\n'.join(md)


def lst(l, depth=0):
    md = []
    for i, li in enumerate(l.find_all('li', recursive=False), 1):
        sub = [x for x in li.children if getattr(x, 'name', None) in ('ul', 'ol')]
        for s in sub: s.extract()
        text = ' '.join(inline(p) for p in li.find_all('p', recursive=False)) or inline(li)
        mark = f"{i}." if l.name == 'ol' else '-'
        md.append('    ' * depth + f"{mark} {text.strip()}")
        for s in sub: md.append(lst(s, depth + 1))
    return '\n'.join(md)


def block(b, hshift):
    n = b.name
    if n in ('h3', 'h4', 'h5', 'h6'):
        lvl = min(int(n[1]) - hshift, 3)
        return '#' * lvl + ' ' + inline(b).strip()
    if n == 'p':
        if is_back(b): return None
        img = b.find('img')
        if img is not None and not b.get_text().strip():
            return f"{{{{IMG:{img['src']}|}}}}"
        t = inline(b).strip()
        return t if t else None
    if n in ('ul', 'ol'): return lst(b)
    if n == 'table': return table(b)
    if n == 'blockquote':
        return '\n'.join('> ' + inline(p).strip() for p in b.find_all('p')) or None
    return inline(b).strip() or None


def attach_captions(blocks):
    """An image block followed by its 'Figure …' caption paragraph becomes one image with that caption."""
    out = []
    for x in blocks:
        m = re.fullmatch(r'<i>(Figure .*)</i>', x.strip(), re.S) if out else None
        if m and re.fullmatch(r'\{\{IMG:[^|]+\|\}\}', out[-1]):
            out[-1] = out[-1][:-2] + m.group(1) + '}}'
        else:
            out.append(x)
    return out


def build(html):
    soup = BeautifulSoup(html, 'html.parser')
    body = soup.body or soup
    title = body.find('h1').get_text().strip()
    secs = []
    cur = None
    for el in body.children:
        if getattr(el, 'name', None) is None: continue
        if el.name == 'h1': continue
        if el.name == 'h2':
            cur = dict(title=el.get_text().strip(), blocks=[]); secs.append(cur); continue
        if cur is None:
            cur = dict(title='', blocks=[]); secs.append(cur)
        cur['blocks'].append(el)
    pages = [dict(slug='main', title=title, parts=[])]
    for s in secs:
        t = s['title']
        if t == 'Contents': continue
        if t.startswith('Part '):
            pages.append(dict(slug=re.sub(r'\W+', '_', t.split(':')[0]).lower(), title=t, parts=[s]))
        elif any(t.startswith(x) for x in BACK):
            if pages[-1]['slug'] != 'back':
                pages.append(dict(slug='back', title='Back of the book', parts=[]))
            pages[-1]['parts'].append(s)
        else:
            pages[0]['parts'].append(s)
    res = []
    os.makedirs(OUT, exist_ok=True)
    for i, p in enumerate(pages):
        blocks = []
        for s in p['parts']:
            if p['slug'] in ('main', 'back') and s['title']:
                blocks.append('## ' + esc(s['title']))
                hs = 1
            else:
                hs = 2
            for el in s['blocks']:
                b = block(el, hs)
                if b: blocks.append(b)
        blocks = attach_captions(blocks)
        if p['slug'] == 'main':
            blocks = [b for b in blocks if '@u\\_' not in b and not re.match(r'\d{4}-\d\d-\d\d · ', b)]
            blocks.append('## Contents')
        md = '\n\n'.join(blocks)
        f = os.path.join(OUT, f"{i}_{p['slug']}.md")
        open(f, 'w').write(md)
        imgs = re.findall(r'\{\{IMG:(blob/[^|]+)\|', md)
        res.append(dict(slug=p['slug'], title=p['title'], file=f, images=imgs, chars=len(md)))
    json.dump(res, open(os.path.join(OUT, 'pages.json'), 'w'), indent=1)
    return res


if __name__ == '__main__':
    for r in build(open(sys.argv[1]).read()):
        print(r['slug'], r['title'], r['chars'], 'chars,', len(r['images']), 'pictures')
