"""Osho Signature RRP stickers - 11 Dec price-list corrections.

Runs add_cloud_sheer.py first (original sheet + Cloud Sheer + Croma), then:

  * Neutral Notes   TIERRA Rs.830 -> Rs.880
  * 16 Dec          Shade Script DUKE (PRINTED) Rs.640 -> Rs.770, Boucle Luxe LEON
                    Rs.1175 -> Rs.1180 (every RRP = rate x 2.5, rounded up to 10);
                    Corrected_RRP_Stickers_16_Dec.pdf = every changed or new sticker (9, Cloud Sheer included).
  * Boucle Luxe     6 models (+ ASTON, ASTON STRIPE Rs.720): large Elite size too, as
                    a 6th row would sit on the small sticker's cut line.
  * Woven Studio    + INTEL Rs.480, PULSE Rs.790
  * Jute Craft      = TIMBER, HARBOR Rs.840 (replaces JUTE CRAFT Rs.990)
  * Matt Fiber      + ZETA Rs.1290
  * Tweed Textures  7 models (+ CORAL, WAFFLE Rs.700, DUKE Rs.640): too many for the
                    small sticker, so it moves to the large Elite size (Thread Touch).
  * Natural Theory  23 models: the tall Elite size (Cloud Sheer), in two columns.

The small Elite stickers on page 3 close up the freed slots (a full 3 x 3); Tweed
Textures, Boucle Luxe and Natural Theory go on page 4.  Every sticker is a copy of an existing one (same card,
dashed cut line, rule and labels) with only its text replaced, in the sheet's fonts.
RRP = the Osho Signature price list RRP (rate x 2.5, rounded up to 10).

Also writes Updated_RRP_Stickers_11_Dec.pdf: just the 7 changed stickers.

Run:  python3 update_stickers.py
"""

import os

import pymupdf

import add_cloud_sheer as base
from add_cloud_sheer import DEJAVU_BOLD, NAVY, redact, spans

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = base.OUT
OUT_CHANGED = os.path.join(HERE, "output", "Updated_RRP_Stickers_11_Dec.pdf")
OUT_FIXED = os.path.join(HERE, "output", "Corrected_RRP_Stickers_16_Dec.pdf")

SIZE, PITCH = 9.5, 12.3
GREY = (0x8C / 255, 0x87 / 255, 0x78 / 255)

TWEED = [("ATOM", 1040), ("BASALT", 1040), ("MOSAIC", 1040), ("OVERTON", 1040),
         ("CORAL", 700), ("WAFFLE", 700), ("DUKE", 640)]
BOUCLE = [("EDEN", 1120), ("LEON", 1180), ("ALBERTA", 1120), ("NORDIC", 1240),
          ("ASTON", 720), ("ASTON STRIPE", 720)]
NATURAL = ([(q, 990) for q in ("4207", "4223")]
           + [(q, 1120) for q in ("4201", "4203", "4204", "4206", "4208", "4209", "4211",
                                  "4212", "4214", "4215", "4217", "4219", "4220", "4222")]
           + [(q, 540) for q in ("4216", "4218")]
           + [(q, 680) for q in ("4202", "4205", "4210", "4213", "4221")])
# small Elite stickers: rows to append after the last model (None = replace all rows)
SMALL_ADD = {2: (False, [("INTEL", 480), ("PULSE", 790)]),               # Woven Studio
             5: (True, [("TIMBER", 840), ("HARBOR", 840)]),              # Jute Craft
             6: (False, [("ZETA", 1290)])}                               # Matt Fiber
SMALL_DROP = (0, 1, 10)                       # Tweed, Boucle Luxe, Natural Theory slots

# page-3 grid of small stickers (card rects as drawn on the sheet)
COLS = [(32.0, 205.33), (219.33, 392.67), (406.67, 580.0)]
ROWS = [(32.0, 203.5), (217.5, 389.0), (403.0, 574.5), (588.5, 760.0)]
SLOT = [pymupdf.Rect(c0, r0, c1, r1) for r0, r1 in ROWS for c0, c1 in COLS]

