# Check a guide PDF against its HTML source: pictures and clickable links.
# Usage: python3 check_pdf.py pdf/<name>.pdf   (after make_pdf.py; reads pdf/guide.html)
import re,sys,subprocess
from pypdf import PdfReader
pdf=sys.argv[1]; h=open('pdf/guide.html').read()
ok=True
def bad(msg):
    global ok; ok=False; print('FAIL:',msg)

# 1. pictures: every <img> must be in the PDF
n_img=len(re.findall(r'<img ',h))
n_pdf=len([l for l in subprocess.run(['pdfimages','-list',pdf],capture_output=True,text=True).stdout.splitlines()[2:] if l.strip()])
print(f'pictures: html {n_img}, pdf {n_pdf}')
if n_pdf<n_img: bad('pictures missing')

# 2. links in the HTML: internal ones must hit an id
ids=set(re.findall(r' id="([^"]+)"',h))
int_h=re.findall(r'href="#([^"]+)"',h); ext_h=re.findall(r'href="(https?://[^"]+)"',h)
dang=[i for i in int_h if i not in ids]
if dang: bad(f'internal links with no target: {sorted(set(dang))}')

# 3. links in the PDF: count, internal ones land on a real page, external ones keep their address
r=PdfReader(pdf); npages=len(r.pages)
pdf_int=0; pdf_ext=[]
named=r.named_destinations
for p in r.pages:
    for a in p.get('/Annots') or []:
        a=a.get_object()
        if a.get('/Subtype')!='/Link': continue
        act=a.get('/A'); dest=a.get('/Dest')
        if act is not None and act.get('/S')=='/URI': pdf_ext.append(str(act['/URI'])); continue
        if act is not None and act.get('/S')=='/GoTo': dest=act.get('/D')
        if dest is None: bad('link with no target'); continue
        if isinstance(dest,str) or hasattr(dest,'encode'):
            d=named.get(str(dest))
            if d is None: bad(f'named target not found: {dest}'); continue
            pg=r.get_destination_page_number(d)
        else:
            pg=r.get_page_number(dest[0].get_object()) if hasattr(dest[0],'get_object') else -1
        if not (0<=pg<npages): bad(f'target off the page range: {dest}')
        pdf_int+=1
print(f'pages {npages}; internal links: html {len(int_h)}, pdf {pdf_int}; external: html {len(ext_h)}, pdf {len(pdf_ext)}')
if pdf_int<len(int_h): bad('some internal links are not clickable in the PDF')
miss=set(ext_h)-set(pdf_ext)
if miss: bad(f'external links lost: {sorted(miss)}')
print('ALL OK' if ok else 'PROBLEMS FOUND'); sys.exit(0 if ok else 1)
