"""Cheat sheet, 2026-11-29: Figure C.2 with the labels renumbered (8 -> 8.1, 8a -> 8.3, 8b -> 8.4; the panels are the
old picture blob 484c972f-8bc9, kept in pics/) and Figure C.3 (newer rules), made from Figures 3.6, 8.7 and 8.9.
Run figures/fig_surepiece8.py and figures/fig_room8.py first (they draw 3.6 and 8.9 into out/)."""
import _sb, os
from PIL import Image, ImageDraw, ImageFont
F = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
P, O = os.path.join(str(_sb.SB), 'pics'), str(_sb.OUT)
ink = (34, 34, 34)
im = Image.open(os.path.join(P, '484c972f-8bc9.png')).convert('RGB'); d = ImageDraw.Draw(im); f = ImageFont.truetype(F, 18)
for (x0, x1), t in zip([(118, 226), (420, 590), (737, 935)], ['8.1 N-block', '8.3 Shape block', '8.4 Finned N-block']):
    d.rectangle([x0, 326, x1, 352], fill='white'); d.text(((x0 + x1) / 2, 339), t, font=f, fill=ink, anchor='mm')
im.save(os.path.join(O, 'cheat_c2_fixed.png'))
srcs = [(os.path.join(O, 'fig3_6_anypiece.png'), '3 Sure part'), (os.path.join(P, '0d5c3106-8766.png'), '8.2.1 Count pieces'),
        (os.path.join(O, 'fig8_3f_most.png'), '8.2.2 Most and least')]
W, side = 1008, 300; pw = W // 3
out = Image.new('RGB', (W, side + 60), 'white'); d = ImageDraw.Draw(out)
for i, (p, t) in enumerate(srcs):
    s = Image.open(p).convert('RGB'); s.thumbnail((side, side), Image.LANCZOS)
    out.paste(s, (i * pw + (pw - s.width) // 2, side - s.height + 5))
    d.text((i * pw + pw / 2, side + 33), t, font=f, fill=ink, anchor='mm')
out.save(os.path.join(O, 'cheat_c3.png'))
print('fig_cheat_c23: C.2 relabelled, C.3 drawn')
