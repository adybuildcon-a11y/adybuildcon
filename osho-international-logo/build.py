"""Osho International logo: the Osho "O" mark in grey + OSHO / INTERNATIONAL wordmark.

The mark and the squared, rounded monoline letters follow the Osho Decor logo
(rounded square, two rings, letters drawn as rounded rectangles).  Everything is
drawn as vector paths, so the SVG scales to any size.

Writes to output/:
  Osho_International_Logo.svg / .png              grey mark, charcoal letters (light backgrounds)
  Osho_International_Logo_White.svg / .png        grey mark, white letters (dark backgrounds)
  Osho_International_Icon.svg / .png              the grey O mark alone (profile pictures)
  ..._Navy / _Navy_White / Icon_Navy              the same in navy blue

Run:  python3 build.py && node render.js
"""

import os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")

GREY = "#8A8C8F"          # the O mark
INK = "#262626"           # letters on light backgrounds
WHITE = "#FFFFFF"
NAVY = "#1C2B5A"          # navy version: mark and letters

S = 0.13                  # stroke, as a share of cap height
E = S / 2                 # centre-line inset
R = 0.10                  # corner radius on the centre line


def rounded(points, closed=False, r=R):
    """Polyline through points with rounded corners (quadratic at each corner)."""
    pts = points[:] + ([points[0], points[1]] if closed else [])
    def toward(a, b, d):
        dx, dy = b[0] - a[0], b[1] - a[1]
        L = (dx * dx + dy * dy) ** 0.5
        k = min(d, L / 2) / L
        return (a[0] + dx * k, a[1] + dy * k)
    if closed:
        start = toward(pts[0], pts[1], r)
        d = [f"M{start[0]:.4f},{start[1]:.4f}"]
        corners = range(1, len(pts) - 1)
    else:
        d = [f"M{pts[0][0]:.4f},{pts[0][1]:.4f}"]
        corners = range(1, len(pts) - 1)
    for i in corners:
        a, p, b = pts[i - 1], pts[i], pts[i + 1]
        p1, p2 = toward(p, a, r), toward(p, b, r)
        d.append(f"L{p1[0]:.4f},{p1[1]:.4f}Q{p[0]:.4f},{p[1]:.4f} {p2[0]:.4f},{p2[1]:.4f}")
    if not closed:
        d.append(f"L{pts[-1][0]:.4f},{pts[-1][1]:.4f}")
    else:
        d.append("Z")
    return "".join(d)


def line(a, b):
    return f"M{a[0]:.4f},{a[1]:.4f}L{b[0]:.4f},{b[1]:.4f}"


# glyphs in a cap-height-1 box: (advance width, [path d, ...])
def glyph(ch):
    e, m = E, 0.5
    if ch == "O":
        w = 1.12
        return w, [rounded([(e, e), (w - e, e), (w - e, 1 - e), (e, 1 - e)], closed=True)]
    if ch == "S":
        w = 1.0
        return w, [rounded([(w - e, e + 0.13), (w - e, e), (e, e), (e, m), (w - e, m),
                            (w - e, 1 - e), (e, 1 - e), (e, 1 - e - 0.13)])]
    if ch == "H":
        w = 1.0
        return w, [line((e, 0), (e, 1)), line((w - e, 0), (w - e, 1)), line((e, m), (w - e, m))]
    if ch == "I":
        return S, [line((e, 0), (e, 1))]
    if ch == "N":
        w = 1.0
        return w, [rounded([(e, 1), (e, e), (w - e, 1 - e), (w - e, 0)], r=0.04)]
    if ch == "T":
        w = 0.96
        return w, [line((0, e), (w, e)), line((w / 2, e), (w / 2, 1))]
    if ch == "E":
        w = 0.92
        return w, [rounded([(w, e), (e, e), (e, 1 - e), (w, 1 - e)]), line((e, m), (w - 0.1, m))]
    if ch == "R":
        w = 1.0
        return w, [rounded([(e, 1), (e, e), (w - e, e), (w - e, m), (e, m)]),
                   line((w * 0.48, m), (w - e, 1))]
    if ch == "A":
        w = 1.0
        return w, [rounded([(e, 1), (e, e), (w - e, e), (w - e, 1)]), line((e, 0.56), (w - e, 0.56))]
    if ch == "L":
        w = 0.9
        return w, [rounded([(e, 0), (e, 1 - e), (w, 1 - e)])]
    raise KeyError(ch)


