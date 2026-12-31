"""The TallCedar name as text art, for the terminal's header.

Three forms: wide (a 5-row block font, slanted), narrow (a 3-row font, slanted) and one plain line for
consoles without colours or special letters. The terminal's extension reads art.json; `python
terminal/art.py` writes it again, and a test checks that it is up to date.
"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ART_FILE = HERE / 'art.json'

TEAL = '#1FE3DF'     # facts/design-system.md: the app's teal
PURPLE = '#9B6BDB'   # a lighter step of the app's purple (#7A45BD is 3.2 to 1 on near-black; this is 5.1)
NAME = 'TALLCEDAR'
UNDER = 'TERMINAL'
PLAIN = 'TallCedar Terminal - for NHL 24'

# 5 rows, letters 5 wide. '#' is a full block.
BIG = {
    'T': ['#####', '  #  ', '  #  ', '  #  ', '  #  '],
    'A': [' ### ', '#   #', '#####', '#   #', '#   #'],
    'L': ['#    ', '#    ', '#    ', '#    ', '#####'],
    'C': [' ####', '#    ', '#    ', '#    ', ' ####'],
    'E': ['#####', '#    ', '#### ', '#    ', '#####'],
    'D': ['#### ', '#   #', '#   #', '#   #', '#### '],
    'R': ['#### ', '#   #', '#### ', '#  # ', '#   #'],
    'M': ['#   #', '## ##', '# # #', '#   #', '#   #'],
    'I': ['#####', '  #  ', '  #  ', '  #  ', '#####'],
    'N': ['#   #', '##  #', '# # #', '#  ##', '#   #'],
}
# 3 rows, letters 3 wide.
SMALL = {
    'T': ['###', ' # ', ' # '],
    'A': ['###', '###', '# #'],
    'L': ['#  ', '#  ', '###'],
    'C': ['###', '#  ', '###'],
    'E': ['###', '## ', '###'],
    'D': ['## ', '# #', '## '],
    'R': ['## ', '## ', '# #'],
}


def _rows(word, font, gap):
    height = len(next(iter(font.values())))
    rows = []
    for y in range(height):
        rows.append((' ' * gap).join(font[c][y] for c in word).replace('#', '\u2588'))
    # slant: the top row moves furthest right, like italic letters
    return [' ' * (height - 1 - y) + row for y, row in enumerate(rows)]


def _form(lines, under):
    width = max(map(len, lines))
    return {'lines': lines, 'under': under.center(width).rstrip(), 'for_game': 'for NHL 24'.center(width).rstrip(),
            'width': width}


def forms():
    wide = _rows(NAME, BIG, 1)
    narrow = _rows(NAME, SMALL, 1)
    return {
        'teal': TEAL, 'purple': PURPLE,
        'wide': _form(wide, '  '.join(UNDER)),
        'narrow': _form(narrow, ' '.join(UNDER)),
        'plain': PLAIN,
        'for_game': 'for NHL 24',
    }


def write():
    ART_FILE.write_text(json.dumps(forms(), ensure_ascii=False, indent=1) + '\n', encoding='utf-8')


if __name__ == '__main__':
    write()
    for k in ('wide', 'narrow'):
        print('\n'.join(forms()[k]['lines'])); print(forms()[k]['under']); print()
