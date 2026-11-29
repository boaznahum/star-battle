"""Upload guide pictures to Notion and fill a page's picture placeholders.

1. For each picture, Claude calls the Notion connector's create-file-upload and saves the replies as a JSON list
   [{"blob": "blob/<id>", "file_upload_id": ..., "upload_url": ..., "authorization": ...}] in out/notion/<slug>_uploads.json.
2. python3 notion_upload.py <slug>  -> POSTs pics/<id>.png to each upload_url, then writes out/notion/<slug>_final.md
   with {{IMG:blob/<id>|caption}} replaced by <image source="file-upload://<id>">caption</image>,
   and records blob -> file_upload_id in out/notion/<slug>_map.json.
Needs api.notion.com in the network (cloud environment "star-battle")."""
import json, os, re, subprocess, sys
import _sb

N = os.path.join(str(_sb.OUT), 'notion')
slug = sys.argv[1]
ups = json.load(open(os.path.join(N, f'{slug}_uploads.json')))
ups = [u if isinstance(u, dict) else dict(blob='blob/' + u[0], file_upload_id=u[1], authorization='Bearer ' + u[2],
        upload_url=f'https://api.notion.com/v1/mcp/file_uploads/{u[1]}/send', sent=len(u) > 3) for u in ups]   # 4th item: already sent   # short form [id, upload id, token]
pages = {p['slug']: p for p in json.load(open(os.path.join(N, 'pages.json')))}
md = open(pages[slug]['file']).read()
done = {}
for u in ups:
    if u.get('sent'):
        done[u['blob']] = u['file_upload_id']; continue
    png = os.path.join(str(_sb.SB), 'pics', u['blob'].split('/')[1] + '.png')
    r = subprocess.run(['curl', '-sS', '-X', 'POST', u['upload_url'], '-H', 'authorization: ' + u['authorization'],
                        '-F', f'file=@{png};filename={os.path.basename(png)};type=image/png'], capture_output=True, text=True)
    j = json.loads(r.stdout)
    assert j.get('status') == 'uploaded', (u['blob'], r.stdout[:300], r.stderr[:300])
    done[u['blob']] = u['file_upload_id']


def sub(m):
    blob, cap = m.group(1), m.group(2)
    fid = done[blob] if not isinstance(done[blob], list) else done[blob].pop(0)
    cap = cap.replace('<i>', '').replace('</i>', '')
    return f'<image source="file-upload://{fid}">{cap}</image>'


missing = [b for b in re.findall(r'\{\{IMG:(blob/[^|]+)\|', md) if b not in done]
assert not missing, missing
final = re.sub(r'\{\{IMG:(blob/[^|]+)\|(.*?)\}\}', sub, md, flags=re.S)
open(os.path.join(N, f'{slug}_final.md'), 'w').write(final)
json.dump(done, open(os.path.join(N, f'{slug}_map.json'), 'w'), indent=1)
print(slug, len(done), 'pictures uploaded;', len(final), 'chars')
