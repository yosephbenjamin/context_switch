"""Small SVG charts: cream background, serif text, intervals always shown. Standard library only."""
from html import escape

CREAM, INK, SOFT, GRID = "#FBF6EA", "#2B2722", "#6B6358", "#E4DBC8"
COLOURS = ["#B4541A", "#2F6690", "#7A7265", "#3F7D4E"]
MARKS = ["circle", "square", "diamond", "triangle"]


def mark(kind, x, y, c, r=5):
    if kind == "square":
        return f'<rect x="{x - r:.1f}" y="{y - r:.1f}" width="{2 * r}" height="{2 * r}" fill="{c}"/>'
    if kind == "diamond":
        return f'<path d="M{x:.1f} {y - r - 1:.1f}L{x + r + 1:.1f} {y:.1f}L{x:.1f} {y + r + 1:.1f}L{x - r - 1:.1f} {y:.1f}Z" fill="{c}"/>'
    if kind == "triangle":
        return f'<path d="M{x:.1f} {y - r - 1:.1f}L{x + r + 1:.1f} {y + r:.1f}L{x - r - 1:.1f} {y + r:.1f}Z" fill="{c}"/>'
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{c}"/>'


def text(x, y, s, size=14, anchor="start", fill=INK, bold=False):
    return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="{anchor}" fill="{fill}" paint-order="stroke" stroke="{CREAM}" stroke-width="3"{" font-weight=" + chr(34) + "bold" + chr(34) if bold else ""}>{escape(str(s))}</text>'


def rule(x1, y1, x2, y2, c=GRID, w=1):
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c}" stroke-width="{w}"/>'


def write(file, w, h, title, sub, body):
    head = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" font-family="Georgia, \'Times New Roman\', serif">',
            f'<rect width="{w}" height="{h}" fill="{CREAM}"/>', text(30, 38, title, 21, bold=True), text(30, 61, sub, 14, fill=SOFT)]
    with open(file, "w", encoding="utf-8") as f:
        f.write("\n".join(head + body + ["</svg>"]) + "\n")


def lines(series, title, sub, xname, file):
    """series: [(name, [(x, y, low, high)])], shares from 0 to 1."""
    w, h, left, right, top, bottom = 860, 480, 70, 640, 90, 410
    xs = sorted({p[0] for _, s in series for p in s})
    step = (right - left) / max(1, len(xs))
    X = lambda x: left + step * (xs.index(x) + .5)
    Y = lambda v: bottom - v * (bottom - top)
    b = []
    for t in range(0, 101, 25):
        b += [rule(left, Y(t / 100), right, Y(t / 100)), text(left - 10, Y(t / 100) + 5, f"{t}%", 13, "end", SOFT)]
    b += [text(X(x), bottom + 22, x, 13, "middle", SOFT) for x in xs] + [text((left + right) / 2, bottom + 46, xname, 14, "middle", SOFT)]
    ends = []
    for i, (name, pts) in enumerate(series):
        c, shift = COLOURS[i], (i - (len(series) - 1) / 2) * 9
        pts = [p for p in pts if p[1] != ""]
        if len(pts) > 1:
            b.append(f'<polyline fill="none" stroke="{c}" stroke-width="2.2" points="' + " ".join(f"{X(x) + shift:.1f},{Y(y):.1f}" for x, y, _, _ in pts) + '"/>')
        for x, y, lo, hi in pts:
            if lo != "":
                b.append(rule(X(x) + shift, Y(lo), X(x) + shift, Y(hi), c, 1.4))
            b.append(mark(MARKS[i], X(x) + shift, Y(y), c, 4.5))
        if pts:
            ends.append([Y(pts[-1][1]), name, c, MARKS[i]])
    ends.sort()
    for i in range(1, len(ends)):
        ends[i][0] = max(ends[i][0], ends[i - 1][0] + 22)
    spill = max(0, ends[-1][0] - bottom) if ends else 0
    for y, name, c, m in ends:
        b += [mark(m, right + 22, y - spill, c), text(right + 36, y - spill + 5, name, 15)]
    write(file, w, h, title, sub, b)


def intervals(rows, title, sub, file):
    w, left, right, top, gap = 860, 60, 800, 110, 72
    h = top + gap * len(rows) + 50
    big = max([.2] + [abs(v) for r in rows for v in (r["low"], r["high"]) if v != ""])
    big = min(1, (int(big * 10) + 1) / 10)
    X = lambda v: left + (v + big) / (2 * big) * (right - left)
    base = top + gap * len(rows) - 20
    b = [f'<rect x="{X(-.1):.1f}" y="{top - 26}" width="{X(.1) - X(-.1):.1f}" height="{base - top + 26}" fill="#F1E7D0"/>']
    step = .1 if big <= .5 else .2 if big < .85 else .25
    n = int(big / step + 1e-9)
    for i in range(-n, n + 1):
        b += [rule(X(i * step), top - 26, X(i * step), base, SOFT if i == 0 else GRID, 1.4 if i == 0 else 1),
              text(X(i * step), base + 20, f"{round(100 * i * step):+d}" if i else "0", 13, "middle", SOFT)]
    for k, r in enumerate(rows):
        y = top + gap * k + 18
        b += [text(left, y - 16, f"{r['comparison']}: {100 * r['difference']:+.1f} ({100 * r['low']:+.1f} to {100 * r['high']:+.1f})", 14),
              rule(X(r["low"]), y + 4, X(r["high"]), y + 4, COLOURS[0], 2.4), mark("circle", X(r["difference"]), y + 4, COLOURS[0], 6)]
    b.append(text(left, h - 10, "Shaded: within 10 points of zero.", 12, fill=SOFT))
    write(file, w, h, title, sub, b)


def dots(rows, title, file):
    """rows: [(name, (share, low, high), (points, low, high))]"""
    w, h, top = 860, 340, 130
    b = [text(170, 100, "Would recommend refresh", 15, bold=True), text(520, 100, "Points it's thought to add per score", 15, bold=True)]
    vals = [v for r in rows for v in r[2] if v != ""] + [0, 5]
    lo, hi = min(vals), max(vals) * 1.05
    A = lambda v: 170 + v * 290
    B = lambda v: 520 + (v - lo) / (hi - lo) * 290
    end = top + 40 * len(rows)
    for t in (0, .5, 1):
        b += [rule(A(t), top - 12, A(t), end - 10), text(A(t), end + 10, f"{int(100 * t)}%", 13, "middle", SOFT)]
    tick = 5 if hi - lo <= 30 else 10
    for t in range(int(lo // tick) * tick, int(hi) + 1, tick):
        if t >= lo:
            b += [rule(B(t), top - 12, B(t), end - 10), text(B(t), end + 10, t, 13, "middle", SOFT)]
    for i, (name, a, p) in enumerate(rows):
        y = top + 40 * i + 8
        b.append(text(30, y + 5, name, 15))
        for f, v in ((A, a), (B, p)):
            if v[0] != "":
                b += [rule(f(v[1]), y, f(v[2]), y, COLOURS[i], 2.4), mark(MARKS[i], f(v[0]), y, COLOURS[i], 6)]
    write(file, w, h, title, "Exit answers by group, with 95% intervals. The truth is 0 points, except in Real medicine.", b)
