#!/usr/bin/env python3
"""Check that every local link, asset, and fragment in the generated site resolves."""
from html.parser import HTMLParser
from pathlib import Path
import sys
from urllib.parse import urlsplit, unquote
ROOT=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else Path(__file__).resolve().parent/'docs'
class Parser(HTMLParser):
    def __init__(self, path):
        super().__init__(); self.ids=set(); self.refs=[]; self.feed(path.read_text(encoding='utf-8'))
    def handle_starttag(self,tag,attrs):
        data=dict(attrs)
        if 'id' in data:self.ids.add(data['id'])
        for attr in ('src','href'):
            if attr in data:self.refs.append(data[attr])
pages={p.resolve():Parser(p) for p in ROOT.rglob('*.html')}
errors=[]
for required in ("index.html","projects/index.html","about/index.html","skills/index.html"):
    if not (ROOT/required).is_file():errors.append(f"Missing required page: {required}")
for p,doc in pages.items():
    for ref in doc.refs:
        u=urlsplit(ref)
        if u.scheme or u.netloc:continue
        if u.path.startswith('/'):errors.append(f'{p.name}: nonportable absolute path {ref}');continue
        target=(p.parent/unquote(u.path)).resolve() if u.path else p
        if target.is_dir():target=target/'index.html'
        if not target.is_file():errors.append(f'{p.relative_to(ROOT)}: missing {ref}')
        elif u.fragment and target in pages and unquote(u.fragment) not in pages[target].ids:errors.append(f'{p.relative_to(ROOT)}: missing anchor {ref}')
if errors:raise SystemExit('\n'.join(errors))
print(f'PASS: all local references and fragments across {len(pages)} HTML pages.')
