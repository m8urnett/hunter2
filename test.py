"""Run after build.py. Requires Pillow with RAQM support."""
import base64
import re
from pathlib import Path
from PIL import ImageFont

root = Path(__file__).resolve().parent
html = (root / 'demo/index.html').read_text(encoding='utf8')
embedded = re.findall('base64,([^)]*)', html)
assert len(embedded) == 2 and '<script' not in html
for index, name in enumerate(['Hunter2', 'HunterTwoPeekSmooth']):
    path = root / 'fonts' / (name + '.ttf')
    assert base64.b64decode(embedded[index], validate=True) == path.read_bytes()
    font = ImageFont.truetype(str(path), 48, layout_engine=ImageFont.Layout.RAQM)
    def render(text):
        return bytes(font.getmask(text))
    assert render('hunter2') != render('Hunter2')
    assert render('hunter2hunter2') != render('Hunter2Hunter2')
    assert render('hunter2') == bytes(font.getmask('hunter2', features=['liga', '-calt', '-rlig']))
    assert (render('hunter') != render('huntet')) == bool(index)
    if not index:
        assert font.getname()[0] == 'Hunter2'
        assert render('Hunter2') == render('*******')
        assert render('xhunter2x') == render('*hunter2*') != render('*********')
    print(name, 'passed')
