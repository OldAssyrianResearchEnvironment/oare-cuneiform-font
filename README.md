# OARE Cuneiform

An Old Assyrian cuneiform font from the Old Assyrian Research Environment (OARE). Its sign forms follow the Old Assyrian script of the Kültepe (Kanesh) tablets, not the later Neo-Assyrian forms most cuneiform fonts use.

![The 20 most frequent signs in OARE's texts](specimen.png)

**Version 1.000** · December 2026 · [SIL Open Font License 1.1](OFL.txt)

Its glyphs are Edward Stratford's sign drawings for OARE (2021), also published as [OAsigns](https://github.com/OldAssyrianResearchEnvironment/OAsigns).

## Coverage

- **188 signs**, each at its standard Unicode code point in the Cuneiform block (U+12000 to U+123FF).
- Together they write **99.2%** of all signs written in OARE's texts. Counting multi-sign values (such as U-DAR, SIG₅, SIPA) shown as their separate parts, it is 99.8%.
- [MISSING_SIGNS.tsv](MISSING_SIGNS.tsv) lists the 67 signs used in OARE's texts that version 1.000 doesn't draw as one glyph, with how often each occurs:
  - 46 signs with no drawing yet. None occurs more than 6 times in OARE's texts.
  - 21 sign sequences (two Unicode characters for one sign). 14 of them show as their separate parts in OARE forms. In the other 7, one part has no drawing yet.
- No private-use code points are used. Text written with this font is ordinary Unicode cuneiform, and it reads correctly in any other cuneiform font.

For signs this font doesn't have, list a fallback after it, for example:

```css
font-family: "OARE Cuneiform", "Santakku", "Noto Sans Cuneiform", sans-serif;
```

## Files

| File | What it is |
| --- | --- |
| `fonts/OARECuneiform.ttf` | The font |
| `OFL.txt` | The licence |
| `FONTLOG.txt` | Where the font comes from, and its changes |
| `MISSING_SIGNS.tsv` | Signs used in OARE's texts that aren't in this version yet |
| `sources/build_font.py` | Builds the font from the sign drawings |
| `sources/make_release.py` | Makes a release from that build: licence, version, no private-use glyphs |

## Stability

Future versions will add signs. They won't move a sign to another code point, and they won't redraw an existing sign without saying so in FONTLOG.txt. Text and pages that use this font now keep working.

## Licence

Copyright 2026 Old Assyrian Research Environment (OARE). Licensed under the [SIL Open Font License, Version 1.1](OFL.txt). You may use, embed, modify and redistribute the font, including commercially, but may not sell the font by itself. Modified versions must keep this licence. There is no Reserved Font Name.
