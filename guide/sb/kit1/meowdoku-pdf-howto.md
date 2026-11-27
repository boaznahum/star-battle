# Making the full guide PDF (the built-in export keeps only the first 32 pictures)

Script: claude/meowdoku_make_pdf.py. Pictures: Meowdoku_pictures.zip (sent to Boaz 2026-11-21), one PNG per doc picture, named <blob id>.png.

Steps in a new session:
1. Boaz attaches Meowdoku_pictures.zip. Unzip it to pics/.
2. Export the doc as HTML: Claude Docs export, container {kind: project, id: K7hLs9i94iVW5QebHUGJ9V}, file = tab id 039c6402-148d, format html. The result is large and gets saved to a file; it is a JSON list, item [1] holds JSON whose data.bytes_b64 is the HTML. Decode it and save it as export.html.
3. Run `python3 -I meowdoku_make_pdf.py out.pdf` (needs google-chrome). It replaces every <img src="blob/..."> with pics/<id>.png and lists the missing ones.
4. For pictures added after the zip: read the blob in Docs (read ref {object: blob, id}, or batch [{verb: read, ref: ...}]) to get its asset id, then use claude-artifacts read_asset (slug 92b3d208-b19c-49d5-969a-3674e7582058), base64-decode it and save it as pics/<id>.png. Add these to the zip for next time.
5. Check: `pdfimages -list out.pdf | wc -l` should match the number of <img> tags. The 2026-11-21 run had 141 pictures and 139 pages, and took about 3 minutes.
