"""Check that the guide's pictures in git match the Claude Doc.
A doc picture is `blob/<id>`; a blob's picture never changes (a changed picture gets a new id), so the doc and
git match when every blob id the doc uses has guide/sb/pics/<id>.png and an entry in blobmap.json.
Usage (from guide/sb): python3 check_doc_pics.py <export.html or export.md>
  export = the doc exported as HTML or Markdown (mcp__Claude_Docs__export, decoded).
Prints: pictures the doc uses, which are MISSING in git (fetch them: toolkit section 7, step 2), and which pictures
in blobmap.json the doc no longer uses. Exit code 1 if any are missing."""
import sys, os, re, json, hashlib; import _sb
if len(sys.argv) < 2: sys.exit(__doc__)
text = open(sys.argv[1], encoding='utf-8').read()
used = list(dict.fromkeys(re.findall(r'blob/([0-9a-f]{8}-[0-9a-f]{4})', text)))
bm = json.load(open(os.path.join(_sb.SB, 'blobmap.json')))
missing, bad = [], []
for i in used:
    f = os.path.join(_sb.SB, 'pics', i + '.png')
    if f'blob/{i}' not in bm or not os.path.exists(f): missing.append(i); continue
    if open(f, 'rb').read(8) != b'\x89PNG\r\n\x1a\n': bad.append(i)
unused = sorted(k[5:] for k in bm if k[5:] not in set(used))
print(f"doc uses {len(used)} pictures; in git: {len(used) - len(missing)}; missing: {len(missing)}; not a PNG: {len(bad)}")
for i in missing: print('  MISSING', i)
for i in bad: print('  NOT A PNG', i)
if unused: print(f"in blobmap.json but no longer in the doc ({len(unused)}): " + ', '.join(unused))
print('ALL OK' if not missing and not bad else 'FIX: fetch the missing pictures into pics/ and add them to blobmap.json')
sys.exit(1 if missing or bad else 0)
