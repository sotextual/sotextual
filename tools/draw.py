"""Draws every picture on this profile. Run: pip install fonttools && python tools/draw.py

To add a project: add it to WORDS, then give it a place in WIDE and TALL where it
crosses another word. The script stops if two words disagree about a square.
"""
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

FONT = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
OUT = Path(__file__).resolve().parent.parent / "assets"
GREEN, INK = "#8ACE00", "#000"

# word: (clue, repo)
WORDS = {
    "shipgate": ("Compares two versions of an AI feature and decides whether the new one can ship.", "shipgate"),
    "probe": ("Reads a chatbot’s rules and looks for replies that break them.", "probe"),
    "trace": ("Checks each action an AI agent takes against a policy before it runs.", "trace"),
    "dogear": ("Paste some writing and get three real books, with a reason for each.", "dogear"),
    "laro": ("A football career game that teaches Tagalog.", "laro"),
    "nak": ("A radio that plays a parent’s recorded messages to their child. Still being built.", "nak-radio"),
    "tusok": ("A Roblox game about running a street-food cart in Manila.", "tusok"),
    "shelomi": ("CS at Fordham, class of ’29.", None),
}
# word: (column, row, runs down)
WIDE = {"shipgate": (6, 1, 0), "probe": (4, 5, 0), "trace": (2, 3, 0), "dogear": (10, 3, 0), "laro": (11, 0, 1),
        "nak": (0, 7, 0), "tusok": (2, 3, 1), "shelomi": (6, 1, 1)}
TALL = {"shipgate": (0, 6, 0), "probe": (3, 6, 1), "trace": (7, 2, 1), "dogear": (0, 10, 0), "laro": (2, 3, 0),
        "nak": (5, 5, 1), "tusok": (0, 4, 1), "shelomi": (2, 0, 1)}

font = TTFont(FONT)
glyphs, cmap, upm = font.getGlyphSet(), font.getBestCmap(), font["head"].unitsPerEm


def width(text, size, squash=1.0, track=0.0):
    return sum(glyphs[cmap[ord(c)]].width * size / upm * squash + track * size for c in text)


def text(s, x, y, size, squash=1.0, track=0.0):
    """Letters as outlines, so they look the same on every computer."""
    d = []
    for c in s:
        g = glyphs[cmap[ord(c)]]
        pen = SVGPathPen(glyphs, ntos=lambda v: f"{v:.1f}".rstrip("0").rstrip("."))
        k = size / upm
        g.draw(TransformPen(pen, (k * squash, 0, 0, -k, x, y)))
        d.append(pen.getCommands())
        x += g.width * k * squash + track * size
    return "".join(d)


def wrap(s, size, limit):
    lines = [""]
    for w in s.split():
        t = (lines[-1] + " " + w).strip()
        if width(t, size) > limit:
            lines.append(w)
        else:
            lines[-1] = t
    return lines


def numbering(layout):
    """Checks that crossing words agree, then numbers the squares like a printed crossword."""
    grid = {}
    for w, (x, y, down) in layout.items():
        for i, c in enumerate(w):
            p = (x, y + i) if down else (x + i, y)
            assert grid.setdefault(p, c) == c, f"{w} clashes at {p}"
    starts = sorted({(y, x) for x, y, _ in layout.values()})
    return grid, {w: starts.index((y, x)) + 1 for w, (x, y, _) in layout.items()}


def letter(c, x, y, cell):
    s = cell * 0.82
    return text(c, x + (cell - width(c, s, 0.78)) / 2, y + cell * 0.72, s, 0.78)


def square(p, cell, oy=0):
    return f"M{p[0] * cell} {p[1] * cell + oy}h{cell}v{cell}h-{cell}z"


def svg(w, h, title, body, css=""):
    blur = '<filter id="b" x="-5%" y="-5%" width="110%" height="110%"><feGaussianBlur stdDeviation=".9"/></filter>'
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img">'
            f"<title>{title}</title>{f'<style>{css}</style>' if css else ''}<defs>{blur}</defs>{body}</svg>\n")


