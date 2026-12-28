"""Osho Decor new book 26-27 – inside spreads with every box coded from the owner's sheet
(osho decor new book 26-27, Google Sheets).

Design as the printed proofs (rebuilt in build.py), new layout: main fabric box(es) at the
top of panel 1, small boxes after it, brand / spec block bottom-right of panel 3.
Main 7 x 7 in (Stand A mains 5 x 5 in).  The design is drawn in proof units and printed at
ZOOM so that a proof-unit main of 5 becomes 7 in; page = 30.8 x 12.96 in.

Cards: 9 single books (3-fold) + card A (Ecoluxe | Neo Crest | Double Shade, one panel
each) + card B (Neo Soft | 100% Blackout Carnation over two panels).

Run:  python3 build_2627.py && node render_2627.js
"""

import html
import os

import build as B                     # geometry, CSS and drawing helpers of the proof rebuild

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")
ZOOM = 1.4                            # proof unit -> inch (main 5 -> 7 in)
U = 1 / ZOOM                          # inch -> proof unit
W, H = B.W, B.H
BW, BH, CP = B.BOX_W, B.BOX_H, B.COL_PITCH
GX = (B.PW - (2 * CP + BW)) / 2       # grid left inset inside a panel
GRID_W = 2 * CP + BW
STEP = 0.4                            # waterfall step between stacked mains (proof units)


def codes(s):
    return [c.strip() for c in s.split(",") if c.strip()]


BOOKS = [
    dict(name="Virinche", sub="Cotton-Blend Curtain Fabric", mains=["705"],
         smalls=codes("701, 702, 703, 704, 706, 707, 708, 709, 710, 711, 712, 713, 718, 720, 721, 723, 724, 725, 726, 727")),
    dict(name="Texture Dimout", sub="Texture Dimout", mains=["6031", "6032", "6033", "6034"], rows=5,
         smalls=codes("6051, 6052, 6053, 6054, 6451, 6452, 6453, 6454, 6471, 6472, 6473, 6474, 6461, 6462, 6463, 6464, 6712, 6713, 6714, 6611, 6612, 6613, 6614")),
    dict(name="Glory Cotton", sub="Cotton-Look Curtain Fabric", mains=["3110"],
         smalls=codes("3138, 3109, 3101, 3102, 3103, 3104, 3105, 3107, 3108, 3120, 3122, 3116, 3117, 3118, 3136, 3113, 3140, 3127"),
         spec=dict(cat="curtain", rows=[("Shades in book", "19"), ("Main shade", "3110"), ("Width", "54 in"), ("Weight", "280 GSM")])),
    dict(name="Lexus Texture", sub="Texture Dimout", mains=["1302"],
         smalls=codes("1301, 1327, 1326, 1324, 1325, 1304, 1328, 1309, 1315, 1333, 1305, 1301, 1327, 1326, 1324, 1325, 1304, 1328, 1309, 1315, 1333, 1329, 1306")),
    dict(name="Ritz Satin", sub="Satin Lining", mains=["184", "152"], rows=5,
         smalls=codes("130, 131, 133, 151, 143, 137, 186, 153, 189, 185, 187, 157, 188, 158, 155, 174, 140, 135, 142, 139, 134, 160, 190, 179, 159, 180, 144, 168, 172, 173, 183")),
    dict(name="Glorious Dimout", sub="Dimout", mains=["606"], rows=5,
         smalls=codes("Cream, 603, 604, 605, 609, 612, 613, 614, 649, 618, 634, 637, 631, 645, 666, 646, 602, 601, 669, 668, 674, 665, 670, 625, 644, 660, 619, 622, 658, 642, 655, 657")),
    dict(name="Paris Dimout", sub="Textured Dimout", mains=["1109"], rows=5,
         smalls=codes("1102, 1103, 1119, 1120, 1104, 1105, 1106, 1100, 1115, 1116, 1117, 1118, 1121, 1123, 1107, 1101, 1125, 1108, 1110, 1126, 1122, 1111, 1124, 1114, 1113, 1112"),
         spec=dict(cat="dimout", rows=[("Shades in book", "27"), ("Main shade", "1109"), ("Width", "54 in"), ("Weight", "305 GSM")])),
    dict(name="Lord Dimout", sub="Textured Dimout", mains=["424"],
         smalls=codes("425, 461, 462, 2101, 2103, 2107, 2109, 2111, 2112, 2113, 2114, 2116, 2120, 2121, 2122, 2124, 2125, 2126, 2127, 2129, 2130, 2134")),
    dict(name="Premium Dimouts", sub="Lining", mains=["5"], note="100% Polyester · 54 in width · 260 GSM",
         smalls=codes("1, 2, 4, 6, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 26, 27")),
]
CARD_A = [  # one panel each, main 5 x 5 in; shades without codes on the sheet stay "Sr No. : ____"
    dict(name="Ecoluxe Dimout", sub="Dimout", mains=["8"], smalls=[None] * 12),
    dict(name="Neo Crest", sub="100% Blackout", mains=["103"],              # shade card: 101-110 less 104, 107
         smalls=codes("101, 102, 105, 106, 108, 109, 110")),
    dict(name="Double Shade", sub="One Side Black", mains=["6"], smalls=codes("01, 02, 04, 08, 10, 11, 16, 19, 27")),
]
NEO_SOFT = dict(name="Neo Soft", sub="Lining", mains=["8028"], smalls=codes("8001, 8003, 8004, 8005, 8007, 8029"))
CARNATION = dict(name="100% Blackout Carnation", short="Carnation", sub="100% Blackout", mains=["Cream 803"],
                 smalls=codes("White 801, Beige 804, Sand 805, Khakhi 806, Grey 807, Brown 808, Light Brown 823, Coffee 824, 825, 827, 828, 829, 830"))


