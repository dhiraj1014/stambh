# Stambh

Stambh (स्तंभ, "pillar") is a tall, condensed display typeface with one even stroke, round ends and a low waist. It is made for headlines, posters, cards and signs rather than body text.

![Stambh specimen](docs/stambh-specimen.png)

## Font

This project contains **Stambh Regular**, with capitals and lowercase. The `fonts` folder has a TTF for desktop use and a WOFF2 for the web. Open `docs/specimen.html` to type in it.

Stambh Bold and Stambh Caps are separate commercial fonts. They are not part of this project or covered by its licence.

Stambh covers Western and Central European languages, Turkish and the Baltic languages, plus $ € £ ¥ and ₹. It has no Devanagari letters.

## Design

- Upper to lower split of 2:1: middle bars and joints sit at one third of the capital height.
- Standard capitals are 9:2, height to width.
- Lowercase letters are two thirds of the capital height.

## Source

The editable source is `sources/Stambh-Regular.ufo`, which opens in most font editors. To build the TTF:

```sh
pip install fontmake
fontmake -u sources/Stambh-Regular.ufo -o ttf --keep-overlaps
```

## Credits

The design started from hand lettering by abhaycalligraphy. Eight capitals (A, C, H, I, M, R, S, T) follow that lettering; the other characters were drawn to match.

## Licence

Copyright 2026 Dhiraj Kumar.

Stambh is licensed under the [SIL Open Font License, Version 1.1](OFL.txt). You may use, change and share it, including in commercial work. The font files may not be sold on their own, and changed versions need a different name, because "Stambh" is a Reserved Font Name.
