"""Recompile the editable TTX sources, then embed both fonts in the offline demo."""
from base64 import b64encode
from math import cos, pi, sin
from pathlib import Path
from fontTools.feaLib.builder import addOpenTypeFeatures
from fontTools.pens.recordingPen import DecomposingRecordingPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.ttLib import TTFont, newTable

ROOT = Path(__file__).resolve().parent
folder = ROOT / 'src'
dm = TTFont(folder / 'DMMono_400Regular.ttf')
source = dm.getGlyphSet()


def draw(text):
    """Center each source glyph in a fixed 600-unit cell."""
    p = TTGlyphPen(None)
    for i, c in enumerate(text):
        glyph = dm.getBestCmap()[ord(c)]
        scale = 1000 / dm['head'].unitsPerEm
        rec = DecomposingRecordingPen(source)
        source[glyph].draw(rec)
        rec.replay(TransformPen(p, (scale, 0, 0, scale, 600 * i + 300 - source[glyph].width * scale / 2, 0)))
    return p.glyph()


def star():
    """Draw six arms with rounded tips using quadratic curves."""
    p = TTGlyphPen(None)
    for i in range(6):
        a = -pi * i / 3

        def pt(x, y):
            return (round(300 + x * cos(a) - y * sin(a)), round(347 + x * sin(a) + y * cos(a)))
        (p.moveTo if not i else p.lineTo)(pt(-34, 171))
        p.qCurveTo(pt(-34, 205), pt(0, 205))
        p.qCurveTo(pt(34, 205), pt(34, 171))
        p.lineTo(pt(34, 59))
    p.closePath()
    return p.glyph()


def generate_outlines(f):
    """Build masks, the full-word ligature and optional single-character previews."""
    f['glyf'] = newTable('glyf')
    f['glyf'].glyphs = {}
    f['glyf'].glyphOrder = f.getGlyphOrder()
    for n in f.getGlyphOrder():
        if n == 'reveal':
            g = draw('hunter2')
        elif n.startswith('show'):
            g = draw(n[-1])
        elif n.startswith('tail'):
            g = draw(chr(int(n[4:])))
        else:
            g = star()
        f['glyf'][n] = g
        g.recalcBounds(f['glyf'])
        f['hmtx'][n] = (f['hmtx'][n][0], g.xMin)


def build():
    for out_dir in ('fonts', 'demo'):
        (ROOT / out_dir).mkdir(exist_ok=True)
    html = (ROOT / 'src/demo.html').read_text(encoding='utf-8')
    for name, placeholder in [('Hunter2', '@HunterTwo@'),
                              ('Hunter2Peek', '@HunterTwoPeek@')]:
        font = TTFont(recalcTimestamp=False)
        font.importXML(str(ROOT / 'src' / (name + '.ttx')))
        generate_outlines(font)
        addOpenTypeFeatures(font, str(ROOT / 'src' / (name + '.fea')))
        # TTX trims the final newline from the embedded license.
        for record in font['name'].names:
            if record.nameID == 13:
                record.string = record.toUnicode().rstrip('\n') + '\n'
        output = ROOT / 'fonts' / (name + '.ttf')
        font.save(str(output))
        print(f'Built {output.relative_to(ROOT).as_posix()} (v{font["head"].fontRevision:.3f})')
        if html.count(placeholder) != 1:
            raise ValueError(f'Missing or duplicated template marker {placeholder}')
        html = html.replace(placeholder, b64encode(output.read_bytes()).decode('ascii'))
    (ROOT / 'demo/index.html').write_bytes(html.encode('utf-8'))
    print('Built demo/index.html')


if __name__ == '__main__':
    build()
