"""Build the web copy of the guide (GitHub Pages): one page, every chapter reference a jump link.

python3 make_site.py <export.html>            -> <repo>/docs/index.html + docs/pics/ (only the pictures it uses)
python3 make_site.py <export.html> --publish  -> also commits docs/ on the current (session) branch, pushes it,
    then MERGES that branch into gh-pages and pushes gh-pages. gh-pages is never edited directly, only merged into,
    so it can't conflict (Boaz, 2026-11-29). The gh-pages worktree is out/site/gh-pages (made on first use).
<export.html> is the Claude Doc's HTML export (Docs export tool, format html).
- Contents links (#mb... doc block ids) -> the matching heading ids (by heading text).
- "ch 8.2.2", "chapter 3", "ch 5a–5c", "chapters 9 and 10" -> links to that exact section.
  Not inside headings, links, the Meowdoku table's first column (Meowdoku's own numbers) or Version history.
GitHub Pages serves branch gh-pages, folder /docs. Boaz allows pushing gh-pages for this (2026-11-29)."""
import html as _h, json, os, re, shutil, struct, sys
import subprocess
import _sb

SB = str(_sb.SB)
REPO = os.path.dirname(os.path.dirname(SB))
DOCS = os.path.join(REPO, 'docs')
PAGES = os.path.join(str(_sb.OUT), 'site', 'gh-pages')
def git(*a, cwd=REPO): return subprocess.run(['git', *a], cwd=cwd, check=True, capture_output=True, text=True).stdout
h = open(sys.argv[1]).read()
h = re.sub(r'<span data-atom="mention"[^>]*>[^<]*</span>', 'Boaz', h)

heads = [(m.group(2), re.sub('<[^>]+>', '', _h.unescape(m.group(3))).strip())
         for m in re.finditer(r'<h([1-6]) id="([^"]+)">(.*?)</h\1>', h)]
title = heads[0][1].split(' · ')[0]

# 1. Contents links: doc block ids -> heading ids (same matching as make_pdf.py)
bad = []
def fix(mm):
    href, txt = mm.group(1), re.sub('<[^>]+>', '', _h.unescape(mm.group(2))).replace(' (new)', '').strip()
    if not href.startswith('#mb'): return mm.group(0)
    if 'Back to contents' in txt: return f'<a class="top" href="#contents">{mm.group(2)}</a>'
    key = ('Puzzle ' + txt + ' (') if txt.isdigit() else txt
    for sid, ht in heads:
        pre = key.split(' ')[0]
        if ht.startswith(key) or (len(ht) > 8 and key.startswith(ht)) or (pre.endswith('.') and ht.startswith(pre + ' ')):
            return f'<a href="#{sid}">{mm.group(2)}</a>'
    bad.append(txt); return mm.group(0)
h = re.sub(r'<a href="([^"]+)">(.*?)</a>', fix, h)

# 2. Section numbers -> heading ids: "8.2.2 ", "6a. ", "8. "
sec = {}
for sid, ht in heads:
    m = re.match(r'(\d+[a-z]?(?:\.\d+)*)\.?\s', ht)
    if m and m.group(1) not in sec: sec[m.group(1)] = sid
TOK = r'\d+[a-z]?(?:\.\d+)*'
def link_refs(text):
    def rep(m):
        def one(t):
            s = t.group(0)
            return f'<a href="#{sec[s]}">{s}</a>' if s in sec else s
        return m.group(1) + re.sub(TOK, one, m.group(2))
    return re.sub(r'\b((?:[Cc]h|[Cc]hapters?)\s+)(' + TOK + r'(?:(?:,\s*|\s+and\s+|–)' + TOK + r')*)', rep, text)

def link_html(frag):
    # text outside tags, not inside <a> or headings
    out, depth = [], 0
    for part in re.split(r'(<[^>]+>)', frag):
        if part.startswith('<'):
            if re.match(r'<(a|h[1-6])[\s>]', part): depth += 1
            elif re.match(r'</(a|h[1-6])>', part): depth -= 1
            out.append(part)
        else:
            out.append(part if depth else link_refs(part))
    return ''.join(out)

i_meow = h.index('id="coming-from-meowdoku-1"'); i_cred = h.index('id="credits-and-sources"')
i_hist = h.index('id="version-history"')
meow = h[i_meow:i_cred]
meow = re.sub(r'<tr>(<td>.*?</td>)(.*?)</tr>', lambda m: '<tr>' + m.group(1) + link_html(m.group(2)) + '</tr>', meow)
meow = re.sub(r'(<p>.*?</p>)', lambda m: link_html(m.group(1)), meow)
h = link_html(h[:i_meow]) + meow + link_html(h[i_cred:i_hist]) + h[i_hist:]

