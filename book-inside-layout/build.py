"""Inside spreads of the sample books (Lord Dimout, Lexus Texture, Glory Cotton, Virinche,
Premium Dimouts, Texture Dimout, Paris Dimout), rebuilt from the printed proofs.

Two versions, one page per book:
  original  – as printed: big main box centred on panel 1, small boxes on panels 2 and 3.
  new       – the owner's change: big box moved up to the top of panel 1, the first row of
              small boxes placed under it, every small box shifted back by three, so panel 3
              gains free places (dashed "Sr No. : ____" boxes) for more shades.

Shade numbers are read from the printed proofs; spec text (Glory Cotton, Paris Dimout) and
brand subtitles from curated-book/data.py.  Sizes are measured from the photos: page
22 x 9.26 in, main box 5 x 5 in, small boxes 1.53 x 1.15 in.

Run:  python3 build.py && node render.js
"""

import html
import os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")
FONTS = "../../festival-posts/assets/fonts"

W, H = 22.0, 9.26                    # page (in)
PANEL_X = [0.85, 7.85, 14.85]        # left edge of each panel
PW = 7.0                             # panel width
BOX_W, BOX_H = 1.53, 1.15            # small box
COL_PITCH = 2.16
GRID_TOP = 0.85
ROWS = {4: 2.19, 5: 1.72}            # rows -> row pitch
BIG = 5.0                            # main box (square)
LABEL_GAP = 0.36                     # box bottom -> label baseline

LADDER = [("sheer", "Sheer", "#A3B5BD"), ("curtain", "Curtain", "#B79C7A"),
          ("texture", "Texture Dimout", "#8C896B"), ("dimout", "Dimout", "#7D6F88"),
          ("blackout", "Blackout", "#414955"), ("lining", "Lining", "#B89D99")]

# p2 / p3 = small boxes on panels 2 and 3 as printed (order kept)
BOOKS = [
    dict(name="Lord Dimout", sub="Textured Dimout", main="424",
         p2="425 461 462 2101 2103 2107 2109 2111 2112 2113 2114 2116",
         p3="2120 2121 2122 2124 2125 2126 2127 2129 2130 2134"),
    dict(name="Lexus Texture", sub="Texture Dimout", main="1302",
         p2="1301 1327 1326 1324 1325 1304 1328 1309 1315 1333 1305 1301",
         p3="1327 1326 1324 1325 1304 1328 1309 1315 1333 1329 1306"),
    dict(name="Glory Cotton", sub="Cotton-Look Curtain Fabric", main="3110",
         p2="3138 3109 3101 3102 3103 3104 3105 3107 3108 3120 3122 3116",
         p3="3117 3118 3136 3113 3140 3127",
         spec=dict(cat="curtain", rows=[("Shades in book", "19"), ("Main shade", "3110"),
                                        ("Width", "54 in"), ("Weight", "280 GSM")])),
    dict(name="Virinche", sub="Cotton-Blend Curtain Fabric", main="705",
         p2="701 702 703 704 706 707 708 709 710 711 712 713",
         p3="718 720 721 723 724 725 726 727"),
    dict(name="Premium Dimouts", sub="Lining", main="05",
         p2="01 02 04 06 08 09 10 11 12 13 14 15",
         p3="16 17 18 19 20 21 22 23 24 26 27",
         note="100% Polyester · 54 in width · 260 GSM"),
    dict(name="Texture Dimout", sub="Texture Dimout", main=None,
         p2="6051 6052 6053 6054 6451 6452 6453 6454 6471 6472 6473 6474",
         p3="6461 6462 6463 6464 6712 6713 6714 6611 6612 6613 6614"),
    dict(name="Paris Dimout", sub="Textured Dimout", main="1109", rows=5,
         p2="1102 1103 1119 1120 1104 1105 1106 1100 1115 1116 1117 1118 1121 1123 1107",
         p3="1101 1125 1108 1110 1126 1122 1111 1124 1114 1113 1112",
         spec=dict(cat="dimout", rows=[("Shades in book", "27"), ("Main shade", "1109"),
                                       ("Width", "54 in"), ("Weight", "305 GSM")])),
]


def cells(panel, rows):
    """Grid cell rects (x, y) of a panel, row-major."""
    pitch = ROWS[rows]
    x0 = PANEL_X[panel] + (PW - (2 * COL_PITCH + BOX_W)) / 2
    return [(x0 + c * COL_PITCH, GRID_TOP + r * pitch) for r in range(rows) for c in range(3)]


