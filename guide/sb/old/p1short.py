import json; import _sb
P1=[
(".16015","d98432ca","Grey-green is a 1×3 (r1c4-6): stars on both ends, **r1c4** and **r1c6**.","Shapes, ch 5a"),
(".16226","cedd5cd3","Teal is a 1×3 (r6-8c1): **r6c1** and **r8c1**.","Shapes, ch 5a"),
(".16371","10a732bf","Mauve is an S (r5c5, r6c5-6, r7c6): stars on its two ends, **r5c5** and **r7c6**.","Shapes, ch 5a"),
(".16579","ab517b22","Slate is an S too (r2c8, r3c7-8, r4c7): **r2c8** and **r4c7**.","Shapes, ch 5a"),
(".16834","6dcc4179","Blue lies in column 3 (r5-8c3), and both need 2: the rest of column 3 gets an X (r3-4,9-10c3).","Region in one line, ch 5b"),
(".17020","9223e9d3","Column 7 needs 1 in r9-10c7. **r9c8** and **r10c8** touch both: X.","Exclusion, ch 4"),
(".17254","12826171","Column 8 needs 1 in r6-8c8. **r7c9** touches all three: X.","Exclusion, ch 4"),
(".17380","2dd157d5","Column 3 needs 2 in r5-8c3. **r7c4** would leave only r5c3, and **r8c4** would leave r5-6c3, which touch (room for 1): X.","Exclusion, ch 4"),
(".17766","8ff15436","Tan needs 2. Test **r8c8**: (a) it touches r8c9 and r9c7,9; (b) it is column 8's second star: X on r6-7c8; (c) it is row 8's second star: X on r8c3,10. Tan is left with r6c9-10, r7c10, one box: room for 1. X.","Pressured exclusion, ch 6a"),
(".18179","3603d420","Column 8 needs 1 in r6-7c8. **r6c9** touches both: X.","Exclusion, ch 4"),
(".18286","59573223","Column 9 needs 2 in r4-5,8-10c9. **r9c10** would leave r4-5c9, which touch (room for 1): X.","Exclusion, ch 4"),
(".18471","d851eccb","Rows 2–4 need 4 (1 + 2 + 1), and their open cells are all purple or green, which need 4 together. So green's cells below, **r5c9-10**, get an X.","N-block, ch 8"),
(".18826","b9482e59","Row 5: last open cell **r5c3** (blue's first star).","Single cell, ch 2a"),
(".18958","849d5736","Column 2 needs 2 in r2-3,10c2. r2-3c2 touch, so they hold at most 1: **r10c2** is a star.","Lines, ch 2b"),
(".19124","171096c3","Green needs 2, and r2-4c10 + r4c9 is an L: star on the end of the long arm, **r2c10**.","Shapes, ch 2c"),
(".19337","9ec8a403","Row 2 is full (r2c8, r2c10), so r2c2 gets an X; column 2's last open cell is **r3c2**.","Single cell, ch 2a"),
(".19476","cf721f69","Column 7 needs 1 in r9-10c7. **r10c4** would be the second star of row 10 (X on r10c7) and of rose (X on r9c7), leaving column 7 no room for its second star. Same for **r10c5**: X.","Pressured exclusion, ch 6a"),
(".19862","4344c67d","Grey needs 2 in r7c8, r10c7,9-10. **r6c8** touches r7c8, so grey would need 2 in row 10, which has room for 1: X.","Pressured exclusion, ch 6a"),
(".20100","d80c4bb3","Row 6: last open cell **r6c10**.","Single cell, ch 2a"),
(".20184","2fa67dd2","Row 4: last open cell **r4c9**.","Single cell, ch 2a"),
(".20267","7374cb0a","Column 8: last open cell **r7c8**.","Single cell, ch 2a"),
(".20403","70011b5c","Row 8: last open cell **r8c3** (blue's second).","Single cell, ch 2a"),
(".20502","0091db32","Column 4: last open cell **r3c4**.","Single cell, ch 2a"),
(".20588","b0614d26","Column 5: last open cell **r9c5**.","Single cell, ch 2a"),
(".20674","a046e297","Row 9: last open cell **r9c9**.","Single cell, ch 2a"),
(".20757","41450060","Row 10: last open cell **r10c7**, the last star. Solved.","Single cell, ch 2a"),
]
ops=[{"op":"replace","target":{"kind":"blocks","ids":["mbfkahrf196"+i]},"ifHash":h,"ifRev":72,"with":{"from":{"kind":"inline","content":f"**{n}.** {t} *({r})*"},"as":"markdown"}} for n,(i,h,t,r) in enumerate(P1,1)]
ops.append({"op":"replace","target":{"kind":"blocks","ids":["mbfkahrf196.15773"]},"ifHash":"91ad4f43","ifRev":72,"with":{"from":{"kind":"inline","content":"**Rules used:** single cells, lines and the L (ch 2), exclusion (ch 4), shapes (ch 5a), region in one line (ch 5b), pressured exclusion (ch 6a), N-block (ch 8)."},"as":"markdown"}})
json.dump({"ops":ops},open(_sb.OUT+'/p1ops.json','w'),ensure_ascii=False)
print(json.dumps({"ops":ops},ensure_ascii=False))