# ------------------------------------------------------------------ drawing
def rect(x, y, w, h, extra=""):
    return f'<div class="box{extra}" style="left:{x:.3f}in;top:{y:.3f}in;width:{w:.3f}in;height:{h:.3f}in"></div>'


def label(x, y, w, text):
    return f'<div class="lab" style="left:{x:.3f}in;top:{y:.3f}in;width:{w:.3f}in">{text}</div>'


def small(x, y, code, w=BW, h=BH):
    t = "Sr No. : ____" if code is None else f"Sr No. : {html.escape(code)}"
    return rect(x, y, w, h) + label(x - .3, y + h + B.LABEL_GAP - .12, w + .6, t)


def mains_block(panel, mains, size, top):
    """One main, or a waterfall of mains stepped down-right; returns (html, bottom y)."""
    n = len(mains)
    ext = size + STEP * (n - 1)
    x0 = B.PANEL_X[panel] + (B.PW - ext) / 2
    out = [rect(x0 + i * STEP, top + i * STEP, size, size, " main") for i in range(n)]
    txt = "Sr No. : " + " · ".join(html.escape(m) for m in mains)
    if n > 1:
        txt = "Main shades (top to bottom) – " + txt
    out.append(label(x0 - .5, top + ext + .3, ext + 1, txt))
    return "".join(out), top + ext + .62


def title(panel, text, sub=None):
    t = B.title(panel, text)
    if sub:
        t += (f'<div class="tsub" style="left:{B.PANEL_X[panel]}in;width:{B.PW}in">'
              f'{html.escape(sub.upper())}</div>')
    return t


