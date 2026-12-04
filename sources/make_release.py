"""Turn the output of build_font.py into a release: drop private-use glyphs,
write the licence, copyright and version into the font's name table.
usage: python3 make_release.py <built OARECuneiform.ttf> <version, e.g. 1.000> <out .ttf>"""
import sys
from fontTools.ttLib import TTFont
from fontTools import subset

src, version, out = sys.argv[1:4]
f = TTFont(src)
keep = [c for c in f.getBestCmap() if 0x12000 <= c <= 0x1254F]
opts = subset.Options()
opts.name_IDs = ["*"]; opts.name_languages = ["*"]; opts.notdef_outline = True
opts.glyph_names = True; opts.layout_features = ["*"]
s = subset.Subsetter(opts); s.populate(unicodes=keep); s.subset(f)
f["head"].fontRevision = float(version)
names = {
    0: "Copyright 2026 Old Assyrian Research Environment (OARE)",
    1: "OARE Cuneiform",
    2: "Regular",
    3: f"{version};OARE;OARECuneiform-Regular",
    4: "OARE Cuneiform Regular",
    5: f"Version {version}",
    6: "OARECuneiform-Regular",
    13: "This Font Software is licensed under the SIL Open Font License, Version 1.1. "
        "This license is available with a FAQ at: https://openfontlicense.org",
    14: "https://openfontlicense.org",
}
for pid, eid, lid in [(3, 1, 0x409), (1, 0, 0)]:
    for nid, text in names.items():
        f["name"].setName(text, nid, pid, eid, lid)
f.save(out)
print(len(keep), "glyphs ->", out)