TT_BOX = pymupdf.Rect(315, 40, 572, 240)        # Thread Touch sticker, page 2 (Elite)
NEUTRAL_BOX = pymupdf.Rect(40, 283, 297, 509)   # Neutral Notes sticker, page 1
SHADE_BOX = pymupdf.Rect(40, 527, 297, 752)     # Shade Script sticker, page 1
PAD = (-1, -1, 1, 1)                            # take in the dashed outline


def write_row(page, font, left, right, y, model, rrp):
    price = f"₹{rrp}"
    page.insert_text((left, y), model, fontname="DJVB", fontfile=DEJAVU_BOLD, fontsize=SIZE,
                     color=NAVY)
    page.insert_text((right - font.text_length(price, SIZE), y), price, fontname="DJVB",
                     fontfile=DEJAVU_BOLD, fontsize=SIZE, color=NAVY)


def rows_in(page, rect):
    """DejaVu model/price spans in rect, as [(model_span, price_span)] top to bottom."""
    dj = sorted((s for s in spans(page, rect) if s["font"].endswith("DejaVuSans-Bold")),
                key=lambda s: (round(s["origin"][1], 1), s["bbox"][0]))
    return [tuple(dj[i:i + 2]) for i in range(0, len(dj), 2)]


def main():
    base.main()                                   # original + Cloud Sheer + Croma
    font = pymupdf.Font(fontfile=DEJAVU_BOLD)
    src = pymupdf.open(base.SRC)
    doc = pymupdf.open(OUT)

    # ---- page 1: Neutral Notes TIERRA ₹880; 16 Dec: Shade Script DUKE (PRINTED) ₹770
    p1 = doc[0]
    fix = []
    for box, name, new in ((NEUTRAL_BOX, "TIERRA", "₹880"),
                           (SHADE_BOX, "DUKE (PRINTED)", "₹770")):
        model, price = next(r for r in rows_in(p1, box) if r[0]["text"] == name)
        fix.append((price, new))
    redact(p1, [price for price, _ in fix])
    for price, new in fix:
        p1.insert_text((price["bbox"][2] - font.text_length(new, SIZE), price["origin"][1]),
                       new, fontname="DJVB", fontfile=DEJAVU_BOLD, fontsize=SIZE, color=NAVY)

    # ---- page 3: small Elite stickers, edited on a working copy of the original page
    wdoc = pymupdf.open(base.SRC)
    w3 = wdoc[2]
    w3.insert_font(fontname="DJVB", fontfile=DEJAVU_BOLD)
    plan = []
    for slot, (replace_all, new) in SMALL_ADD.items():
        rows = rows_in(w3, SLOT[slot])
        left, right = rows[0][0]["bbox"][0], rows[0][1]["bbox"][2]
        y0 = rows[0][0]["origin"][1]
        if replace_all:
            redact(w3, [s for r in rows for s in r])
            rows = []
        first = y0 + len(rows) * PITCH
        assert first + (len(new) - 1) * PITCH + 3 < SLOT[slot].y1 - 5, slot
        plan.append((left, right, first, new))
    for left, right, first, new in plan:
        for i, (m, r) in enumerate(new):
            write_row(w3, font, left, right, first + i * PITCH, m, r)

    # new page 3: the remaining small stickers, closed up in order
    keep = [i for i in range(len(SLOT)) if i not in SMALL_DROP]
    W, H = w3.rect.width, w3.rect.height
    doc.delete_page(2)
    p3 = doc.new_page(2, width=W, height=H)
    for dst, s in zip(SLOT, keep):
        r = SLOT[s] + PAD
        p3.show_pdf_page(pymupdf.Rect(dst.x0, dst.y0, dst.x0 + r.width, dst.y0 + r.height)
                         + (-1, -1, -1, -1), wdoc, 2, clip=r)

    # ---- Tweed Textures, Boucle Luxe on the large Elite card (Thread Touch copy)
    def large(book, models):
        tdoc = pymupdf.open(base.SRC)
        tp = tdoc[1]
        old = [s for s in spans(tp, TT_BOX)
               if s["text"].startswith("BOOK:") or s["font"].endswith("DejaVuSans-Bold")]
        title = next(s for s in old if s["text"].startswith("BOOK:"))
        first = min(s["origin"][1] for s in old if s["font"].endswith("DejaVuSans-Bold"))
        redact(tp, old)
        tp.insert_text((title["bbox"][0], title["origin"][1]), f"BOOK: {book}",
                       fontname="Times-Bold", fontsize=title["size"], color=NAVY)
        for i, (m, r) in enumerate(models):
            write_row(tp, font, TT_BOX.x0 + 12, TT_BOX.x1 - 12, first + i * PITCH, m, r)
        assert first + (len(models) - 1) * PITCH + 3 < TT_BOX.y1 - 8
        return tdoc
    tdoc = large("TWEED TEXTURES", TWEED)
    bdoc = large("BOUCLE LUXE", BOUCLE)

    # ---- Natural Theory on the tall Elite card: the Cloud Sheer sticker's recipe
    # (Drift Sheer card + ELITE EDITION label), models in two columns
    ndoc = pymupdf.open(base.SRC)
    npg = ndoc[1]
    box = base.DRIFT_BOX
    old = [s for s in spans(npg, box)
           if s["text"].startswith("BOOK:") or s["font"].endswith("DejaVuSans-Bold")
           or "E D I T I O N" in s["text"]]
    title = next(s for s in old if s["text"].startswith("BOOK:"))
    lab = {s["text"]: s for s in spans(npg, box) if s["text"] in ("MODEL", "PRICE (RUPEES)")}
    redact(npg, old)
    npg.insert_font(fontname="DJVB", fontfile=DEJAVU_BOLD)
    npg.insert_text((title["bbox"][0], title["origin"][1]), "BOOK: NATURAL THEORY",
                    fontname="Times-Bold", fontsize=title["size"], color=NAVY)
    elite = next(s for s in spans(src[1]) if s["text"].startswith("E L I T E"))
    er = pymupdf.Rect(elite["bbox"]) + (-3, -2, 3, 2)
    dx, dy = box.x0 - TT_BOX.x0, box.y0 - TT_BOX.y0
    npg.show_pdf_page(er + (dx, dy, dx, dy), src, 1, clip=er)
    left, right = base.LEFT, base.RIGHT
    gutter = 16
    colw = (right - left - gutter) / 2
    cols = [(left, left + colw), (right - colw, right)]
    hel = pymupdf.Font("hebo")
    ly, lsz = lab["MODEL"]["origin"][1], lab["MODEL"]["size"]
    pr = "PRICE (RUPEES)"
    npg.insert_text((cols[0][1] - hel.text_length(pr, lsz), ly), pr, fontname="hebo",
                    fontsize=lsz, color=GREY)
    npg.insert_text((cols[1][0], ly), "MODEL", fontname="hebo", fontsize=lsz, color=GREY)
    per_col = -(-len(NATURAL) // 2)
    for i, (m, r) in enumerate(NATURAL):
        c, k = divmod(i, per_col)
        write_row(npg, font, cols[c][0], cols[c][1], base.FIRST_BASELINE + k * PITCH, m, r)
    assert base.FIRST_BASELINE + (per_col - 1) * PITCH + 3 < box.y1 - 8

    # ---- page 4: the two large Elite stickers
    p4 = doc.new_page(width=W, height=H)
    tw = pymupdf.Rect(40, 40, 297, 240)
    bl = pymupdf.Rect(40, 258, 297, 458)
    nt = pymupdf.Rect(315, 40, 572, 340)
    p4.show_pdf_page(tw + PAD, tdoc, 1, clip=TT_BOX + PAD)
    p4.show_pdf_page(bl + PAD, bdoc, 1, clip=TT_BOX + PAD)
    p4.show_pdf_page(nt + PAD, ndoc, 1, clip=box + PAD)

    doc.save(OUT + ".tmp", garbage=4, deflate=True)
    os.replace(OUT + ".tmp", OUT)
    print("Wrote", OUT)

    # ---- just the changed stickers: page 1 the large ones, page 2 the small ones
    sheet = pymupdf.open(OUT)
    ch = pymupdf.open()
    a = ch.new_page(width=W, height=H)
    a.show_pdf_page(pymupdf.Rect(40, 40, 297, 265) + PAD, sheet, 0, clip=NEUTRAL_BOX + PAD)
    a.show_pdf_page(pymupdf.Rect(315, 40, 572, 240) + PAD, sheet, 3, clip=tw + PAD)
    a.show_pdf_page(pymupdf.Rect(40, 283, 297, 583) + PAD, sheet, 3, clip=nt + PAD)
    a.show_pdf_page(pymupdf.Rect(315, 258, 572, 458) + PAD, sheet, 3, clip=bl + PAD)
    b = ch.new_page(width=W, height=H)
    for dst, s in zip(SLOT, SMALL_ADD):
        r = SLOT[s] + PAD
        b.show_pdf_page(pymupdf.Rect(dst.x0, dst.y0, dst.x0 + r.width, dst.y0 + r.height)
                        + (-1, -1, -1, -1), wdoc, 2, clip=r)
    ch.set_metadata({**sheet.metadata, "title": "Osho Signature RRP Stickers - updated 11 Dec"})
    ch.save(OUT_CHANGED, garbage=4, deflate=True)
    print("Wrote", OUT_CHANGED)

    # ---- every sticker changed since the original sheet: Neutral Notes, Shade Script
    # (corrections) and the books with new fabrics - Tweed Textures, Boucle Luxe,
    # Woven Studio, Jute Craft, Matt Fiber, Natural Theory - and Cloud Sheer (new book)
    fx = pymupdf.open()
    f = fx.new_page(width=W, height=H)
    f.show_pdf_page(pymupdf.Rect(40, 40, 297, 265) + PAD, sheet, 0, clip=NEUTRAL_BOX + PAD)
    f.show_pdf_page(pymupdf.Rect(315, 40, 572, 265) + PAD, sheet, 0, clip=SHADE_BOX + PAD)
    f.show_pdf_page(pymupdf.Rect(40, 283, 297, 483) + PAD, sheet, 3, clip=tw + PAD)
    f.show_pdf_page(pymupdf.Rect(315, 283, 572, 483) + PAD, sheet, 3, clip=bl + PAD)
    g = fx.new_page(width=W, height=H)
    g.show_pdf_page(pymupdf.Rect(40, 40, 297, 340) + PAD, sheet, 3, clip=nt + PAD)
    g.show_pdf_page(pymupdf.Rect(315, 40, 572, 340) + PAD, sheet, 1,      # Cloud Sheer,
                    clip=base.FREE_BOX + PAD)                             # added earlier
    for col, s in zip(COLS, SMALL_ADD):                   # Woven Studio, Jute Craft, Matt Fiber
        r = SLOT[s] + PAD
        g.show_pdf_page(pymupdf.Rect(col[0], 358, col[0] + r.width, 358 + r.height)
                        + (-1, -1, -1, -1), wdoc, 2, clip=r)
    fx.set_metadata({**sheet.metadata, "title": "Osho Signature RRP Stickers - corrected 16 Dec"})
    fx.save(OUT_FIXED, garbage=4, deflate=True)
    print("Wrote", OUT_FIXED)


if __name__ == "__main__":
    main()
