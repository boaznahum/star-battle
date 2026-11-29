GRID = ["AAAAABBCCDDDDDD","AAAAAABCCCDDDDD","AAAAAABCCCDDDDD","EAAAAABFFCDDGGD","EEAABBBFFFDGGGD",
        "EAAAAAFFFFFGHHD","EEAAIIIFFFGGHHD","EEEAIFFFFHHHHHJ","KEEAIIIHHHHHHJJ","KEKKKLIIIMJJJJJ",
        "KKKNNLLIMMJOOOJ","KNNNNNLLMOJOOOJ","NNNNNNLLMOOOOOO","NNNNNLLLMOOOOOO","NNNNNLLOOOOOOOO"]
M = """1:5. 6* 7.|2:3. 5. 6. 7. 9.|3:5. 6. 9. 11.|4:4. 5. 6. 8. 9. 11. 12. 13. 15.|5:4. 5* 6. 11. 12* 13. 15.|6:4. 5. 6. 11. 12. 13.|7:4. 5* 6.|8:4. 5. 6. 11. 12.|9:2. 4. 5* 6. 9. 10. 11.|10:2. 4. 5. 6. 7. 9. 10* 11.|11:2. 4. 5. 6* 7. 8. 9. 10. 11.|12:2. 5. 6. 7. 8. 9* 10.|13:5. 6. 7* 8. 9. 10.|14:5. 6. 7. 8. 9* 10.|15:5. 6* 7. 8. 9. 10."""
STARS, XS = [], []
for part in M.split('|'):
    r, rest = part.split(':')
    for t in rest.split():
        (STARS if t[-1] == '*' else XS).append((int(r) - 1, int(t[:-1]) - 1))
