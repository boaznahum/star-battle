"""Send one batch of pictures now (before their upload links expire) and add them to out/notion/<slug>_uploads.json
as already sent. Batch on stdin: JSON list of [blob id, file upload id, token]. Usage: python3 notion_send.py <slug> < batch.json"""
import json, os, subprocess, sys
import _sb
N = os.path.join(str(_sb.OUT), 'notion'); slug = sys.argv[1]
f = os.path.join(N, f'{slug}_uploads.json')
have = json.load(open(f)) if os.path.exists(f) else []
batch = json.load(sys.stdin); ok = 0
for b, i, t in batch:
    r = subprocess.run(['curl', '-sS', '-X', 'POST', f'https://api.notion.com/v1/mcp/file_uploads/{i}/send', '-H', 'authorization: Bearer ' + t,
                        '-F', f'file=@{os.path.join(str(_sb.SB), "pics", b + ".png")};type=image/png'], capture_output=True, text=True)
    st = json.loads(r.stdout).get('status')
    assert st == 'uploaded', (b, r.stdout[:200])
    have.append([b, i, t, 'sent']); ok += 1
json.dump(have, open(f, 'w'))
print(slug, ok, 'sent;', len(have), 'in total')
