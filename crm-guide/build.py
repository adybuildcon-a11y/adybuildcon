"""Osho Decor - CRM & WhatsApp message guide.

Writes output/osho_decor_crm_guide.html (rendered to PDF by render.js) and
output/Osho_Decor_WhatsApp_Templates.txt (copy-paste text, WhatsApp *bold* kept).

Run:  python3 build.py && node render.js
"""

import html
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")
FONTS = "../../festival-posts/assets/fonts"
LOGO = "../../festival-posts/assets/osho-decor-logo.png"

SIGN = "\nRegards,\n{Your Name}\nOsho Decor"

# (group, title, shortcut, use when, message)
T = [
    ("New parties & enquiries", "Welcome – new party", "/welcome",
     "Same day the party's account is created in the CRM.",
     "Dear {Contact Name} ji,\n"
     "Thank you for partnering with *Osho Decor*. *M/s {Firm Name}* is now registered "
     "as our trade partner.\n\n"
     "• Party code: *{Party Code}*\n"
     "• Your contact person: {Your Name}, {Mobile}\n"
     "• Payment terms: {Credit Days} days\n\n"
     "Our trade price list is attached. We supply curtain and blackout fabrics from our "
     "Panipat and Surat warehouses – share your requirement anytime.\n\n"
     "We look forward to a long business association.\n" + SIGN),

    ("New parties & enquiries", "Enquiry / order query", "/enquiry",
     "Reply to any enquiry within 2 working hours.",
     "Dear {Contact Name} ji,\n"
     "Thank you for your enquiry for *{Article} – {Shade}*.\n\n"
     "• Trade rate: *₹{Rate}/mtr* (GST extra)\n"
     "• Width: {Width} inch\n"
     "• Stock available: {Qty} mtr\n"
     "• Dispatch: {Days} working days\n\n"
     "Please confirm the quantity and shade, and we will book your order.\n" + SIGN),

    ("Orders & delivery", "Order created", "/ordercreated",
     "As soon as the order is entered in the system.",
     "Dear {Contact Name} ji,\n"
     "Thank you for your order. It has been booked in our system.\n\n"
     "• Order no.: *{Order No.}*\n"
     "• Article / shade: {Article} – {Shade}\n"
     "• Quantity: {Qty} mtr\n\n"
     "We will share the confirmation and dispatch date shortly.\n" + SIGN),

    ("Orders & delivery", "Order confirmation", "/confirm",
     "When stock is allocated and the dispatch date is fixed.",
     "Dear {Contact Name} ji,\n"
     "Your order *{Order No.}* is confirmed.\n\n"
     "• {Article} – {Shade}: {Qty} mtr @ ₹{Rate}/mtr\n"
     "• Lot no.: {Lot No.}\n"
     "• Dispatch from: {Panipat / Surat} warehouse\n"
     "• Expected dispatch: *{Dispatch Date}*\n\n"
     "Kindly reply *OK* to proceed.\n" + SIGN),

    ("Orders & delivery", "Dispatch & delivery time", "/dispatch",
     "On the day of dispatch, with the invoice and LR copy.",
     "Dear {Contact Name} ji,\n"
     "Your order *{Order No.}* has been dispatched today.\n\n"
     "• Transport: {Transporter}\n"
     "• LR / docket no.: {LR No.}\n"
     "• Rolls / bales: {Count}\n"
     "• Expected delivery: *{Delivery Date}* ({Days} days)\n\n"
     "Invoice attached. Kindly check the goods on receipt and inform us of any issue "
     "within 48 hours.\n" + SIGN),

    ("Orders & delivery", "Delivery delay", "/delay",
     "The moment a delay is known – before the party asks.",
     "Dear {Contact Name} ji,\n"
     "We regret to inform you that your order *{Order No.}* is delayed due to {Reason}.\n\n"
     "New expected dispatch: *{New Date}*\n\n"
     "We sincerely apologise for the inconvenience and will keep you updated.\n" + SIGN),

    ("Stock & production", "Not available at Panipat / Surat warehouse", "/warehouse",
     "When the article is not at the warehouse the order would ship from.",
     "Dear {Contact Name} ji,\n"
     "*{Article} – {Shade}* is currently not available at our {Panipat / Surat} warehouse.\n\n"
     "• Available at our {Other} warehouse – dispatch in *{Days} days*\n"
     "• Similar shade in stock: {Alternative}\n\n"
     "Please let us know which option suits you.\n" + SIGN),

    ("Stock & production", "Out of stock update", "/outofstock",
     "When an ordered or enquired article runs out.",
     "Dear {Contact Name} ji,\n"
     "An update on *{Article} – {Shade}*: it is currently out of stock.\n\n"
     "• Fresh stock expected: *{Date}*\n"
     "• Similar options in stock: {Alternatives}\n\n"
     "Shall we reserve your quantity from the fresh lot, or send an alternative?\n" + SIGN),

    ("Stock & production", "Machine fault – weaving / dyeing", "/production",
     "When a weaving or dyeing breakdown affects a party's order.",
     "Dear {Contact Name} ji,\n"
     "Due to a technical issue in our {weaving / dyeing} unit, production of "
     "*{Article}* is delayed for a few days.\n\n"
     "Your order *{Order No.}* is now expected by *{New Date}*.\n\n"
     "Our team is working on priority. We apologise for the inconvenience and thank "
     "you for your patience.\n" + SIGN),

    ("Payments", "Payment reminder", "/payreminder",
     "3 days before the due date, and again on the due date.",
     "Dear {Contact Name} ji,\n"
     "Greetings from Osho Decor.\n\n"
     "This is a gentle reminder that *₹{Amount}* against invoice *{Invoice No.}* "
     "dated {Invoice Date} (M/s {Firm Name}) is due on *{Due Date}*.\n\n"
     "Bank / UPI details: {Bank Details}\n\n"
     "Thank you for your continued support.\n" + SIGN),

    ("Payments", "No response – payment follow-up", "/payfollowup",
     "7 days after the due date with no reply or payment. Call the same day.",
     "Dear {Contact Name} ji,\n"
     "We have tried to reach you regarding the pending payment of *₹{Amount}* "
     "(invoice {Invoice No.}).\n\n"
     "We understand you may be busy. Kindly share a convenient time to talk, or the "
     "expected payment date, so we can update our records.\n\n"
     "Looking forward to your reply.\n" + SIGN),

    ("Payments", "30 days overdue – total outstanding", "/overdue",
     "When any bill crosses 30 days. Attach the ledger statement.",
     "Dear {Contact Name} ji,\n"
     "As per our records, the account of *M/s {Firm Name}* shows:\n\n"
     "• Overdue (30+ days): *₹{Overdue Amount}*\n"
     "• Total outstanding: *₹{Total Outstanding}*\n\n"
     "Statement attached. We request you to clear the overdue amount by *{Date}*.\n"
     "If already paid, please share the payment details so we can update our records.\n"
     + SIGN),

    ("Payments", "Fabric on hold – dues pending", "/hold",
     "A new order is ready but the party has overdue dues.",
     "Dear {Contact Name} ji,\n"
     "Your order *{Order No.}* is packed and ready.\n\n"
     "As per our credit policy, dispatch is on hold due to an overdue amount of "
     "*₹{Overdue Amount}* (total outstanding ₹{Total Outstanding}).\n\n"
     "We will dispatch within 24 hours of receiving the payment. We value our "
     "association and thank you for your cooperation.\n" + SIGN),

    ("After-sales & relationship", "Return – lot variation / wrong article", "/return",
     "When a party reports lot variation or a wrong article.",
     "Dear {Contact Name} ji,\n"
     "We are sorry for the trouble with order *{Order No.}* ({lot variation / wrong article}).\n\n"
     "Kindly share photos of the fabric with the roll tag and lot number, and keep the "
     "material uncut.\n\n"
     "We will arrange the {replacement / pickup / credit note} within *{Days} working "
     "days*. Thank you for bringing this to our notice.\n" + SIGN),

    ("After-sales & relationship", "Inactive party", "/inactive",
     "No order for 60 days. Send once; follow with a call after 7 days.",
     "Dear {Contact Name} ji,\n"
     "Greetings from Osho Decor. It has been a while since your last order, and we "
     "would love to serve you again.\n\n"
     "We have added new collections: *{New Collections}*.\n\n"
     "Shall we send you our latest trade price list and sample books? Our team can "
     "also visit your store.\n" + SIGN),
]

