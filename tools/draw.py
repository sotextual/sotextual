"""Draws every picture on this profile. Run: pip install fonttools && python tools/draw.py

To add a project: add it to WORDS, then give it a place in WIDE and TALL where it
crosses another word. The script stops if two words disagree about a square.
"""
import json
import random
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

FONTS = "/usr/share/fonts/truetype/liberation/"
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

font = TTFont(FONTS + "LiberationSans-Regular.ttf")
mono = TTFont(FONTS + "LiberationMono-Regular.ttf")
glyphs, cmap, upm = font.getGlyphSet(), font.getBestCmap(), font["head"].unitsPerEm


# The hidden word: after the clues, these letters light up one by one across the grid.
HIDDEN, HIDDEN_CLUE = "salamat", "Salamat is Tagalog for thank you."

# Real lines from story_radio/ in the nak-radio repo, wrapped to fit.
CODE = """constexpr const char* kMoments[] = {
    "morning", "homework", "miss you",
    "proud", "story", "song",
    "bedtime", "surprise"};

// move 1/8 of the way to each new reading,
// which hides noise
smooth_ += (raw - smooth_) / 8.0f;
int target = int(smooth_ / width);

> Tuned to surprise""".split("\n")
MOMENTS = ["morning", "homework", "miss you", "proud", "story", "song", "bedtime", "surprise"]
QUOTE = "Back home, it’s already tomorrow, and everyone I love is asleep."


def width(text, size, squash=1.0, track=0.0):
    return sum(glyphs[cmap[ord(c)]].width * size / upm * squash + track * size for c in text)


def text(s, x, y, size, squash=1.0, track=0.0, face=None):
    """Letters as outlines, so they look the same on every computer."""
    d = []
    glyphs, cmap = (face or font).getGlyphSet(), (face or font).getBestCmap()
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
    slot, hidden = 2.1, 6.5
    total = slot * (len(order) - 1) + hidden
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
        a, z = 100 * slot * i / total, 100 * slot * (i + 1) / total
        if w == order[-1]:
            css.append(f"@keyframes k{i}{{0%,99.98%{{opacity:0}}100%{{opacity:1}}}}")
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
    # then the hidden word, spelled out in squares from all over the grid
    left, start = sorted(grid), slot * (len(order) - 1)
    lit = lambda name, t: (f"#{name}{{opacity:0}}@keyframes {name}{{0%,{100 * t / total:.2f}%{{opacity:0}}{100 * t / total + .01:.2f}%,99.97%{{opacity:1}}99.98%,100%{{opacity:0}}}}"
                           f"@media(prefers-reduced-motion:no-preference){{#{name}{{animation:{name} {total:.1f}s both}}}}")
    for i, c in enumerate(HIDDEN):
        p = next(q for q in left if grid[q] == c)
        left.remove(p)
        b.append(f'<g id="h{i}"><path fill="#fff" stroke="{INK}" stroke-width="2" d="{square(p, cell, top)}"/>'
                 f'<path filter="url(#b)" d="{letter(c, p[0] * cell, p[1] * cell + top, cell)}"/></g>')
        css.append(lit(f"h{i}", start + .3 * i + .2))
    d = text("Hidden word", clue_at[0], clue_at[1], clue_size * .72)
    for j, l in enumerate(wrap(HIDDEN_CLUE, clue_size, clue_width)):
        d += text(l, clue_at[0], clue_at[1] + clue_size * 1.25 * (j + 1), clue_size, 1, -.01)
    b.append(f'<path id="hc" d="{d}"/>')
    css.append(lit("hc", start + .3 * len(HIDDEN)))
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


