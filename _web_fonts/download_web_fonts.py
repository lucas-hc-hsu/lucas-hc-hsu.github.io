#!/usr/bin/env python3
"""Download the web fonts of `font_scheme: newspaper` into the repository, so the
site serves them itself instead of loading them from Google Fonts.

It asks the Google Fonts CSS2 API for the four families the scheme uses, keeps the
latin and latin-ext subsets (the site's text is all latin; latin-ext covers accented
author names), and writes

    assets/fonts/<family>/<family>-<normal|italic>-<subset>.woff2   variable fonts
    assets/fonts/<family>/OFL.txt                                   each family's licence
    _sass/_font-scheme-newspaper-font-faces.scss                    the @font-face rules

Every family is under the SIL Open Font License 1.1, which allows bundling the fonts
with the site as long as the licence goes with them; OFL.txt comes from the
google/fonts repository. The files are variable fonts: one file per style and subset
covers every weight (and the optical-size axis of Newsreader and Source Serif 4).

Run it again only to change the families, the axes or the subsets:

    python3 _web_fonts/download_web_fonts.py
"""
import os, re, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
FONTS = os.path.join(REPO, 'assets', 'fonts')
FACES_SCSS = os.path.join(REPO, '_sass', '_font-scheme-newspaper-font-faces.scss')

# The same query the font preview produced on 2026-12-12.
CSS2_URL = ('https://fonts.googleapis.com/css2?'
            'family=Newsreader:ital,opsz,wght@0,6..72,200..800;1,6..72,200..800'
            '&family=Crimson+Pro:ital,wght@0,200..900;1,200..900'
            '&family=Source+Serif+4:ital,opsz,wght@0,8..60,200..900;1,8..60,200..900'
            '&family=EB+Garamond:ital,wght@0,400..800;1,400..800'
            '&display=swap')
# Family name -> its folder in github.com/google/fonts, where OFL.txt lives.
LICENCE_FOLDERS = {'Newsreader': 'newsreader', 'Crimson Pro': 'crimsonpro',
                   'Source Serif 4': 'sourceserif4', 'EB Garamond': 'ebgaramond'}
SUBSETS = ('latin', 'latin-ext')
# Google Fonts picks the font format from the user agent; a current browser gets woff2.
USER_AGENT = 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36'


def fetch(url):
    request = urllib.request.Request(url, headers={'User-Agent': USER_AGENT})
    with urllib.request.urlopen(request, timeout=60) as response:
        return response.read()


def slug(family):
    return family.lower().replace(' ', '-')


def main():
    css = fetch(CSS2_URL).decode('utf-8')
    faces = re.findall(r'/\* ([a-z-]+) \*/\s*@font-face \{(.*?)\}', css, re.S)
    rules, total = [], 0
    for subset, block in faces:
        if subset not in SUBSETS:
            continue
        field = lambda name: re.search(name + r':\s*([^;]+);', block).group(1).strip()
        family = field('font-family').strip("'")
        style, weight, ranges = field('font-style'), field('font-weight'), field('unicode-range')
        url = re.search(r'url\((https://[^)]+\.woff2)\)', block).group(1)
        name = f'{slug(family)}-{style}-{subset}.woff2'
        os.makedirs(os.path.join(FONTS, slug(family)), exist_ok=True)
        data = fetch(url)
        open(os.path.join(FONTS, slug(family), name), 'wb').write(data)
        total += len(data)
        print(f'{slug(family)}/{name}  {len(data) / 1024:.0f} KB')
        rules.append(f'/* {family}, {style}, {subset} */\n'
                     f'@font-face {{\n'
                     f'  font-family: "{family}";\n'
                     f'  font-style: {style};\n'
                     f'  font-weight: {weight};\n'
                     f'  font-display: swap;\n'
                     f'  src: url("../fonts/{slug(family)}/{name}") format("woff2");\n'
                     f'  unicode-range: {ranges};\n'
                     f'}}\n')
    for family, folder in LICENCE_FOLDERS.items():
        licence = fetch(f'https://raw.githubusercontent.com/google/fonts/main/ofl/{folder}/OFL.txt')
        open(os.path.join(FONTS, slug(family), 'OFL.txt'), 'wb').write(licence)
    header = ('/* Written by _web_fonts/download_web_fonts.py; edit that script, not this file.\n'
              '   The fonts of font_scheme: newspaper, served from assets/fonts/ (latin and\n'
              '   latin-ext subsets of the variable fonts; each family\'s licence is beside it).\n'
              '   A browser downloads a file only when the page has text in its unicode-range. */\n\n')
    open(FACES_SCSS, 'w').write(header + '\n'.join(rules))
    print(f'{len(rules)} faces, {total / 1024:.0f} KB of fonts; wrote {os.path.relpath(FACES_SCSS, REPO)}')


if __name__ == '__main__':
    main()
