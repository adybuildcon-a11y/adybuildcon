"""Correct the two original Textura Homes price-list PDFs in place.

The original pages are reused as-is (same fonts, colours, lines and spacing);
only the affected rows are moved, duplicated or have their text replaced.

Corrections
  * Osho Signature list: Cloud Sheer book (16 designs) added to the Elite
    Edition after Thread Touch, S.No 71-86.
    Rate = dealer cut rate + 15 (above 200) / + 10 (below 200), rounded up to
    the next multiple of 5; RRP = rate x 2.5 rounded up to the next 10.
  * Osho Signature list, 11 Dec owner corrections (see SIG_BOOKS): Tierra Rs.350;
    Tweed Textures 7, Boucle Luxe 6, Woven Studio 5, Jute Craft = Timber + Harbor,
    Matt Fiber + Zeta, Natural Theory 23 designs at the owner's handwritten rates.
  * Textura Homes list: Cloud Sheer added as Elite Edition book 14 after
    Thread Touch; Your Price = the dealer cut rate on the Cloud Sheer card, Cut and
    Roll by the list's own rule.
  * Osho Signature list, 16 Dec: every RRP = rate x 2.5 rounded up to 10 - Duke
    ( Printed ) 640 -> 770, Leon 1175 -> 1180.
  * Textura Homes list, 11 Dec (see TX_BOOKS): the same book changes as the Osho
    Signature list, at trade rates (Your Price).
  * Premiere Texture-1 and Premiere Texture-2 each list
        Cera  - Rate Rs. 365 / RRP 920
        Clare - Rate Rs. 285 / RRP 720
    (Osho Signature list), and Cera Rs.365 / Clare Rs.285 Your Price with matching
    Cut and Roll rates (Textura Homes list). Later serial numbers shift accordingly.
  * Textura Homes list: "Crom" -> "Croma".
  * Osho Signature list: Jute Craft RRP "990" set in Arial like every other cell
    (it was the only cell in Calibri).

Run:  python3 correct_price_lists.py
"""

import os

import pymupdf

HERE = os.path.dirname(os.path.abspath(__file__))
SRC_SIG = os.path.join(HERE, "original", "SIGNATURE_PRICE_LIST_1.pdf")
SRC_TEX = os.path.join(HERE, "original", "Textura_Homes_Price_List_Final.pdf")
OUT_SIG = os.path.join(HERE, "SIGNATURE_PRICE_LIST.pdf")
OUT_TEX = os.path.join(HERE, "Textura_Homes_Price_List.pdf")


def spans(page):
    for b in page.get_text("dict")["blocks"]:
        for line in b.get("lines", []):
            for s in line["spans"]:
                yield s


def find(page, text, near_y=None):
    """Span with exactly this text (closest to near_y if several)."""
    hits = [s for s in spans(page) if s["text"].strip() == text]
    if near_y is not None:
        hits = [s for s in hits if abs(s["bbox"][1] - near_y) < 4]
    if len(hits) != 1:
        raise ValueError(f"{text!r} near {near_y}: {len(hits)} matches on page {page.number}")
    return hits[0]


def replace(page, edits, font, fontbuffer=None, fontbuffers=None):
    """edits: list of (span, new_text, align). Removes old glyphs, writes new text
    with the same font, size, colour and baseline."""
    edits = [e if len(e) == 4 else (*e, {}) for e in edits]
    for s, _, _, _ in edits:
        r = pymupdf.Rect(s["bbox"])
        page.add_redact_annot(r + (0.3, 0.6, -0.3, -0.6), fill=False)
    page.apply_redactions(images=pymupdf.PDF_REDACT_IMAGE_NONE,
                          graphics=pymupdf.PDF_REDACT_LINE_ART_NONE,
                          text=pymupdf.PDF_REDACT_TEXT_REMOVE)
    if fontbuffer:
        page.insert_font(fontname="ArialMT", fontbuffer=fontbuffer)
    for name, buf in (fontbuffers or {}).items():
        page.insert_font(fontname=name, fontbuffer=buf)
    for s, new, align, opt in edits:
        fname, fobj, size = font(s)
        x0, x1 = s["bbox"][0], s["bbox"][2]
        width = fobj.text_length(new, size)
        x = {"left": x0, "center": (x0 + x1 - width) / 2, "right": x1 - width}[align]
        c = s["color"]
        color = ((c >> 16 & 255) / 255, (c >> 8 & 255) / 255, (c & 255) / 255)
        page.insert_text((x, opt.get("y", s["origin"][1])), new, fontname=fname, fontsize=size,
                         color=opt.get("color", color))