def radio(W, H, cols, size, lead, quote_size, quote_y):
    """Types the radio's code, then runs it: the dial stops on "surprise" and a line of mine plays."""
    typed, tuned, total = 9.0, 13.2, 25.0
    pc = lambda t: f"{100 * t / total:.2f}%"
    css, code, play = [], [], []

    def window(name, a, z=total):
        """Shows something from a to z seconds. The still version keeps whatever lasts to the end."""
        end = "" if z >= total else f"{pc(z)},100%{{opacity:0}}"
        hide = "" if z >= total else f"#{name}{{opacity:0}}"
        css.append(f"{hide}@keyframes {name}{{0%,{pc(max(a - .02, 0))}{{opacity:{0 if a else 1}}}{pc(a)},{pc(z - .02)}{{opacity:1}}{end}}}"
                   f"@media(prefers-reduced-motion:no-preference){{#{name}{{animation:{name} {total}s infinite}}}}")

    # the code, uncovered a letter at a time
    ch = size * .6
    x0, y0 = 40, 40 + size
    letters = sum(len(l.strip()) for l in CODE)
    t, per = .4, (typed - 2.2) / letters
    for i, line in enumerate(CODE):
        n, pad = len(line.strip()), len(line) - len(line.strip())
        if not n:
            continue
        x, y, last = x0 + pad * ch, y0 + i * lead, line.startswith(">")
        t += .5 if last else 0
        code.append(f'<path d="{text(line.strip(), x, y, size, face=mono)}"/>')
        a, z = t, t + n * per
        code.append(f'<g id="c{i}"><path fill="{INK}" d="M{x - 2:.1f} {y - size:.1f}h{n * ch + 6:.1f}v{size * 1.35:.1f}h-{n * ch + 6:.1f}z"/>'
                    f'<path id="u{i}" d="M{x:.1f} {y - size * .85:.1f}h{ch:.1f}v{size * 1.1:.1f}h-{ch:.1f}z"/></g>')
        css.append(f"@keyframes c{i}{{0%,{pc(a)}{{transform:none;animation-timing-function:steps({n})}}{pc(z)},100%{{transform:translateX({n * ch:.1f}px)}}}}"
                   f"@media(prefers-reduced-motion:no-preference){{#c{i}{{animation:c{i} {total}s infinite}}}}")
        window(f"u{i}", a, typed + .5 if last else z)
        t = z

    # the dial
    cw, rh = W / cols, 80
    rows = len(MOMENTS) // cols
    at = lambda i: (i % cols * cw, i // cols * rh)
    name = lambda i: text(MOMENTS[i], at(i)[0] + (cw - width(MOMENTS[i], 27)) / 2, at(i)[1] + 49, 27)
    box = lambda i: f"M{at(i)[0]:.1f} {at(i)[1]}h{cw:.1f}v{rh}h-{cw:.1f}z"
    play.append(f'<path fill="none" stroke="{INK}" stroke-width="2" d="{"".join(map(box, range(8)))}"/><path d="{"".join(map(name, range(8)))}"/>')
    hop = (tuned - typed) / 8
    for i in range(8):
        play.append(f'<g id="m{i}"><path d="{box(i)}"/><path fill="{GREEN}" d="{name(i)}"/></g>')
        window(f"m{i}", typed + hop * i, total if i == 7 else typed + hop * (i + 1))

    # static while it moves, a voice when it stops
    rng, mid, gap = random.Random(29), rows * rh + 74, 16
    bars = int((W - 80) / gap)
    for kind, a, z in (("hiss", typed, tuned), ("voice", tuned, total)):
        g = []
        for i in range(bars):
            h = rng.uniform(4, 34) if kind == "hiss" else 6 + 84 * abs(rng.gauss(0, .33)) * (1 if (i // 7) % 4 else .25)
            h = min(h, 100)
            g.append(f'<path class="{kind[0]}{i % 5}" d="M{40 + i * gap} {mid - h / 2:.0f}h7v{h:.0f}h-7z"/>')
        play.append(f'<g id="{kind}">{"".join(g)}</g>')
        window(kind, a, z)
    css.append(".h0,.h1,.h2,.h3,.h4,.v0,.v1,.v2,.v3,.v4{transform-box:fill-box;transform-origin:center}"
               "@keyframes hs{0%{transform:scaleY(.3)}50%{transform:scaleY(1.5)}100%{transform:scaleY(.6)}}"
               "@keyframes vs{from{transform:scaleY(.35)}to{transform:scaleY(1)}}")
    for i in range(5):
        css.append(f"@media(prefers-reduced-motion:no-preference){{.h{i}{{animation:hs .2{i}s steps(3) -{i * .07:.2f}s infinite}}.v{i}{{animation:vs .{5 + i}s ease-in-out -{i * .3:.1f}s infinite alternate}}}}")

    # the line it plays, a word at a time
    lines, squash = [[]], .78
    for w in QUOTE.split():
        if width(" ".join(lines[-1] + [w]), quote_size, squash, -.03) > W - 80:
            lines.append([])
        lines[-1].append(w)
    t, k = tuned + .5, 0
    for r, ws in enumerate(lines):
        x = 40
        for w in ws:
            play.append(f'<path id="q{k}" filter="url(#b)" d="{text(w, x, quote_y + r * quote_size * 1.02, quote_size, squash, -.03)}"/>')
            window(f"q{k}", t)
            x += width(w + " ", quote_size, squash, -.03)
            t += .75 if w.endswith(",") else .36
            k += 1
    window("play", typed)
    window("code", 0, typed)
    body = (f'<g id="code"><path d="M0 0h{W}v{H}H0z"/><g fill="{GREEN}">{"".join(code)}</g></g>'
            f'<g id="play"><path fill="{GREEN}" d="M0 0h{W}v{H}H0z"/>{"".join(play)}</g>')
    return svg(W, H, "Code from Nak types itself out, then runs. " + QUOTE, body, "".join(css))


# name: outline in a 24 by 24 box, from Simple Icons (CC0). To add a tool, add its outline here.
ICONS = json.loads((Path(__file__).parent / "icons.json").read_text())

# Each number is checked in the project it names.
PROOF = [("1,020", "AI conversations tested with Trace"), ("0 of 147", "book picks made up by dogear"),
         ("109", "automated tests on Laro"), ("2,000+", "people at the TEDx events I ran")]


def icons(cols, cw, ch):
    """The tools I use, one per square. They light up in turn, like the radio's dial."""
    n, step = len(ICONS), .6
    W, H = cols * cw, -(-n // cols) * ch
    css = [f"@keyframes on{{0%,{100 / n - .01:.2f}%{{opacity:1}}{100 / n:.2f}%,100%{{opacity:0}}}}.on{{opacity:0}}"]
    b, lit = [f'<path fill="{GREEN}" d="M0 0h{W}v{H}H0z"/>'], []
    for i, (name, d) in enumerate(ICONS.items()):
        x, y, k = i % cols * cw, i // cols * ch, 66 / 24
        box = f"M{x} {y}h{cw}v{ch}h-{cw}z"
        mark = (f'<path transform="translate({x + cw / 2 - 33:.1f} {y + ch * .14:.1f}) scale({k:.3f})" d="{d}"/>'
                f'<path d="{text(name, x + (cw - width(name, 21)) / 2, y + ch * .83, 21)}"/>')
        b.append(f'<path fill="none" stroke="{INK}" stroke-width="2" d="{box}"/>{mark}')
        lit.append(f'<g class="on" id="i{i}"><path d="{box}"/><g fill="{GREEN}">{mark}</g></g>')
        css.append(f"#i{i}{{animation-delay:{i * step:.1f}s}}")
    css.append(f"@media(prefers-reduced-motion:no-preference){{.on{{animation:on {n * step:.1f}s infinite}}}}")
    return svg(W, H, "Tools I use: " + ", ".join(ICONS), "".join(b + lit), "".join(css))


def proof(cols, cw, ch):
    W, H = cols * cw, len(PROOF) // cols * ch
    b = [f'<path d="M0 0h{W}v{H}H0z"/>']
    for i, (big, small) in enumerate(PROOF):
        x, y = i % cols * cw, i // cols * ch
        b.append(f'<path fill="none" stroke="{GREEN}" stroke-width="2" d="M{x} {y}h{cw}v{ch}h-{cw}z"/>'
                 f'<path fill="{GREEN}" filter="url(#b)" d="{text(big, x + 22, y + 98, 88, .78, -.03)}"/>'
                 f'<path fill="{GREEN}" d="{"".join(text(l, x + 24, y + 140 + 30 * j, 24) for j, l in enumerate(wrap(small, 24, cw - 40)))}"/>')
    return svg(W, H, ". ".join(f"{a} {c}" for a, c in PROOF), "".join(b))


def button(w, cell=36):
    """A link, in the same squares as the project names but black."""
    n = len(w)
    b = f'<path d="M0 0h{n * cell}v{cell}H0z"/><path stroke="{GREEN}" stroke-width="1" d="{"".join(f"M{i * cell} 0v{cell}" for i in range(1, n))}"/>'
    b += f'<path fill="{GREEN}" d="{"".join(letter(c, i * cell, 0, cell) for i, c in enumerate(w))}"/>'
    # a green edge, so it still shows on GitHub's dark background
    return svg(n * cell, cell, w, b + f'<path fill="none" stroke="{GREEN}" stroke-width="2" d="M1 1h{n * cell - 2}v{cell - 2}H1z"/>')


if __name__ == "__main__":
    (OUT / "words").mkdir(parents=True, exist_ok=True)
    (OUT / "banners").mkdir(exist_ok=True)
    (OUT / "header.svg").write_text(header(WIDE, 16, 8, 80, (34, 92), 84, (596, 536), 31, 660))
    (OUT / "header-phone.svg").write_text(header(TALL, 8, 11, 80, (24, 84), 84, (24, 1150), 34, 590, top=200, bottom=230))
    (OUT / "radio.svg").write_text(radio(1280, 520, 8, 27, 41, 100, 340))
    (OUT / "radio-phone.svg").write_text(radio(640, 640, 4, 22, 50, 76, 362))
    (OUT / "icons.svg").write_text(icons(8, 160, 140))
    (OUT / "icons-phone.svg").write_text(icons(4, 160, 140))
    (OUT / "proof.svg").write_text(proof(4, 320, 200))
    (OUT / "proof-phone.svg").write_text(proof(2, 320, 200))
    for w in ("portfolio", "linkedin", "email"):
        (OUT / "words" / f"{w}.svg").write_text(button(w))
    for w, (_, repo) in WORDS.items():
        if repo:
            (OUT / "words" / f"{w}.svg").write_text(strip(w))
            (OUT / "banners" / f"{repo}.svg").write_text(banner(w))
