"""Run after build.py. Verifies demo embedding, font metadata, outlines, and OpenType shaping."""
import base64
import re
from pathlib import Path
import uharfbuzz as hb
from fontTools.ttLib import TTFont

root = Path(__file__).resolve().parent
html = (root / 'demo/index.html').read_text(encoding='utf-8')
embedded = re.findall(r'base64,([^)]*)', html)
assert len(embedded) == 2 and '<script' not in html

for index, name in enumerate(['Hunter2', 'Hunter2Peek']):
    path = root / 'fonts' / (name + '.ttf')
    raw = path.read_bytes()
    assert base64.b64decode(embedded[index], validate=True) == raw

    tt = TTFont(path)
    expected_version = f'Version {tt["head"].fontRevision:.3f}'
    for rec in tt['name'].names:
        if rec.nameID == 1:
            assert rec.toUnicode() == name
        elif rec.nameID == 5:
            assert rec.toUnicode() == expected_version
        elif rec.nameID == 6:
            assert rec.toUnicode() == f'{name}-Regular'

    def outline(glyph_name):
        g = tt['glyf'][glyph_name]
        return (tuple(g.coordinates), tuple(g.endPtsOfContours), bytes(g.flags))

    star_outline = outline('asterisk')
    hb_font = hb.Font(hb.Face(hb.Blob.from_file_path(str(path))))

    def shape(text, features=None):
        buf = hb.Buffer()
        buf.add_str(text)
        buf.guess_segment_properties()
        hb.shape(hb_font, buf, features)
        return [hb_font.glyph_to_string(i.codepoint) for i in buf.glyph_infos]

    assert shape('hunter2') == ['reveal']
    assert shape('hunter2hunter2') == ['reveal', 'reveal']
    assert shape('hunter2', {'liga': True, 'calt': False, 'rlig': False}) == ['reveal']
    assert shape('Hunter2') != ['reveal']

    if not index:
        assert all(outline(g) == star_outline for g in shape('Hunter2'))
        assert shape('xhunter2x') == ['uni0078', 'reveal', 'uni0078']
        assert outline('uni0078') == star_outline != outline('reveal')
        assert [outline(g) for g in shape('hunter')] == [outline(g) for g in shape('huntet')]
    else:
        assert shape('hunter')[-1] == 'tail114'
        assert shape('huntet')[-1] == 'tail116'
        assert outline('tail114') != outline('tail116')
        peek_upper = shape('Hunter2')
        assert peek_upper[-1] == 'tail50'
        assert all(outline(g) == star_outline for g in peek_upper[:-1])
        assert shape('xhunter2x') == ['uni0078', 'reveal', 'tail120']

    print(name, 'passed')