def place(dst_page, src_doc, pno, y0, y1, dst_y):
    w = dst_page.rect.width
    dst_page.show_pdf_page(pymupdf.Rect(0, dst_y, w, dst_y + (y1 - y0)), src_doc, pno,
                           clip=pymupdf.Rect(0, y0, w, y1))


# ---------------------------------------------------------------------------
# Cloud Sheer (Elite Edition, after Thread Touch).  Dealer cut rates from the
# Cloud Sheer card; list rate = dealer + 15 (above 200) or + 10 (below 200), then
# rounded UP to the next multiple of 5.  RRP follows the list's own rule
# (rate x 2.5, rounded up to the next 10 - matches the list's rows).
CLOUD_SHEER = [("Aston", 270), ("Aston Stripe", 270), ("Candid", 175), ("Intel", 175),
               ("Vistara", 175), ("Pulse", 299), ("Crown", 149), ("Velora", 199),
               ("Mist", 199), ("4216", 199), ("4218", 199), ("4202", 249), ("4205", 249),
               ("4210", 249), ("4213", 249), ("4221", 249)]


def list_rate(dealer):
    up = dealer + (15 if dealer > 200 else 10)
    return -(-up // 5) * 5


def rrp(rate):
    return -(-rate * 25 // 100) * 10


# Osho Signature list from the Drift Sheer row 31 onward: (collection, [(design, rate, rrp)])
# rrp None = the list's rule (rate x 2.5, rounded up to the next 10).  Existing rows keep
# their printed RRP exactly.  None as a collection = the blank row + ELITE EDITION banner.
SIG_BOOKS = [
    ("Drift Sheer", [("Samara", 170, 430), ("Ultra", 220, 550), ("Turkey", 220, 550),
                     ("Duke", 255, 640), ("Lava", 255, 640), ("Icon", 255, 640),
                     ("Lux", 255, 640), ("Swiss Linen", 255, 640), ("Coral", 280, 700),
                     ("Waffle", 280, 700), ("Shine", 280, 700), ("Brill", 385, 970)]),
    (None, []),
    # 11 Dec: Tweed Textures 7 fabrics - Coral, Waffle, Duke added.
    ("Tweed Textures", [("Atom", 415, 1040), ("Basalt", 415, 1040), ("Mosaic", 415, 1040),
                        ("Overton", 415, 1040), ("Coral", 280, None), ("Waffle", 280, None),
                        ("Duke", 255, None)]),
    # 11 Dec: Boucle Luxe 6 fabrics - Aston, Aston Stripe Rs.285 added.
    ("Boucle Luxe", [("Eden", 445, 1120), ("Leon", 470, None), ("Alberta", 445, 1120),
                     ("Nordic", 495, 1240), ("Aston", 285, None), ("Aston Stripe", 285, None)]),
    # 11 Dec: Woven Studio 5 fabrics - Intel Rs.190, Pulse Rs.315 added.
    ("Woven Studio", [("Vienna", 415, 1040), ("Alaska", 470, 1180), ("Darwin", 470, 1180),
                      ("Intel", 190, None), ("Pulse", 315, None)]),
    ("Blackout 100", [("Lunar Line", 470, 1180), ("Dusk", 470, 1180), ("Opaque", 520, 1300)]),
    ("Dark Drape", [("Belgium", 465, 1170), ("Pixel", 465, 1170)]),
    # 11 Dec: Jute Craft = Timber and Harbor only, Rs.335 each.
    ("Jute Craft", [("Timber", 335, None), ("Harbor", 335, None)]),
    # 11 Dec: Matt Fiber - Zeta Rs.515 added.
    ("Matt Fiber", [("Prestige", 495, 1240), ("Zeta", 515, None)]),
    ("Softline", [("Velvet", 385, 970)]),
    ("Premiere Texture-1", [("Cera", 365, 920), ("Clare", 285, 720)]),
    ("Premiere Texture-2", [("Cera", 365, 920), ("Clare", 285, 720)]),
    # 11 Dec: Natural Theory from the owner's marked card - the handwritten cut rates
    # are the list rates (they replace the single "Natural Base" row).
    ("Natural Theory", [(q, 395, None) for q in ("4207", "4223")]
                       + [(q, 445, None) for q in ("4201", "4203", "4204", "4206", "4208",
                                                   "4209", "4211", "4212", "4214", "4215",
                                                   "4217", "4219", "4220", "4222")]
                       + [(q, 215, None) for q in ("4216", "4218")]
                       + [(q, 270, None) for q in ("4202", "4205", "4210", "4213", "4221")]),
    ("Foldscape", [("Kenya", 365, 920), ("Cera", 365, 920)]),
    ("Thread Touch", [("Zeta + Embroidery", 680, 1700), ("Zeta", 515, 1290)]),
    ("Cloud Sheer", [(n, list_rate(d), None) for n, d in CLOUD_SHEER]),
]
FIRST_SNO = 31                      # Drift Sheer 1-30 stay on the original page 1
TIERRA = (350, None)                # 11 Dec: Neutral Notes Tierra Rs.350


def correct_signature():
    """Rebuilds the Osho Signature list from the original by stacking the original
    table-row strips (same fonts, colours, lines and spacing) and writing only the text.

      * Page 1 is the original page; Neutral Notes Tierra Rs.350 / RRP 880.
      * Pages 2 onward follow SIG_BOOKS, serial numbers running on from 31.
    """
    src = pymupdf.open(SRC_SIG)
    bufs = {}
    for f in src.get_page_fonts(1):
        for name in ("ArialMT", "Arial-BoldMT"):
            if f[3].endswith("+" + name):
                bufs[name] = src.extract_font(f[0])[3]
    fonts = {n: pymupdf.Font(fontbuffer=b) for n, b in bufs.items()}

    def font(s):
        name = "Arial-BoldMT" if "Bold" in s["font"] else "ArialMT"
        return name, fonts[name], s["size"]

    def edit(page, edits):
        replace(page, edits, font, fontbuffers=bufs)

    pitch = 14.1166
    row = lambda k: 71.28 + k * pitch        # top of table row k on pages 2/3
    y_text = lambda k: row(k) + 1.9          # top of the text in row k

    def cell(page, k, x0):
        hits = [s for s in spans(page) if abs(s["bbox"][1] - y_text(k)) < 4
                and abs(s["bbox"][0] - x0) < 3.5]
        if len(hits) != 1:
            raise ValueError(f"row {k} x {x0}: {len(hits)} spans on page {page.number}")
        return hits[0]

    def rrp_cell(page, k):
        hits = [s for s in spans(page) if abs(s["bbox"][1] - y_text(k)) < 4 and s["bbox"][0] > 470]
        assert len(hits) == 1, (page.number, k, hits)
        return hits[0]

    SNO, COLL, DESIGN, RATE, HDR = 101.5, 145.39, 230.09, 353.94, 74.11

    # ---- the row sequence after page 1
    items, sno = [], FIRST_SNO
    for coll, rows in SIG_BOOKS:
        if coll is None:
            items += [("blank",), ("elite",)]
            continue
        if coll != "Drift Sheer":                    # Drift Sheer header is on page 1
            items.append(("hdr", coll))
        short = "Premiere Texture" if coll.startswith("Premiere Texture") else coll
        for design, rate, r in rows:
            items.append(("row", sno, short, design, rate, r if r is not None else rrp(rate)))
            sno += 1

    # ---- templates: original page 2 rows 0-11 are data rows, these are headers
    DATA_K = list(range(12))
    HDR_K = [19, 24, 28, 32, 37, 39]       # clean header rows (14 touches the gold banner, 45 has a stray rule)
    n_rows = sum(1 for i in items if i[0] == "row")
    n_hdr = sum(1 for i in items if i[0] == "hdr")
    n_copies = max(-(-n_rows // len(DATA_K)), -(-n_hdr // len(HDR_K)))

    work = pymupdf.open(SRC_SIG)
    for _ in range(n_copies):
        work.fullcopy_page(1)
    copies = list(range(3, 3 + n_copies))

    # page 1: Tierra; 16 Dec: Duke ( Printed ) RRP 640 -> 770 (Rs.305 x 2.5, up to 10)
    p1 = work[0]
    tierra = find(p1, "Tierra")
    y = tierra["bbox"][1]
    rate, r = TIERRA
    yd = find(p1, "Duke ( Printed )")["bbox"][1]
    edit(p1, [(find(p1, "Rs. 330", y), f"Rs. {rate}", "right"),
              (find(p1, "830", y), str(r if r is not None else rrp(rate)), "center"),
              (find(p1, "640", yd), str(rrp(305)), "center")])

    # allocate a template slot to every item and collect the text edits per copy page
    slots, per_page = [], {c: [] for c in copies}
    di = hi = 0
    for it in items:
        if it[0] == "row":
            c, k = copies[di // 12], DATA_K[di % 12]
            di += 1
            pg = work[c]
            _, n, coll, design, rate, r = it
            per_page[c] += [(cell(pg, k, SNO), str(n), "center"),
                            (cell(pg, k, COLL), coll, "left"),
                            (cell(pg, k, DESIGN), design, "left"),
                            (cell(pg, k, RATE), f"Rs. {rate}", "right"),
                            (rrp_cell(pg, k), str(r), "center")]
        elif it[0] == "hdr":
            c, k = copies[hi // len(HDR_K)], HDR_K[hi % len(HDR_K)]
            hi += 1
            per_page[c].append((cell(work[c], k, HDR), it[1], "left"))
        else:
            c, k = 1, {"blank": 12, "elite": 13}[it[0]]
        slots.append((c, k))
    for c, edits in per_page.items():
        if edits:
            edit(work[c], edits)

    # ---- paginate: 49 table rows a page; no header left alone at a page foot;
    # the last page also carries the blank row + TERMS & NOTES (original page 3, row 4 on)
    PER_PAGE, TERMS_ROWS = 49, 6
    pages, cur = [], []
    for i, slot in enumerate(slots):
        if len(cur) == PER_PAGE or (len(cur) == PER_PAGE - 1 and items[i][0] == "hdr"):
            pages.append(cur)
            cur = []
        cur.append(slot)
    pages.append(cur)
    if len(pages[-1]) + TERMS_ROWS > PER_PAGE:
        pages.append([])

    out = pymupdf.open()
    out.insert_pdf(work, from_page=0, to_page=0)
    W, H = work[1].rect.width, work[1].rect.height
    for pi, strip in enumerate(pages):
        last = pi == len(pages) - 1
        pg = out.new_page(width=W, height=H)
        place(pg, work, 1, 0, row(0), 0)                      # page top, table top border
        for i, (c, k) in enumerate(strip):
            place(pg, work, c, row(k), row(k + 1), row(i))
        if last:
            place(pg, work, 2, row(4), H, row(len(strip)))    # blank row, terms & notes
        else:
            place(pg, work, 1, row(49), H, row(len(strip)))   # table bottom border

    out.set_metadata(src.metadata)
    out.save(OUT_SIG, garbage=4, deflate=True)
    return sno - 1


# ---------------------------------------------------------------------------
def correct_textura():
    """Page 1 is the original (Crom -> Croma).  Page 2 onward is rebuilt from TX_BOOKS
    with the original page-2 row strips, so fonts, lines and shading are unchanged."""
    src = pymupdf.open(SRC_TEX)
    helv = pymupdf.Font("helv")
    font = lambda s: ("helv", helv, s["size"])

    work = pymupdf.open(SRC_TEX)
    p1 = work[0]
    replace(p1, [(find(p1, "Crom"), "Croma", "left")], font)

    row = lambda k: 51 + k * 17               # page 2: row k top (header is 34-51)

    def cells(page, k):
        found = sorted((s for s in spans(page) if abs(s["bbox"][1] - (row(k) + 1.9)) < 3),
                       key=lambda s: s["bbox"][0])
        assert len(found) == 7, (k, [x["text"] for x in found])
        return found

    # ---- page 2 onward, rebuilt from SIG-style data: (edition, book no, collection,
    # [(design, your price)]).  Cut and Roll follow the list's own rule.  Rows are the
    # original page-2 row strips (white / grey by book number, as the list shades them).
    pages = textura_pages()
    tmpl = {False: 1, True: 5}                # original page 2: row 1 white, row 5 grey
    rows = [r for pg_rows in pages for r in pg_rows]
    need = {g: sum(1 for r in rows if r[1] % 2 == 0) if g else sum(1 for r in rows if r[1] % 2)
            for g in (False, True)}
    base_n = work.page_count
    n_copies = max(need.values())
    for _ in range(n_copies):
        work.fullcopy_page(1)
    used = {False: 0, True: 0}
    slots = []
    for ed, book, coll, design, your in rows:
        grey = book % 2 == 0
        c = base_n + used[grey]
        used[grey] += 1
        pg = work[c]
        k = tmpl[grey]
        new = [str(book), ed, coll, design, f"Rs.{your}",
               f"Rs.{int(your * 0.8075 + 0.5)}", f"Rs.{int(your * 0.7125 + 0.5)}"]
        align = ["center", "left", "left", "left", "right", "right", "right"]
        replace(pg, list(zip(cells(pg, k), new, align)), font)
        slots.append((c, k))

    out = pymupdf.open()
    out.insert_pdf(work, from_page=0, to_page=0)
    W, H = work[1].rect.width, work[1].rect.height       # (page handles go stale on copy)
    i = 0
    for pg_rows in pages:
        pg = out.new_page(width=W, height=H)
        place(pg, work, 1, 0, row(0), 0)                     # page top + column header
        for j in range(len(pg_rows)):
            c, k = slots[i]
            place(pg, work, c, row(k), row(k + 1), row(j))
            i += 1
        place(pg, work, 1, row(27), row(27) + 1, row(len(pg_rows)))   # table bottom line

    out.set_metadata(src.metadata)
    out.save(OUT_TEX, garbage=4, deflate=True)


# Textura Homes list from Drift Sheer "Brill" (top of page 2) onward.  Your Price = the
# trade (dealer) rate; the Osho Signature list rate is that plus its markup.
TX_BOOKS = [
    ("Millennium Edition", 8, "Drift Sheer", [("Brill", 370)]),
    ("Elite Edition", 1, "Tweed Textures", [("Atom", 399), ("Basalt", 399), ("Mosaic", 399),
                                           ("Overton", 399),
                                           # 11 Dec: as Drift Sheer Coral / Waffle / Duke
                                           ("Coral", 265), ("Waffle", 265), ("Duke", 240)]),
    ("Elite Edition", 2, "Boucle Luxe", [("Eden", 425), ("Leon", 450), ("Alberta", 425),
                                        ("Nordic", 475),
                                        ("Aston", 270), ("Aston Stripe", 270)]),   # 11 Dec
    ("Elite Edition", 3, "Woven Studio", [("Vienna", 399), ("Alaska", 450), ("Darwin", 450),
                                         ("Intel", 175), ("Pulse", 299)]),          # 11 Dec
    ("Elite Edition", 4, "Blackout 100", [("Lunar line", 450), ("Dusk", 450), ("Opaque", 499)]),
    ("Elite Edition", 5, "Dark Drape", [("Belgium", 445), ("Pixel", 445)]),
    # 11 Dec: Timber / Harbor - Signature Rs.335 less the list markup (no card rate given)
    ("Elite Edition", 6, "Jute Craft", [("Timber", 320), ("Harbor", 320)]),
    ("Elite Edition", 7, "Matt Fiber", [("Prestige", 475), ("Zeta", 490)]),          # 11 Dec
    ("Elite Edition", 8, "Softline", [("Velvet", 365)]),
    ("Elite Edition", 9, "Premiere Texture-1", [("Cera", 365), ("Clare", 285)]),
    ("Elite Edition", 10, "Premiere Texture-2", [("Cera", 365), ("Clare", 285)]),
    # 11 Dec: Natural Theory - the printed cut rates on the owner's card
    ("Elite Edition", 11, "Natural Theory",
     [(q, 375) for q in ("4207", "4223")]
     + [(q, 425) for q in ("4201", "4203", "4204", "4206", "4208", "4209", "4211", "4212",
                           "4214", "4215", "4217", "4219", "4220", "4222")]
     + [(q, 199) for q in ("4216", "4218")]
     + [(q, 249) for q in ("4202", "4205", "4210", "4213", "4221")]),
    ("Elite Edition", 12, "Foldscape", [("Kenya", 350), ("Cera", 350)]),
    ("Elite Edition", 13, "Thread Touch", [("Zeta + Embroidery", 650), ("Zeta", 490)]),
    ("Elite Edition", 14, "Cloud Sheer", CLOUD_SHEER),
]
TX_ROWS_PER_PAGE = 45                         # page 2 rows 51 .. 816 under the header


def textura_pages():
    rows = [(ed, book, coll, d, y) for ed, book, coll, items in TX_BOOKS for d, y in items]
    return [rows[i:i + TX_ROWS_PER_PAGE] for i in range(0, len(rows), TX_ROWS_PER_PAGE)]


if __name__ == "__main__":
    last = correct_signature()
    correct_textura()
    print("Wrote", OUT_SIG, f"(S.No 1-{last})")
    print("Wrote", OUT_TEX)
