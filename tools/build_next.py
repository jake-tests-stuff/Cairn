"""Builds next/index.html (the preview) from index.html. Run it after every change to index.html:
   python3 tools/build_next.py
The preview's own screens live in next/next.js and next/next.css. index.html is never modified."""
import re, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
s = (root / 'index.html').read_text()
def rep(old, new):
    global s
    assert s.count(old) == 1, (old, s.count(old))
    s = s.replace(old, new)
rep('<title>Cairn Ascent</title>', '<title>Cairn Ascent Preview</title>')
rep('content="Cairn Ascent">', 'content="Ascent New">')
rep('<meta name="theme-color" content="#14120F">', '<meta name="theme-color" content="#1b1d1b">')
rep('<script src="cairn-db.js"></script>', '<link href="https://fonts.googleapis.com/css2?family=Anybody:wdth,wght@75..125,500..900&display=swap" rel="stylesheet">\n<link rel="stylesheet" href="next.css">\n<script src="../cairn-db.js"></script>')
v = re.search(r'App version v(\d+)', s).group(1)
rep('App version v' + v, 'Preview 3, built on v' + v)
rep('</body>', '<script src="next.js"></script>\n</body>')
(root / 'next' / 'index.html').write_text(s)
print('next/index.html built from v' + v)