def word(text, x, y, cap, gap, color, stroke=S):
    """SVG group for text at (x, y) top-left, cap height cap; returns (svg, width)."""
    parts, cx = [], 0.0
    for i, ch in enumerate(text):
        if ch == " ":
            cx += 0.6
            continue
        w, paths = glyph(ch)
        for d in paths:
            parts.append(f'<path transform="translate({cx:.4f} 0)" d="{d}"/>')
        cx += w + (gap if i < len(text) - 1 else 0)
    svg = (f'<g transform="translate({x:.3f} {y:.3f}) scale({cap})" fill="none" stroke="{color}" '
           f'stroke-width="{stroke:.4f}" stroke-linecap="butt" stroke-linejoin="round">'
           + "".join(parts) + "</g>")
    return svg, cx * cap


def mark(x, y, size, color=GREY):
    """The Osho O: rounded square, two white rings."""
    c = size / 2
    return (f'<g transform="translate({x} {y})">'
            f'<rect width="{size}" height="{size}" rx="{size*0.11:.2f}" fill="{color}"/>'
            f'<circle cx="{c}" cy="{c}" r="{size*0.385:.2f}" fill="none" stroke="#fff" stroke-width="{size*0.036:.2f}"/>'
            f'<circle cx="{c}" cy="{c}" r="{size*0.295:.2f}" fill="none" stroke="#fff" stroke-width="{size*0.026:.2f}"/>'
            "</g>")


def logo(text_color, mark_color=GREY):
    icon = 100
    cap = 46                                   # OSHO cap height
    sub = 13.5                                 # INTERNATIONAL cap height
    gap_osho = 0.40
    pad = 6
    _, w_osho = word("OSHO", 0, 0, cap, gap_osho, text_color)
    # INTERNATIONAL spaced to the exact width of OSHO
    n = len("INTERNATIONAL")
    base = sum(glyph(c)[0] for c in "INTERNATIONAL")
    gap_int = (w_osho / sub - base) / (n - 1)
    block = cap + 0.42 * cap + sub
    top = (icon - block) / 2
    x0 = icon + 0.42 * icon
    osho, _ = word("OSHO", x0, pad + top, cap, gap_osho, text_color)
    intl, _ = word("INTERNATIONAL", x0, pad + top + cap + 0.42 * cap, sub, gap_int, text_color,
                   stroke=0.15)
    W = x0 + w_osho + pad
    H = icon + 2 * pad
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{-pad} 0 {W + pad:.2f} {H}" '
           f'width="{(W + pad) * 10:.0f}" height="{H * 10:.0f}">'
           f'<title>Osho International</title>{mark(0, pad, icon, mark_color)}{osho}{intl}</svg>')
    return svg


def icon_only(color=GREY):
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="1000" height="1000">'
            f'<title>Osho International</title>{mark(0, 0, 100, color)}</svg>')


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    files = {"Osho_International_Logo.svg": logo(INK),
             "Osho_International_Logo_White.svg": logo(WHITE),
             "Osho_International_Icon.svg": icon_only(),
             "Osho_International_Logo_Navy.svg": logo(NAVY, NAVY),
             "Osho_International_Logo_Navy_White.svg": logo(WHITE, NAVY),
             "Osho_International_Icon_Navy.svg": icon_only(NAVY)}
    for name, svg in files.items():
        with open(os.path.join(OUT, name), "w") as f:
            f.write(svg)
    print("Wrote", ", ".join(files))