def box(x, y, sr, empty=False):
    cls = "box empty" if empty else "box"
    lab = "Sr No. : ______" if empty else f"Sr No. : {html.escape(sr)}"
    return (f'<div class="{cls}" style="left:{x:.3f}in;top:{y:.3f}in;width:{BOX_W}in;height:{BOX_H}in"></div>'
            f'<div class="lab{" empty" if empty else ""}" style="left:{x - .3:.3f}in;top:{y + BOX_H + LABEL_GAP - .12:.3f}in;width:{BOX_W + .6}in">{lab}</div>')


def title(panel, name):
    return (f'<div class="title" style="left:{PANEL_X[panel]}in;width:{PW}in">'
            f'{html.escape(name.upper())}</div>')


def brand(x, y, w, b, size, align="left"):
    words = b["name"].upper().split()
    name = "<br>".join(words) if len(words) > 1 else words[0]
    note = f'<div class="bnote">{html.escape(b["note"])}</div>' if b.get("note") else ""
    return (f'<div class="brand" style="left:{x:.3f}in;top:{y:.3f}in;width:{w:.3f}in;text-align:{align}">'
            f'<div class="bname" style="font-size:{size}pt">{name}</div>'
            f'<div class="bsub"><i></i><span>{html.escape(b["sub"].upper())}</span><i></i></div>{note}</div>')


def spec(b, top):
    s = b["spec"]
    x0 = PANEL_X[2] + (PW - (2 * COL_PITCH + BOX_W)) / 2
    w = 2 * COL_PITCH + BOX_W
    rows = "".join(f'<div><b>{html.escape(k.upper())}</b>{html.escape(v)}</div>' for k, v in s["rows"])
    seg = (w - .1 * 5) / 6
    lad = "".join(
        f'<div class="seg" style="width:{seg:.3f}in"><i style="background:{c if k == s["cat"] else "#DDD8D2"};'
        f'height:{".07in" if k == s["cat"] else ".05in"}"></i><span>{html.escape(n.upper())}</span></div>'
        for k, n, c in LADDER)
    return (f'<div class="spec" style="left:{x0:.3f}in;top:{top:.3f}in;width:{w:.3f}in">'
            f'<div class="sname">{html.escape(b["name"].upper())}</div>'
            f'<div class="ssub">{html.escape(b["sub"].upper())}</div>'
            f'<div class="srows">{rows}</div><div class="ladder">{lad}</div></div>')


def page(b, version):
    rows = b.get("rows", 4)
    pitch = ROWS[rows]
    smalls = b["p2"].split() + b["p3"].split()
    out = [title(i, b["name"]) for i in range(3)]
    c1, c2, c3 = cells(0, 4), cells(1, rows), cells(2, rows)
    spec_top = H - 0.3 - 1.75
    grid_w = 2 * COL_PITCH + BOX_W
    gx3 = PANEL_X[2] + (PW - grid_w) / 2

    # panel 3: which cells stay free for the brand / spec block
    if b.get("spec"):
        free3 = [c for c in c3 if c[1] + BOX_H + .45 < spec_top]
    else:
        last = c3[-3:]
        free3 = c3[:-2]                                   # wide brand: last row, columns 2-3

    if version == "original":
        n2 = len(b["p2"].split())
        p1, p2, p3 = [], smalls[:n2], smalls[n2:]
        if b["main"]:
            bx = PANEL_X[0] + (PW - BIG) / 2
            by = 2.3
            out.append(f'<div class="box" style="left:{bx:.3f}in;top:{by}in;width:{BIG}in;height:{BIG}in"></div>'
                       f'<div class="lab" style="left:{bx}in;top:{by + BIG + .45}in;width:{BIG}in">Sr No. : {b["main"]}</div>')
        out.append(brand(PANEL_X[0] + .25, H - 1.25, 3, b, 21))
        narrow = len(p3) > len(free3)                     # printed: brand squeezed into column 3
        if narrow:
            free3 = c3[:-1]
    else:
        if b["main"]:
            bx = PANEL_X[0] + (PW - BIG) / 2
            out.append(f'<div class="box" style="left:{bx:.3f}in;top:{GRID_TOP}in;width:{BIG}in;height:{BIG}in"></div>'
                       f'<div class="lab" style="left:{bx}in;top:{GRID_TOP + BIG + .32}in;width:{BIG}in">Sr No. : {b["main"]}</div>')
            ly = c2[-1][1]                                  # level with the bottom row of panel 2
            slots1 = [(x, ly) for x, _ in c1[9:12]]
        else:
            slots1 = c1                                    # no main fabric: panel 1 is a full grid
        p1 = smalls[:len(slots1)]
        p2 = smalls[len(slots1):len(slots1) + len(c2)]
        p3 = smalls[len(slots1) + len(c2):]
        narrow = False
        c1 = slots1

    for (x, y), sr in zip(c1, p1):
        out.append(box(x, y, sr))
    for (x, y), sr in zip(c2, p2):
        out.append(box(x, y, sr))
    for (x, y), sr in zip(free3, p3):
        out.append(box(x, y, sr))
    if version == "new":                                    # the space gained on panel 3
        for (x, y) in free3[len(p3):]:
            out.append(box(x, y, "", empty=True))
    if len(p3) > len(free3):
        raise ValueError(f"{b['name']}: {len(p3)} boxes, {len(free3)} places on panel 3")

    if b.get("spec"):
        out.append(spec(b, spec_top))
    else:
        ly = c3[-1][1]
        if narrow:
            out.append(brand(c3[-1][0] - .35, ly + .05, BOX_W + .6, b, 21, "left"))
        else:
            out.append(brand(c3[-2][0] - .1, ly - .1, BOX_W + COL_PITCH + .2, b, 29, "left"))
    return f'<section class="page">{"".join(out)}</section>'