RULES = [
    ("Reply fast", "Every message answered within 2 working hours (10 AM – 8 PM, Mon – Sat)."),
    ("Name first", "Greet the owner: “Dear {Contact Name} ji”. Use the firm name (M/s …) on payment messages."),
    ("Short & clear", "One message, one topic. Amounts, dates and order numbers in *bold*."),
    ("Show proof", "Attach the invoice, ledger statement, LR copy or photos with the message."),
    ("Bad news early", "Inform delays, stock-outs and holds before the party has to ask."),
    ("Firm, never rude", "Payment messages state policy politely. No threats, no capital letters."),
    ("Call when upset", "Complaint or angry reply: call first, then confirm in writing."),
    ("Log everything", "Record each message, reply and promised date in the CRM the same day."),
]

LADDER = [
    ("3 days before due", "Payment reminder", "/payreminder"),
    ("Due date", "Payment reminder", "/payreminder"),
    ("+7 days, no reply", "Follow-up + phone call", "/payfollowup"),
    ("30+ days", "Overdue + statement", "/overdue"),
    ("New order, dues open", "Fabric on hold", "/hold"),
    ("45+ days", "Proprietor calls the party", "call"),
]

PLACEHOLDERS = ["{Contact Name}", "{Firm Name}", "{Your Name}", "{Mobile}", "{Party Code}", "{Order No.}",
                "{Invoice No.}", "{Amount}", "{Due Date}", "{Article}", "{Shade}", "{Qty}",
                "{Rate}", "{Lot No.}", "{LR No.}"]


