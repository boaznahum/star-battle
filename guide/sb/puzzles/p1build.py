import sys, json; sys.path.insert(0,'/home/claude/sb')
from engine_k import *
from render_k import draw
from p1draw import G, C
b=Board(G,2); sol=b.solution_cells()
ok,log=solve_log(b); assert ok
# moves: (engine step indices 1-based, text, rule)
M=[
 ([1,2],"The grey-green region at the top is three cells in a row: row 1, columns 4–6. It needs 2 stars that can't touch, so they go on both ends: **row 1, column 4** and **row 1, column 6** get a star.","Shapes, 1×3 (ch 5)"),
 ([3,4],"Same shape for the teal region on the left: column 1, rows 6–8. Stars on both ends: **row 6, column 1** and **row 8, column 1**.","Shapes, 1×3 (ch 5)"),
 ([5,6],"The mauve region is an S shape: row 5, column 5; row 6, columns 5–6; row 7, column 6. The only 2 cells that don't touch are the two ends: **row 5, column 5** and **row 7, column 6** get a star.","Shapes, S tetromino (ch 5)"),
 ([7,8],"The slate region is the same S shape: row 2, column 8; row 3, columns 7–8; row 4, column 7. Stars on the ends: **row 2, column 8** and **row 4, column 7**.","Shapes, S tetromino (ch 5)"),
 ([9],"The blue region lies fully in column 3 (rows 5–8) and needs 2 stars. Those are column 3's 2 stars, so the rest of column 3 gets an X: rows 3, 4, 9 and 10.","Region in one line (ch 5)"),
 ([10,11],"Column 7 has one star (row 4) and needs 1 more. Its only open cells are row 9 and row 10. **Row 9, column 8** and **row 10, column 8** each touch both, so a star there would leave column 7 empty: X.","Exclusion (ch 4)"),
 ([12],"Column 8 has one star (row 2) and needs 1 more, in rows 6, 7 or 8. **Row 7, column 9** touches all three: X.","Exclusion (ch 4)"),
 ([13,14],"Column 3 still needs 2 stars, in rows 5–8. (a) A star on **row 7, column 4** would touch rows 6, 7 and 8 of column 3, leaving only row 5: X. (b) A star on **row 8, column 4** would touch rows 7 and 8, leaving rows 5 and 6, which touch each other, so only 1 star fits: X.","Exclusion (ch 4)"),
 ([15],"Tan needs 2 stars. Test **row 8, column 8**: (a) it touches row 8, column 9 and row 9, column 9; (b) it would be column 8's second star, so row 6, column 8 and row 7, column 8 get an X; (c) it would be row 8's second star, so row 8, column 10 gets an X. Tan is left with row 6, columns 9–10 and row 7, column 10, all in one 2×2 box, room for 1 star only. So row 8, column 8 gets an X.","Pressured exclusion (ch 6a)"),
 ([16],"Column 8 still needs 1 star, now in row 6 or row 7. **Row 6, column 9** touches both: X.","Exclusion (ch 4)"),
 ([17],"Column 9 needs 2 stars, in rows 4, 5, 8, 9 or 10. A star on **row 9, column 10** would touch rows 8, 9 and 10, leaving rows 4 and 5, which touch: only 1 star fits. X.","Exclusion (ch 4)"),
 ([18],"Rows 2, 3 and 4 need 4 stars (1 + 2 + 1). Their open cells are all purple or green. Purple and green need 4 stars together, so all of them are in rows 2–4. Green's cells outside these rows get an X: **row 5, column 9** and **row 5, column 10**.","N-block (ch 8)"),
 ([19],"Row 5 has one star (column 5) and one open cell left: **row 5, column 3** gets a star. It is blue's first star.","Single cell (ch 2)"),
 ([20],"Column 2 needs 2 stars, and its open cells are rows 2, 3 and 10. Rows 2 and 3 touch, so they hold at most 1. **Row 10, column 2** must be a star.","Forced star (ch 2)"),
 ([21],"Green needs 2 stars. Its open cells are row 2, column 10; row 3, column 10; row 4, columns 9–10. The last three fit in one 2×2 box, so they hold at most 1. **Row 2, column 10** must be a star.","Forced star (ch 2)"),
 ([22],"Row 2 now has 2 stars, so row 2, column 2 gets an X. Column 2 has one open cell left: **row 3, column 2** gets a star.","Single cell (ch 2)"),
 ([23,24],"Column 7 still needs 1 star, in row 9 or row 10. A star on **row 10, column 4** would be row 10's second star (X on row 10, column 7) and rose's second star (X on row 9, column 7), leaving column 7 empty. The same goes for **row 10, column 5**. Both get an X.","Pressured exclusion (ch 6a)"),
 ([25],"Grey needs 2 stars: row 7, column 8, or row 10, columns 7, 9 and 10. A star on **row 6, column 8** touches row 7, column 8, so grey would need both its stars in row 10, but row 10 has room for only 1 more. X.","Pressured exclusion (ch 6a)"),
 ([26],"Row 6 has one open cell left: **row 6, column 10** gets a star.","Single cell (ch 2)"),
 ([27],"Row 4 has one open cell left: **row 4, column 9** gets a star.","Single cell (ch 2)"),
 ([28],"Column 8 has one open cell left: **row 7, column 8** gets a star.","Single cell (ch 2)"),
 ([29],"Row 8 has one open cell left: **row 8, column 3** gets a star (blue's second).","Single cell (ch 2)"),
 ([30],"Column 4 has one open cell left: **row 3, column 4** gets a star.","Single cell (ch 2)"),
 ([31],"Column 5 has one open cell left: **row 9, column 5** gets a star.","Single cell (ch 2)"),
 ([32],"Row 9 has one open cell left: **row 9, column 9** gets a star.","Single cell (ch 2)"),
 ([33],"Row 10 has one open cell left: **row 10, column 7** gets the last star. Solved.","Single cell (ch 2)"),
]
assert sorted(i for m in M for i in m[0])==list(range(1,len(log)+1))
chunks=[(0,4),(4,8),(8,12),(12,17),(17,21),(21,26)]
out='/home/claude/sb/out/p1'
draw(G,out+'_start.png',colors=C,cs=52)
doneX=set(); stars=[]; pics=[]
for ci,(a,z) in enumerate(chunks):
    nums=[]; light=set(); items=[]
    for mi in range(a,z):
        idxs,text,rule=M[mi]; n=mi+1; items.append((n,text,rule))
        for i in idxs:
            s0,s=log[i-1]
            if 'place' in s:
                t=s0.copy(); t.place(s['place'])
                nums.append((s['place'],n,'cat')); light|=(s0.cand-t.cand-{s['place']})
            else:
                for x in s['dead']: nums.append((x,n,'x'))
    newx={x for x,_,k in nums if k=='x'}
    light-=newx
    f=f'{out}_{ci+1}.png'
    draw(G,f,colors=C,cats=stars,xs=sorted(doneX),new_xs=sorted(light-doneX),numbered=nums,cs=52)
    doneX|=newx|light; stars+= [x for x,_,k in nums if k=='cat']
    pics.append(dict(file=f,first=a+1,last=z,items=items))
assert set(stars)==sol, "final stars != solution"
draw(G,out+'_solved.png',colors=C,cats=sorted(sol),cs=52)
json.dump(pics,open(out+'.json','w'),indent=1)
print(len(M),'moves',len(pics),'pictures; stars',len(stars))
