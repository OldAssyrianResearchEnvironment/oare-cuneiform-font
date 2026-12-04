"""Build the OARE Old Assyrian cuneiform font from the sign list's traced drawings.
usage: build_font.py <svg dir> <oare_signlist.csv> <out dir>
Glyphs sit at the Unicode points in sign.font_code. A sign whose font_code is a sequence gets a
private-use point listed in coverage.json."""
import sys, os, re, csv, json
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.recordingPen import RecordingPen
from fontTools.pens.reverseContourPen import ReverseContourPen
from fontTools.pens.areaPen import AreaPen
from fontTools.svgLib.path import parse_path
svgdir, csvp, out = sys.argv[1:4]
UPM, H, DESC, PAD = 1000, 371.0, 180, 40
s = UPM / H
rows = list(csv.DictReader(open(csvp, encoding='utf-8-sig')))
glyphs, cmap, adv, ligs, report = {}, {}, {}, [], []
def empty():
    return TTGlyphPen(None).glyph()
order = ['.notdef']; glyphs['.notdef'] = empty(); adv['.notdef'] = (500, 0)
used = {}
for r in rows:
    img, code = (r['image_file'] or '').strip(), (r['font_code'] or '').strip()
    if not img: continue
    svg = os.path.join(svgdir, os.path.splitext(img)[0] + '.svg')
    if not os.path.exists(svg): report.append((r['name'], r['mzl'], 'no drawing file')); continue
    try: cps = [int(c, 16) for c in code.split('+')] if code else []
    except ValueError: cps = []
    if not cps or any(c < 0x12000 for c in cps): report.append((r['name'], r['mzl'], 'no usable font_code: %r' % code)); continue
    key = tuple(cps)
    if key in used: report.append((r['name'], r['mzl'], 'same font_code as ' + used[key])); continue
    used[key] = r['name']
    x = open(svg, encoding='utf-8').read()
    w = float(re.search(r'viewBox="0 0 ([\d.]+) ', x).group(1))
    gname = 'oa_' + '_'.join('%X' % c for c in cps)
    tp = TTGlyphPen(None)
    qp = Cu2QuPen(tp, 1.0, reverse_direction=False)
    # flip y, scale to the em, drop below the baseline a little
    pen = TransformPen(qp, (s, 0, 0, -s, PAD, H * s - DESC))
    for d in re.findall(r'<path[^>]* d="([^"]+)"', x): parse_path(d, pen)
    glyphs[gname] = tp.glyph(); adv[gname] = (round(w * s) + 2 * PAD, 0); order.append(gname)
    if len(cps) == 1: cmap[cps[0]] = gname
    else: ligs.append((cps, gname))
# a sign written as a sequence of points gets a private-use point (E000 up); the page swaps the sequence for it.
# (An OpenType ligature would need drawings for the component points too, and browsers drop ligatures when letters are spaced.)
pua = {}
for i, (cps, g) in enumerate(sorted(ligs)):
    cmap[0xE000 + i] = g; pua['+'.join('%X' % c for c in cps)] = '%X' % (0xE000 + i)
fb = FontBuilder(UPM, isTTF=True)
fb.setupGlyphOrder(order); fb.setupCharacterMap(cmap); fb.setupGlyf(glyphs); fb.setupHorizontalMetrics(adv)
fb.setupHorizontalHeader(ascent=UPM - DESC, descent=-DESC)
fb.setupNameTable({'familyName': 'OARE Cuneiform', 'styleName': 'Regular'})
fb.setupOS2(sTypoAscender=UPM - DESC, sTypoDescender=-DESC, usWinAscent=UPM - DESC, usWinDescent=DESC)
fb.setupPost()
os.makedirs(out, exist_ok=True)
fb.save(os.path.join(out, 'OARECuneiform.ttf'))
json.dump({'single': sorted('%X' % c for c, g in cmap.items() if g.startswith('oa_') and c >= 0x12000), 'sequences': pua}, open(os.path.join(out, 'coverage.json'), 'w'))
with open(os.path.join(out, 'not_in_font.tsv'), 'w', encoding='utf-8') as f:
    f.write('sign\tmzl\treason\n'); [f.write('\t'.join(map(str, r)) + '\n') for r in report]
print('glyphs', len(order) - 1, '| single', len([g for g in cmap.values() if g.startswith('oa_')]), '| sequences', len(ligs), '| skipped', len(report))
