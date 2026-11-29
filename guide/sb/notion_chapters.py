"""Notion copy, one page per chapter (Boaz, 2026-11-29).

python3 notion_chapters.py list     -> out/notion/chapters.json: for each part, its intro and chapters (key, title)
python3 notion_chapters.py render   -> out/notion/ch_<key>.md (chapter content, pictures and links filled in)
                                       and out/notion/part_<slug>_index.md (part intro)
Needs out/notion/<n>_<slug>.md from notion_build.py, the picture sources out/notion/src_<slug>.txt
("<blob id> <block id>/<file id>", read from Notion once) and, for render, the page ids in notion_map.json
("chapter_pages": key -> page id). Every "ch 8.2.2" / "chapter 3" / "ch 10, 10a" becomes a link to that chapter's page."""
import json, os, re, sys
import _sb

N = os.path.join(str(_sb.OUT), 'notion')
SPACE = 'f0a909dd-0e7b-8143-a751-00039c9bbabc'
PARTS = ['part_1', 'part_2', 'part_3', 'part_4', 'part_5', 'back']


def part_md(slug):
    pages = {p['slug']: p for p in json.load(open(os.path.join(N, 'pages.json')))}
    return open(pages[slug]['file']).read()


def split(slug):
    md = part_md(slug)
    hd = r'^## ' if slug == 'back' else r'^# '
    pieces = re.split(f'(?m)(?={hd})', md)
    intro = pieces[0].strip() if not re.match(hd, pieces[0]) else ''
    chs = []
    for p in pieces[1 if intro or not re.match(hd, pieces[0]) else 0:]:
        if not re.match(hd, p): continue
        title, _, body = p.partition('\n')
        title = re.sub(hd, '', title).strip().replace('\\', '')
        if slug == 'part_5': key = 'P' + re.match(r'Puzzle (\d+)', title).group(1)
        elif slug == 'back': key = 'B_' + re.sub(r'\W+', '_', title.split('/')[0].strip()).strip('_').lower()
        else: key = re.match(r'(\d+)\.', title).group(1)
        chs.append(dict(key=key, title=title, body=body.strip()))
    return intro, chs


def chapter_of(tok):
    return re.match(r'\d+', tok).group(0)


def link(text, urls):
    tokre = r'\d+[a-z]?(?:\.\d+)*'
    def rep(m):
        word, toks = m.group(1), m.group(2)
        def one(t):
            c = chapter_of(t.group(0))
            return f'[{t.group(0)}]({urls[c]})' if c in urls else t.group(0)
        return word + re.sub(tokre, one, toks)
    out = []
    for line in text.split('\n'):
        if line.startswith('#') or line.startswith('<image') or '{{IMG:' in line:
            out.append(line); continue
        out.append(re.sub(r'\b((?:ch|chapters?)\s+)(' + tokre + r'(?:(?:,\s*|\s+and\s+|–)' + tokre + r')*)', rep, line))
    return '\n'.join(out)


def pictures(text, slug):
    src = dict(l.split() for l in open(os.path.join(N, f'src_{slug}.txt')) if l.strip())
    def rep(m):
        b, cap = m.group(1).split('/')[1], m.group(2).replace('<i>', '').replace('</i>', '')
        return f'<image source="notion-file-block://{src[b]}?space_id={SPACE}&name={b}.png">{cap}</image>'
    return re.sub(r'\{\{IMG:(blob/[^|]+)\|(.*?)\}\}', rep, text, flags=re.S)


if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'list':
        res = {}
        for s in PARTS:
            intro, chs = split(s)
            res[s] = dict(intro=bool(intro), chapters=[dict(key=c['key'], title=c['title']) for c in chs])
            print(s, [c['key'] for c in chs])
        json.dump(res, open(os.path.join(N, 'chapters.json'), 'w'), indent=1)
    elif cmd == 'render':
        m = json.load(open(os.path.join(str(_sb.SB), 'notion_map.json')))
        urls = {k: 'https://app.notion.com/p/' + v.replace('-', '') for k, v in m['chapter_pages'].items()}
        for s in PARTS:
            intro, chs = split(s)
            open(os.path.join(N, f'part_{s}_index.md'), 'w').write(link(pictures(intro, s), urls) if intro else '')
            for c in chs:
                body = link(pictures(c['body'], s), urls)
                assert '{{IMG' not in body
                open(os.path.join(N, f"ch_{c['key']}.md"), 'w').write(body)
                print(c['key'], len(body), 'chars')