# 3. Pictures: copy the used ones to docs/pics
m = json.load(open(os.path.join(SB, 'blobmap.json')))
os.makedirs(os.path.join(DOCS, 'pics'), exist_ok=True)
used = set()
def pic(g):
    b = g.group(1); src = m.get(b, 'pics/' + b[5:] + '.png'); name = os.path.basename(src)
    shutil.copy(os.path.join(SB, src), os.path.join(DOCS, 'pics', name)); used.add(name)
    w, ht = struct.unpack('>II', open(os.path.join(SB, src), 'rb').read()[16:24])   # PNG size: keeps jump links exact
    return f'<img loading="lazy" width="{w}" height="{ht}" src="pics/{name}"'
h = re.sub(r'<img src="(blob/[^"]+)"', pic, h)
for f in os.listdir(os.path.join(DOCS, 'pics')):
    if f not in used: os.remove(os.path.join(DOCS, 'pics', f))
h = re.sub(r'(<p><img[^>]*></p>)\s*(<p><em>Figure[^\n]*?</p>)', r'<figure>\1\2</figure>', h)

css = """:root{--fg:#222;--bg:#fff;--muted:#555;--acc:#6b4fb3;--box:#f4f0fb;--line:#977ed1;--th:#eee;--bd:#bbb}
@media (prefers-color-scheme:dark){:root{--fg:#e6e6e6;--bg:#16151a;--muted:#aaa;--acc:#b9a3f0;--box:#262233;--th:#2a2833;--bd:#555}
img{background:#fff;border-radius:4px}}
html{scroll-behavior:smooth}body{font-family:-apple-system,'Segoe UI',Roboto,Arial,sans-serif;font-size:17px;line-height:1.55;
color:var(--fg);background:var(--bg);max-width:46rem;margin:0 auto;padding:0 16px 4rem}
h1{font-size:1.8rem;margin:1.5rem 0 .5rem}h2{font-size:1.45rem;margin-top:3rem;border-bottom:2px solid var(--line);padding-bottom:.3rem}
h3{font-size:1.25rem;margin-top:2.2rem}h4{font-size:1.1rem;margin-top:1.8rem}h5,h6{font-size:1rem;margin-top:1.5rem}
h1,h2,h3,h4,h5,h6{scroll-margin-top:12px}a{color:var(--acc)}
img{display:block;margin:.5rem auto;max-width:100%;height:auto}figure{margin:1rem 0}figure p{margin:.25rem 0;text-align:center}
figure p em{font-size:.9em;color:var(--muted)}
blockquote{background:var(--box);border-left:4px solid var(--line);margin:1rem 0;padding:.4rem 1rem}
.tw{overflow-x:auto}table{border-collapse:collapse;margin:1rem 0;font-size:.92em}td,th{border:1px solid var(--bd);padding:.35rem .6rem;vertical-align:top}
th{background:var(--th)}li{margin:.2rem 0}li>p{margin:.2rem 0}p:has(> a.top){text-align:right;font-size:.85em}
#up{position:fixed;right:14px;bottom:14px;background:var(--acc);color:var(--bg);border-radius:50%;width:42px;height:42px;
display:flex;align-items:center;justify-content:center;text-decoration:none;font-size:20px;opacity:.85}"""
h = re.sub(r'(<table>.*?</table>)', r'<div class="tw">\1</div>', h, flags=re.S)
desc = 'A free guide to solving Star Battle puzzles by pure logic, with no guessing: every rule with a proof and worked examples.'
page = (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
        f'<title>{_h.escape(title)}</title><meta name="description" content="{desc}"><style>{css}</style></head>'
        f'<body>{h}<a id="up" href="#contents" title="Contents">↑</a></body></html>')
open(os.path.join(DOCS, 'index.html'), 'w').write(page)
open(os.path.join(DOCS, '.nojekyll'), 'w').write('')
print('index.html', len(page), 'chars,', len(used), 'pictures,', len(sec), 'sections')
if bad: print('CONTENTS LINK NOT FOUND:', bad)
if '--publish' in sys.argv:
    br = git('branch', '--show-current').strip()
    git('add', 'docs')
    if git('status', '--porcelain', 'docs').strip():
        git('commit', '-qm', 'Web copy of the guide (make_site.py)')
    git('push', '-q', '-u', 'origin', br)
    if not os.path.exists(os.path.join(PAGES, '.git')):
        git('worktree', 'prune'); git('fetch', '-q', 'origin', 'gh-pages')
        git('worktree', 'add', '-f', '-B', 'gh-pages', PAGES, 'origin/gh-pages')
    git('pull', '-q', '--ff-only', 'origin', 'gh-pages', cwd=PAGES)
    git('merge', '-q', '--no-edit', br, cwd=PAGES)
    git('push', '-q', 'origin', 'gh-pages', cwd=PAGES)
    print('published from', br, '-> gh-pages: https://boaznahum.github.io/star-battle/')