def wa_html(text):
    """WhatsApp text -> HTML: *bold*, {placeholders} highlighted, line breaks kept."""
    t = html.escape(text)
    t = re.sub(r"\*([^*\n]+)\*", r"<b>\1</b>", t)
    t = re.sub(r"\{([^}]+)\}", r'<span class="ph">\1</span>', t)
    return t.replace("\n", "<br>")


def build_html():
    groups = []
    for g, *_ in T:
        if g not in groups:
            groups.append(g)
    css = f"""
@font-face{{font-family:PP;src:url({FONTS}/Poppins-Regular.ttf);font-weight:400}}
@font-face{{font-family:PP;src:url({FONTS}/Poppins-Medium.ttf);font-weight:500}}
@font-face{{font-family:PP;src:url({FONTS}/Poppins-SemiBold.ttf);font-weight:600}}
@font-face{{font-family:PP;src:url({FONTS}/Poppins-Light.ttf);font-weight:300}}
@page{{size:A4;margin:14mm 13mm 15mm}}
:root{{--plum:#22122E;--pink:#E20886;--pinkL:#FCE4F1;--ivory:#FBF6EE;--ink:#241B2B;
--muted:#6B6170;--line:#E9DFD3;--wa:#E8F7DD;--waL:#CFE9BD}}
*{{box-sizing:border-box;margin:0;padding:0}}
body{{font-family:PP,sans-serif;color:var(--ink);font-size:8.6pt;line-height:1.45}}
.top{{display:flex;justify-content:space-between;align-items:flex-end;
border-bottom:2px solid var(--pink);padding-bottom:8pt}}
.top img{{height:30pt}}
.top .t{{text-align:right}}
.top h1{{font-size:17pt;font-weight:600;color:var(--plum);line-height:1.15}}
.top p{{color:var(--muted);font-size:8.4pt}}
h2{{font-size:11pt;font-weight:600;color:var(--plum);margin:13pt 0 6pt;
display:flex;align-items:center;gap:6pt}}
h2:before{{content:"";width:4pt;height:12pt;background:var(--pink);border-radius:2pt}}
.lead{{color:var(--muted);margin-bottom:6pt}}
.rules{{display:grid;grid-template-columns:1fr 1fr;gap:5pt 8pt}}
.rule{{display:flex;gap:7pt;background:var(--ivory);border:1px solid var(--line);
border-radius:6pt;padding:6pt 8pt}}
.rule .n{{flex:none;width:16pt;height:16pt;border-radius:50%;background:var(--pink);color:#fff;
font-weight:600;font-size:8pt;display:flex;align-items:center;justify-content:center}}
.rule b{{font-weight:600;color:var(--plum)}}
.ladder{{display:grid;grid-template-columns:repeat(6,1fr);gap:0;margin-top:4pt}}
.step{{position:relative;padding:0 4pt;text-align:center}}
.step .dot{{width:12pt;height:12pt;border-radius:50%;background:#fff;border:3px solid var(--pink);
margin:0 auto 5pt;position:relative;z-index:2}}
.step:last-child .dot{{background:var(--plum);border-color:var(--plum)}}
.step:before{{content:"";position:absolute;top:5pt;left:0;right:0;height:2pt;background:var(--pinkL);z-index:1}}
.step:first-child:before{{left:50%}} .step:last-child:before{{right:50%}}
.step .w{{font-weight:600;color:var(--plum);font-size:8pt;line-height:1.25}}
.step .a{{font-size:7.6pt;color:var(--muted);line-height:1.3;margin-top:2pt}}
.code{{display:inline-block;font-family:PP;font-weight:500;font-size:7.4pt;color:var(--pink);
background:var(--pinkL);border-radius:8pt;padding:0 6pt;margin-top:3pt}}
table.idx{{width:100%;border-collapse:collapse;font-size:8.1pt}}
table.idx th{{text-align:left;font-weight:600;color:#fff;background:var(--plum);padding:4pt 6pt}}
table.idx td{{padding:3.2pt 6pt;border-bottom:1px solid var(--line);vertical-align:top}}
table.idx tr.g td{{background:var(--ivory);font-weight:600;color:var(--plum);padding-top:4pt}}
table.idx td.c{{white-space:nowrap}}
.how{{display:grid;grid-template-columns:1.15fr 1fr;gap:10pt;margin-top:2pt}}
.box{{border:1px solid var(--line);border-radius:6pt;padding:7pt 9pt}}
.box ol{{padding-left:13pt}} .box li{{margin-bottom:2pt}}
.ph{{color:var(--pink);font-weight:500}}
.phs{{display:flex;flex-wrap:wrap;gap:3pt;margin-top:4pt}}
.phs span{{background:var(--pinkL);color:var(--pink);border-radius:8pt;padding:0 6pt;font-size:7.6pt}}
.page{{break-before:page}}
.sec{{break-after:avoid;font-size:12pt;font-weight:600;color:var(--plum);margin:14pt 0 7pt;padding-bottom:4pt;
border-bottom:1px solid var(--line)}}
.sec span{{color:var(--pink)}}
.cards{{display:grid;grid-template-columns:1fr 1fr;gap:9pt;margin-bottom:12pt}}
.card{{border:1px solid var(--line);border-radius:8pt;padding:8pt 9pt 9pt;break-inside:avoid;
background:#fff}}
.card .h{{display:flex;align-items:center;gap:6pt}}
.card .num{{flex:none;width:18pt;height:18pt;border-radius:5pt;background:var(--plum);color:#fff;
font-weight:600;font-size:8.4pt;display:flex;align-items:center;justify-content:center}}
.card .title{{font-weight:600;color:var(--plum);font-size:9.4pt;line-height:1.2;flex:1}}
.card .when{{color:var(--muted);font-size:7.8pt;margin:4pt 0 6pt}}
.card .when b{{color:var(--ink);font-weight:500}}
.bubble{{background:var(--wa);border-radius:2pt 9pt 9pt 9pt;padding:7pt 9pt;font-size:8.3pt;
line-height:1.45;position:relative;border:1px solid var(--waL)}}
.bubble b{{font-weight:600}}
.foot{{margin-top:6pt;color:var(--muted);font-size:7.6pt;text-align:center}}
"""
    idx_rows, n = [], 0
    for g in groups:
        idx_rows.append(f'<tr class="g"><td colspan="3">{g}</td></tr>')
        for gg, title, code, when, _ in T:
            if gg == g:
                n += 1
                idx_rows.append(f'<tr><td>{n}. {html.escape(title)}</td>'
                                f'<td>{html.escape(when)}</td><td class="c"><span class="code">{code}</span></td></tr>')

    rules = "".join(f'<div class="rule"><div class="n">{i}</div><div><b>{a}.</b> '
                    f'{wa_html(b).replace("<b>", "").replace("</b>", "")}</div></div>'
                    for i, (a, b) in enumerate(RULES, 1))
    ladder = "".join(f'<div class="step"><div class="dot"></div><div class="w">{w}</div>'
                     f'<div class="a">{a}</div>'
                     + (f'<span class="code">{c}</span>' if c.startswith("/") else "")
                     + "</div>" for w, a, c in LADDER)
    phs = "".join(f"<span>{p}</span>" for p in PLACEHOLDERS)

    page1 = f"""
<div class="top"><img src="{LOGO}" alt="Osho Decor">
<div class="t"><h1>CRM &amp; WhatsApp Message Guide</h1>
<p>For our B2B trade parties – dealers &amp; furnishing stores · 15 templates</p></div></div>

<h2>How we look after our trade parties</h2>
<div class="rules">{rules}</div>

<h2>Payment follow-up – what to send, when</h2>
<p class="lead">Follow the steps in order. Stop as soon as the party pays or commits to a date, and log that date in the CRM.</p>
<div class="ladder">{ladder}</div>

<h2>Using the templates</h2>
<div class="how">
<div class="box"><ol>
<li>Pick the template for the situation (index on the next page).</li>
<li>Replace every <span class="ph">pink field</span> – never send a message with a field left in.</li>
<li>Bold in WhatsApp = text between *asterisks*. The copy-paste file keeps them.</li>
<li>Save each template as a WhatsApp Business <b>Quick Reply</b> under its shortcut, e.g. type <span class="code">/payreminder</span> to insert it.</li>
<li>Send between 10 AM and 8 PM. No payment messages on Sundays or festival days.</li>
</ol></div>
<div class="box"><b style="color:var(--plum);font-weight:600">Common fields</b>
<div class="phs">{phs}</div></div>
</div>
"""
    page2 = f"""
<div class="page"></div>
<h2 style="margin-top:0">Template index</h2>
<table class="idx"><tr><th>Template</th><th>Send when</th><th>Shortcut</th></tr>{''.join(idx_rows)}</table>
"""
    cards_html, n = [], 0
    for g in groups:
        cards = []
        for gg, title, code, when, msg in T:
            if gg != g:
                continue
            n += 1
            cards.append(f"""<div class="card"><div class="h"><div class="num">{n}</div>
<div class="title">{html.escape(title)}</div><span class="code" style="margin:0">{code}</span></div>
<div class="when"><b>Send:</b> {html.escape(when)}</div>
<div class="bubble">{wa_html(msg)}</div></div>""")
        cards_html.append(f'<div class="sec"><span>{g}</span></div><div class="cards">{"".join(cards)}</div>')

    body = (page1 + page2 + "".join(cards_html)
            + '<p class="foot">Osho Decor · CRM &amp; WhatsApp Message Guide · for internal use</p>')
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<title>Osho Decor – CRM &amp; WhatsApp Message Guide</title><style>{css}</style></head>
<body>{body}</body></html>"""


def build_txt():
    lines = ["OSHO DECOR – WHATSAPP MESSAGE TEMPLATES",
             "Replace every {field} before sending. *Text between asterisks* shows bold in WhatsApp.",
             ""]
    n = 0
    for g in dict.fromkeys(x[0] for x in T):
        lines += ["=" * 60, g.upper(), "=" * 60, ""]
        for gg, title, code, when, msg in T:
            if gg == g:
                n += 1
                lines += [f"{n}. {title}   [Quick Reply shortcut: {code}]",
                          f"Send: {when}", "-" * 60, msg, "", ""]
    return "\n".join(lines)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "osho_decor_crm_guide.html"), "w", encoding="utf-8") as f:
        f.write(build_html())
    with open(os.path.join(OUT, "Osho_Decor_WhatsApp_Templates.txt"), "w", encoding="utf-8") as f:
        f.write(build_txt())
    print("Wrote HTML and TXT;", len(T), "templates")
