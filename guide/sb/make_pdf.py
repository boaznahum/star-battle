# Build the full guide PDF: Docs HTML export + local pictures (blobmap.json) -> Chrome print.
# Usage: python3 make_pdf.py [out.pdf]   (run in the folder holding export.html, blobmap.json, pics/)
# Title and default file name come from the guide's first heading, so nothing is hard-coded.
import json,re,os,subprocess,sys
import html as _h
h=open('export.html').read()
# picture source: blobmap.json {blob/<id>: path}, else pics/<id>.png
m=json.load(open('blobmap.json')) if os.path.exists('blobmap.json') else {}
for b in set(re.findall(r'<img src="(blob/[^"]+)"',h)):
    m.setdefault(b,'pics/'+b[5:]+'.png')
missing=[b for b,f in m.items() if not os.path.exists(f)]
if missing: sys.exit(f'MISSING pictures (fetch with read_asset): {missing}')
base=os.path.abspath('.')
h=re.sub(r'<img src="(blob/[^"]+)"',lambda g:f'<img src="file://{base}/{m[g.group(1)]}"',h)

# Contents links point at doc block ids; the export gives headings slug ids. Match them by heading text.
heads=[(mm.group(1),re.sub('<[^>]+>','',_h.unescape(mm.group(2))).strip()) for mm in re.finditer(r'<h[1-6] id="([^"]+)">(.*?)</h[1-6]>',h)]
title=heads[0][1] if heads else 'Guide'
bad=[]
def _fix(mm):
    href,txt=mm.group(1),re.sub('<[^>]+>','',_h.unescape(mm.group(2))).replace(' (new)','').strip()
    if not href.startswith('#mb'): return mm.group(0)
    if 'Back to contents' in txt: return f'<a class="top" href="#contents">{mm.group(2)}</a>'
    key=('Puzzle '+txt+' (') if txt.isdigit() else txt
    for sid,ht in heads:
        pre=key.split(' ')[0]
        if ht.startswith(key) or (len(ht)>8 and key.startswith(ht)) or (pre.endswith('.') and ht.startswith(pre+' ')):
            return f'<a href="#{sid}">{mm.group(2)}</a>'
    bad.append(txt); return mm.group(0)
h=re.sub(r'<a href="([^"]+)">(.*?)</a>',_fix,h)
if bad: print('LINK NOT FOUND:',bad)
h=re.sub(r'<span data-atom="mention"[^>]*>[^<]*</span>','Boaz',h)
# keep each picture with its caption (the next <p><em>Figure ...)
h=re.sub(r'(<p><img[^>]*></p>)\s*(<p><em>Figure[^\n]*?</p>)',r'<div class="fig">\1\2</div>',h)
css="""@page{size:A4;margin:16mm 15mm 18mm;@bottom-center{content:counter(page)}}
body{font-family:'DejaVu Sans',Arial,sans-serif;font-size:10.5pt;line-height:1.42;color:#222}
h1{font-size:22pt;margin:0 0 4mm}h2{font-size:16pt;break-before:page;border-bottom:2px solid #977ed1;padding-bottom:2mm}
h3{font-size:13pt;margin-top:7mm;break-after:avoid}h4,h5,h6{break-after:avoid}h5{font-size:11pt;margin-top:5mm}
img{display:block;margin:2mm auto;max-width:100%;max-height:120mm}
.fig{break-inside:avoid;margin:3mm 0}.fig p{margin:1mm 0;text-align:center}
blockquote{background:#f4f0fb;border-left:4px solid #977ed1;margin:3mm 0;padding:2mm 4mm;break-inside:avoid}
table{border-collapse:collapse;margin:3mm 0;width:100%}td,th{border:1px solid #bbb;padding:1.5mm 2.5mm;vertical-align:top}th{background:#eee}
li{margin:0.6mm 0}
p:has(> a.top){text-align:right;font-size:9pt;margin:2mm 0 0}a{color:#6b4fb3}"""
os.makedirs('pdf',exist_ok=True)
open('pdf/guide.html','w').write(f'<!DOCTYPE html><html><head><meta charset="utf-8"><title>{_h.escape(title)}</title><style>{css}</style></head><body>{h}</body></html>')
slug=re.sub(r'[^A-Za-z0-9.]+','_',title.replace(':','')).strip('_')
out=sys.argv[1] if len(sys.argv)>1 else f'pdf/{slug}.pdf'
subprocess.run(['google-chrome','--headless','--no-sandbox','--disable-gpu','--allow-file-access-from-files',f'--print-to-pdf={out}','--no-pdf-header-footer',f'file://{base}/pdf/guide.html'],check=True,capture_output=True)
print(out)