def header(layout, cols, rows, cell, name_at, name_size, clue_at, clue_size, clue_width, top=0, bottom=0):
    grid, num = numbering(layout)
    W, H = cols * cell, rows * cell + top + bottom
    order = [w for w in WORDS if w != "shelomi"] + ["shelomi"]
    step, total = 2.6, 2.6 * len(order)
    starts = {(x, y): num[w] for w, (x, y, _) in layout.items()}
    b = [f'<path fill="{GREEN}" d="M0 0h{W}v{H}H0z"/>']
    b.append(f'<path fill="none" stroke="{INK}" stroke-width="2" d="{"".join(square(p, cell, top) for p in grid)}"/>')
    b.append(f'<path filter="url(#b)" d="{"".join(letter(c, x * cell, y * cell + top, cell) for (x, y), c in grid.items())}"/>')
    b.append(f'<path d="{"".join(text(str(n), x * cell + cell * .07, y * cell + top + cell * .22, cell * .19) for (x, y), n in starts.items())}"/>')
    nx, ny = name_at
    lines = "".join(text(l, nx, ny + i * name_size * .92, name_size, .78, -.03) for i, l in enumerate(["shelomi", "domingo"]))
    b.append(f'<path filter="url(#b)" d="{lines}"/>')
    css = []
    # each word lights up once with its clue, then the puzzle rests on the last one
    for i, w in enumerate(order):
        x, y, down = layout[w]
        cells = [(x, y + j) if down else (x + j, y) for j in range(len(w))]
        a, z = 100 * i / len(order), 100 * (i + 1) / len(order)
        if w == order[-1]:
            css.append(f"@keyframes k{i}{{0%,{a - .01:.2f}%{{opacity:0}}{a:.2f}%,100%{{opacity:1}}}}")
        else:
            css.append(f"#w{i}{{opacity:0}}@keyframes k{i}{{0%,{max(a - .01, 0):.2f}%{{opacity:{0 if i else 1}}}{a:.2f}%,{z - .01:.2f}%{{opacity:1}}{z:.2f}%,100%{{opacity:0}}}}")
        css.append(f"@media(prefers-reduced-motion:no-preference){{#w{i}{{animation:k{i} {total:.1f}s both}}}}")
        g = [f'<path stroke="{INK}" stroke-width="2" d="{"".join(square(p, cell, top) for p in cells)}"/>']
        inner = "".join(f"M{p[0] * cell} {p[1] * cell + top}{f'h{cell}' if down else f'v{cell}'}" for p in cells[1:])
        g.append(f'<path fill="none" stroke="{GREEN}" stroke-width="1.5" d="{inner}"/>')
        g.append(f'<path fill="{GREEN}" filter="url(#b)" d="{"".join(letter(c, p[0] * cell, p[1] * cell + top, cell) for c, p in zip(w, cells))}"/>')
        g.append(f'<path fill="{GREEN}" d="{"".join(text(str(starts[p]), p[0] * cell + cell * .07, p[1] * cell + top + cell * .22, cell * .19) for p in cells if p in starts)}"/>')
        cx, cy = clue_at
        label = f"{num[w]} {'Down' if down else 'Across'}"
        d = text(label, cx, cy, clue_size * .72)
        for j, l in enumerate(wrap(WORDS[w][0], clue_size, clue_width)):
            d += text(l, cx, cy + clue_size * 1.25 * (j + 1), clue_size, 1, -.01)
        g.append(f'<path d="{d}"/>')
        b.append(f'<g id="w{i}">{"".join(g)}</g>')
    return svg(W, H, "Shelomi Domingo. A crossword of projects.", "".join(b), "".join(css))


def strip(w, cell=48):
    b = f'<path fill="{GREEN}" stroke="{INK}" stroke-width="2" d="{"".join(square((i, 0), cell, 1) for i in range(len(w)))}"/>'
    b += f'<path filter="url(#b)" d="{"".join(letter(c, i * cell, 1, cell) for i, c in enumerate(w))}"/>'
    b = f'<g transform="translate(1 0)">{b}</g>'
    return svg(len(w) * cell + 2, cell + 2, w, b).replace('stdDeviation=".9"', 'stdDeviation=".45"')


def banner(w):
    """The top of a project's own README: its name in squares, its clue underneath."""
    W, cell = 1280, 128
    b = f'<path fill="{GREEN}" d="M0 0h{W}v320H0z"/>'
    b += f'<path fill="none" stroke="{INK}" stroke-width="2" d="{"".join(square((i, 0), cell, 0) for i in range(10))}"/>'
    b += f'<path d="{"".join(square((i, 0), cell, 0) for i in range(len(w)))}"/>'
    b += f'<path stroke="{GREEN}" stroke-width="1.5" d="{"".join(f"M{i * cell} 0v{cell}" for i in range(1, len(w)))}"/>'
    b += f'<path fill="{GREEN}" filter="url(#b)" d="{"".join(letter(c, i * cell, 0, cell) for i, c in enumerate(w))}"/>'
    lines = wrap(WORDS[w][0], 44, W - 80)
    b += f'<path d="{"".join(text(l, 40, 208 + 56 * i, 44, 1, -.01) for i, l in enumerate(lines))}"/>'
    return svg(W, 320, w, b)


if __name__ == "__main__":
    (OUT / "words").mkdir(parents=True, exist_ok=True)
    (OUT / "banners").mkdir(exist_ok=True)
    (OUT / "header.svg").write_text(header(WIDE, 16, 8, 80, (34, 92), 84, (596, 536), 31, 660))
    (OUT / "header-phone.svg").write_text(header(TALL, 8, 11, 80, (24, 84), 84, (24, 1150), 34, 590, top=200, bottom=230))
    for w, (_, repo) in WORDS.items():
        if repo:
            (OUT / "words" / f"{w}.svg").write_text(strip(w))
            (OUT / "banners" / f"{repo}.svg").write_text(banner(w))