CSS = f"""
@font-face{{font-family:CG;src:url({FONTS}/CormorantGaramond-500.ttf);font-weight:500}}
@font-face{{font-family:CG;src:url({FONTS}/CormorantGaramond-600.ttf);font-weight:600}}
@page{{size:{W}in {H}in;margin:0}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{font-family:Arial,'Liberation Sans',sans-serif}}
.page{{width:{W}in;height:{H}in;position:relative;background:#F4EFE8;page-break-after:always;overflow:hidden}}
.title{{position:absolute;top:.2in;text-align:center;font-family:CG;font-weight:600;font-size:17pt;
  letter-spacing:1.6pt;color:#85776C}}
.box{{position:absolute;background:#CDBDB2}}
.box.empty{{background:transparent;border:.02in dashed #B8A89C}}
.lab{{position:absolute;text-align:center;font-size:8pt;color:#4A4A4A}}
.lab.empty{{color:#A89A8E}}
.brand{{position:absolute;color:#2E2B29}}
.bname{{font-family:CG;font-weight:600;line-height:1.02;letter-spacing:.6pt}}
.bsub{{display:flex;align-items:center;gap:.06in;margin-top:.05in;width:max-content}}
.bsub i{{display:block;width:.34in;height:.032in;border-top:.006in solid #8C8279;border-bottom:.006in solid #8C8279}}
.bsub span{{font-family:CG;font-weight:600;font-size:5.6pt;letter-spacing:.7pt;color:#5E5650}}
.bnote{{font-size:6pt;color:#5E5650;margin-top:.05in}}
.spec{{position:absolute;color:#2E2B29}}
.sname{{font-family:CG;font-weight:600;font-size:17pt;letter-spacing:.6pt}}
.ssub{{font-family:CG;font-weight:600;font-size:5.8pt;letter-spacing:1.6pt;color:#B08E85;margin-top:.02in}}
.srows{{display:grid;grid-template-columns:1fr 1fr;gap:.06in .3in;margin-top:.12in;width:60%}}
.srows div{{font-size:6.6pt;font-weight:bold}}
.srows b{{display:block;font-size:4.4pt;font-weight:normal;color:#7C736C;letter-spacing:.4pt}}
.ladder{{display:flex;gap:.1in;margin-top:.22in}}
.seg{{text-align:center}}
.seg i{{display:block;width:100%}}
.seg span{{display:block;font-size:3.8pt;color:#7C736C;margin-top:.05in;letter-spacing:.3pt}}
"""


def doc(version):
    pages = "".join(page(b, version) for b in BOOKS)
    t = "Sample book inside spreads – " + ("original layout" if version == "original" else "new layout")
    return f'<!doctype html><html><head><meta charset="utf-8"><title>{t}</title><style>{CSS}</style></head><body>{pages}</body></html>'


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for v in ("original", "new"):
        with open(os.path.join(OUT, f"inside_{v}.html"), "w", encoding="utf-8") as f:
            f.write(doc(v))
    print("Wrote", len(BOOKS), "books x 2 versions")