def fit_after_main(panel, book, size, top):
    """Stand-style panel: main at top, small boxes right of it and below it, largest size that fits."""
    out, bottom = mains_block(panel, book["mains"], size, top)
    gx0 = B.PANEL_X[panel] + .45
    gx1 = B.PANEL_X[panel] + B.PW - .45
    ext = size + STEP * (len(book["mains"]) - 1)
    mx0 = B.PANEL_X[panel] + (B.PW - ext) / 2
    n = len(book["smalls"])
    for w, h in [(BW, BH), (1.36, 1.02), (1.2, .9), (1.07, .8), (1.0, .75), (.93, .7)]:
        g, lab = (.3, .42) if w >= 1.2 else (.22, .36)
        cols = int((gx1 - gx0 + g) / (w + g) + 1e-6)
        rows = int((H - .3 - bottom + g) / (h + lab + g) + 1e-6)
        if cols * rows >= n:
            need_rows = -(-n // cols)
            cols = -(-n // need_rows)                      # balanced rows (e.g. 3 + 3, not 5 + 1)
            used_cols = min(cols, n)
            x_start = B.PANEL_X[panel] + (B.PW - (used_cols * w + (used_cols - 1) * g)) / 2
            cells = [(x_start + c * (w + g), bottom + .1 + r * (h + lab + g)) for r in range(rows) for c in range(cols)]
            for (x, y), code in zip(cells, book["smalls"]):
                out += small(x, y, code, w, h)
            return out
    raise ValueError(f"{book['name']}: {n} small boxes do not fit")


def single_card(b):
    rows = b.get("rows", 4)
    out = [title(i, b["name"]) for i in range(3)]
    c2, c3 = B.cells(1, rows), B.cells(2, rows)
    spec_top = H - .3 - 1.75
    m_html, m_bottom = mains_block(0, b["mains"], B.BIG, B.GRID_TOP)
    out.append(m_html)
    row_y = c2[-1][1]                                     # level with panel 2's bottom row
    c1 = [(x, row_y) for x, _ in B.cells(0, 4)[9:12]] if row_y >= m_bottom else []
    free3 = [c for c in c3 if c[1] + BH + .45 < spec_top] if b.get("spec") else c3[:-2]
    sm = b["smalls"]
    n1, n2 = len(c1), len(c2)
    p1, p2, p3 = sm[:n1], sm[n1:n1 + n2], sm[n1 + n2:]
    narrow = False
    if len(p3) > len(free3) and not b.get("spec"):        # brand squeezed into the last cell
        free3, narrow = c3[:-1], True
    if len(p3) > len(free3):
        raise ValueError(f"{b['name']}: {len(p3)} boxes, {len(free3)} places on panel 3")
    for cells, part in ((c1, p1), (c2, p2), (free3, p3)):
        for (x, y), code in zip(cells, part):
            out.append(small(x, y, code))
    if b.get("spec"):
        out.append(B.spec(b, spec_top))
    elif narrow:
        out.append(B.brand(c3[-1][0] - .35, c3[-1][1] + .05, BW + .6, b, 19))
    else:
        out.append(B.brand(c3[-2][0] - .1, c3[-1][1] - .1, BW + CP + .2, b, 29))
    return out


def card_a():
    out = []
    for i, b in enumerate(CARD_A):
        out.append(title(i, b["name"], b["sub"]))
        out.append(fit_after_main(i, b, 5.0 * U, B.GRID_TOP + .15))
    return out


def card_b():
    out = [title(0, NEO_SOFT["name"], NEO_SOFT["sub"])]
    out.append(fit_after_main(0, NEO_SOFT, B.BIG, B.GRID_TOP))
    c = CARNATION
    out += [title(1, c["name"]), title(2, c["name"])]
    m_html, m_bottom = mains_block(1, c["mains"], B.BIG, B.GRID_TOP)
    out.append(m_html)
    c2 = [(x, B.cells(1, 4)[-1][1]) for x, _ in B.cells(1, 4)[9:12]]
    c3 = B.cells(2, 4)[:-2]
    sm = c["smalls"]
    for (x, y), code in zip(c2 + c3, sm):
        out.append(small(x, y, code))
    if len(sm) > len(c2) + len(c3):
        raise ValueError("Carnation does not fit")
    c3all = B.cells(2, 4)
    out.append(B.brand(c3all[-2][0] - .1, c3all[-1][1] - .1, BW + CP + .2,
                       dict(name=c["short"], sub=c["sub"]), 29))
    return out


CSS_EXTRA = f"""
@page{{size:{W * ZOOM:.2f}in {H * ZOOM:.2f}in;margin:0}}
.page{{zoom:{ZOOM}}}
.box.main{{outline:.012in solid #F4EFE8}}
.tsub{{position:absolute;top:.52in;text-align:center;font-family:CG;font-weight:600;font-size:7pt;
  letter-spacing:1.4pt;color:#A89A8E}}
.cardtag{{position:absolute;right:.25in;bottom:.12in;font-size:6pt;color:#B2A598;letter-spacing:.5pt}}
"""


def page(parts, tag):
    return f'<section class="page">{"".join(parts)}<div class="cardtag">{html.escape(tag)}</div></section>'


def build():
    pages = [page(single_card(b), f"Card {i + 1} · {b['name']}") for i, b in enumerate(BOOKS)]
    pages.append(page(card_a(), "Card 10 (A) · Ecoluxe Dimout · Neo Crest · Double Shade"))
    pages.append(page(card_b(), "Card 11 (B) · Neo Soft · 100% Blackout Carnation"))
    css = B.CSS.replace(f"@page{{size:{W}in {H}in;margin:0}}", "") + CSS_EXTRA
    return (f'<!doctype html><html><head><meta charset="utf-8"><title>Osho Decor new book 26-27 – inside spreads'
            f'</title><style>{css}</style></head><body>{"".join(pages)}</body></html>')


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "inside_2627.html"), "w", encoding="utf-8") as f:
        f.write(build())
    print("Wrote", len(BOOKS) + 2, "cards")
