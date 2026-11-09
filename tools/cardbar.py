"""Build the Russian cardbar*.png from the Russian bottom-bar buttons.

On the Codex -> Cards tab the game covers the bottom bar with a picture of its left part
(cardbar.png, AUTO off / cardbar2.png, AUTO on; 600x84, cut at x=267 inside TALENTS), so the
scrolling card list can pass under the bar. The buttons in that picture are pasted over with
the Russian ones from pak/assets/data/ru, at the places where the English ones sit.

  python cardbar.py          -> pak/assets/data/ru/cardbar.png, cardbar2.png
"""
import os
import sys

from PIL import Image

sys.path.insert(0, os.path.dirname(__file__))
from retext import ROOT, GAME   # noqa: E402

ORIG = os.path.join(GAME, 'data')
RU = os.path.join(ROOT, 'pak', 'assets', 'data', 'ru')

# picture -> [(button, x, y)]; places found by matching the English buttons in the picture
BARS = {
    'cardbar.png': [('UIbuttons7.png', 20, 24), ('UIbuttonsA1.png', 84, 24),
                    ('UIbuttons1.png', 161, 24), ('UIbuttons2.png', 226, 24)],
    'cardbar2.png': [('UIbuttons6.png', 20, 24), ('UIbuttonsA1.png', 84, 24),
                     ('UIbuttons1.png', 161, 24), ('UIbuttons2.png', 226, 24)],
}


def build(name, buttons):
    src = Image.open(os.path.join(ORIG, name)).convert('RGBA')
    out = src.copy()
    for btn, x, y in buttons:
        en = Image.open(os.path.join(ORIG, btn)).convert('RGBA')
        ru = Image.open(os.path.join(RU, btn)).convert('RGBA')
        assert en.size == ru.size, btn
        # same shape as the English button: the Russian one covers it, the bar ground
        # around the rounded corners stays
        layer = Image.new('RGBA', out.size, (0, 0, 0, 0))
        layer.paste(ru, (x, y))
        out = Image.alpha_composite(out, layer)
    # the picture is cut where the card list ends: keep its own transparent part
    a = src.getchannel('A')
    out.putalpha(Image.composite(out.getchannel('A'), a, a.point(lambda v: 255 if v > 0 else 0)))
    out.save(os.path.join(RU, name), optimize=True)
    return out


if __name__ == '__main__':
    for n, b in BARS.items():
        build(n, b)
        print('ok', n)
