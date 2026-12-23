# Stambh

Stambh (स्तंभ, "pillar") is a tall, condensed display typeface with one even stroke, round ends and a low waist. It is made for headlines, posters, cards and signs rather than body text.

![Stambh specimen](documentation/stambh-specimen.png)

## Fonts

| Family | Styles | Letters |
|---|---|---|
| **Stambh** | Regular, Bold | Capitals and lowercase |
| **Stambh Caps** | Regular, Bold | All capitals |

![All four styles](documentation/stambh-styles.png)

Use the TTF files in `fonts/ttf` on a computer and the WOFF2 files in `fonts/webfonts` on a website. Open `documentation/specimen.html` to type in the fonts.

Stambh covers Western and Central European languages, Turkish and the Baltic languages, plus $ € £ ¥ and ₹. It has no Devanagari letters.

## Design

- Upper to lower split of 2:1: middle bars and joints sit at one third of the capital height.
- Standard capitals are 9:2, height to width.
- Lowercase letters are two thirds of the capital height.

## Source

`sources/build_font.py` draws all four fonts. To build them, run this from the project folder:

```sh
pip install -r requirements.txt
python sources/build_font.py
python sources/build_font.py --bold
python sources/build_font.py --caps
python sources/build_font.py --caps --bold
```

The `.ufo` files in `sources` are copies of the finished fonts for use in a font editor.

## Credits

The design started from hand lettering by abhaycalligraphy. Eight capitals (A, C, H, I, M, R, S, T) follow that lettering; the other characters were drawn to match.

## Licence

Copyright 2026 The Stambh Project Authors, listed in [AUTHORS.txt](AUTHORS.txt).

All Stambh fonts are licensed under the [SIL Open Font License, Version 1.1](OFL.txt). You may use, change and share them, including in commercial work. The font files may not be sold on their own.
