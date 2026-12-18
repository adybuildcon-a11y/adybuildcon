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

OI = "Osho International | Osho Decor"
SIGN_ACC = "\nRegards,\nTeam Osho"
SIGN_SALES = SIGN_DISP = SIGN_PROD = SIGN_CARE = SIGN_ACC
SIGN_TEAM = "\nWarm regards,\nTeam Osho"
HELLO = "Dear Business Partner,\n\nGreetings from Osho International!\n\n"
POLICY = ("As an MSME-registered firm, we follow a strict credit policy:\n"
          "1. Maximum credit period is *30 days*, with up to 5 days of grace only at our discretion.\n"
          "2. Further orders cannot be processed until all outstanding dues are cleared.\n"
          "3. Our accounting software does not permit new invoices against overdue accounts.\n\n")

# (group, title, shortcut, use when, message)
T = [
    ("New parties & enquiries", "Welcome – new partner", "/welcome",
     "Same day the party is created in the CRM.",
     "🌿 *Welcome to Osho International | Osho Decor*\n\n"
     "Dear Business Partner,\n\n"
     "Warm greetings from Osho International – Osho Decor!\n\n"
     "We are delighted to welcome *M/s {Firm Name}* to our B2B partner network for architects, "
     "interior designers, decorators, dealers and hospitality professionals.\n\n"
     "🤝 *Our B2B partnership includes:*\n"
     "• Premium & curated collections\n"
     "• Dedicated business support\n"
     "• Product catalogues & samples\n"
     "• Competitive B2B pricing\n"
     "• Project-based assistance\n"
     "• Timely order & delivery support\n"
     "• Continuous access to new collections\n\n"
     "Your party code: *{Party Code}*\n\n"
     "We look forward to building a long-term and successful business relationship with you.\n"
     + SIGN_TEAM),

    ("New parties & enquiries", "Enquiry / order query", "/enquiry",
     "Reply to every enquiry within 2 working hours.",
     HELLO +
     "Thank you for your interest in *{Article} – {Shade}*. Please find the details below:\n\n"
     "• Rate: *₹{Rate}/mtr* (GST extra)\n"
     "• Width: {Width} inch\n"
     "• Available stock: {Qty} mtr\n"
     "• Dispatch: within {Days} working days\n\n"
     "Kindly confirm the required quantity and shade, and we will book your order on priority.\n"
     + SIGN_SALES),

    ("Orders & delivery", "Order received", "/ordercreated",
     "As soon as the order is entered in the system.",
     "📝 *Order Received*\n\n" + HELLO +
     "Thank you for your order. It has been booked in our system.\n\n"
     "• Order no.: *{Order No.}*\n"
     "• Article / shade: {Article} – {Shade}\n"
     "• Quantity: {Qty} mtr\n\n"
     "Our team will share the order confirmation and dispatch date shortly.\n" + SIGN_SALES),

    ("Orders & delivery", "Order confirmation", "/confirm",
     "When stock is ready and the dispatch date is fixed.",
     "✅ *Order Confirmed*\n\n" + HELLO +
     "Your order *{Order No.}* has been confirmed. Please find the details below:\n\n"
     "• {Article} – {Shade}: {Qty} mtr @ ₹{Rate}/mtr\n"
     "• Lot no.: {Lot No.}\n"
     "• Dispatch from: {Panipat / Surat} warehouse\n"
     "• Expected dispatch: *{Dispatch Date}*\n\n"
     "Kindly reply *OK* to proceed. For any change, please inform us before dispatch.\n"
     + SIGN_SALES),

    ("Orders & delivery", "Order dispatched – delivery time", "/dispatch",
     "On the day of dispatch, with the invoice and LR copy.",
     "🚚 *Order Dispatched*\n\n" + HELLO +
     "We are pleased to inform you that your order *{Order No.}* has been dispatched today.\n\n"
     "• Transport: {Transporter}\n"
     "• LR / docket no.: {LR No.}\n"
     "• Rolls / bales: {Count}\n"
     "• Expected delivery: *{Delivery Date}* ({Days} days)\n\n"
     "The invoice is attached. Kindly check the material on receipt and inform us of any "
     "concern within 48 hours.\n" + SIGN_DISP),

    ("Orders & delivery", "Delivery delay", "/delay",
     "As soon as a delay is known – before the party asks.",
     "*Update on Your Order*\n\n" + HELLO +
     "We regret to inform you that dispatch of your order *{Order No.}* is delayed due to {Reason}.\n\n"
     "Revised dispatch date: *{New Date}*\n\n"
     "We sincerely apologise for the inconvenience and are making every effort to dispatch it "
     "at the earliest. We will keep you updated.\n" + SIGN_DISP),

    ("Stock & production", "Not available at Panipat / Surat warehouse", "/warehouse",
     "When the fabric is not at the warehouse the order ships from.",
     "*Stock Availability Update*\n\n" + HELLO +
     "*{Article} – {Shade}* is currently not available at our {Panipat / Surat} warehouse. "
     "We can offer the following options:\n\n"
     "• Dispatch from our {Other} warehouse within *{Days} days*, or\n"
     "• A similar shade from ready stock: {Alternative}\n\n"
     "Kindly let us know your preference so we can proceed without delay.\n" + SIGN_SALES),

    ("Stock & production", "Out of stock update", "/outofstock",
     "When an ordered or enquired fabric runs out.",
     "*Out of Stock Update*\n\n" + HELLO +
     "Please note that *{Article} – {Shade}* is currently out of stock.\n\n"
     "• Fresh stock expected by: *{Date}*\n"
     "• Similar options in ready stock: {Alternatives}\n\n"
     "We would be happy to reserve your quantity from the fresh lot or send an alternative. "
     "Kindly share your preference.\n" + SIGN_SALES),

    ("Stock & production", "Alternative article suggestion", "/alternative",
     "When an article is out of stock – offer the nearest matching article in ready stock.",
     "*Best Alternative for Your Order*\n\n" + HELLO +
     "As *{Article} – {Shade}* is currently out of stock, our team has selected the nearest "
     "matching article for you:\n\n"
     "• Suggested article: *{Alternative Article} – {Shade}*\n"
     "• Closest match in: {colour / texture / weight}\n"
     "• Rate: *₹{Rate}/mtr* (GST extra)\n"
     "• Available stock: {Qty} mtr – ready for dispatch\n\n"
     "Photos and a sample swatch are attached for your approval. Kindly confirm, and we will "
     "book your order right away.\n" + SIGN_SALES),

    ("Stock & production", "Machine fault – weaving / dyeing", "/production",
     "When a weaving or dyeing machine problem delays an order.",
     "*Production Update*\n\n" + HELLO +
     "Due to a technical issue in our {weaving / dyeing} unit, production of *{Article}* has "
     "been temporarily delayed.\n\n"
     "Your order *{Order No.}* is now expected to be dispatched by *{New Date}*.\n\n"
     "Our technical team is working on priority to restore normal production. We apologise "
     "for the inconvenience and thank you for your patience.\n" + SIGN_PROD),

    ("Payments", "Payment reminder", "/payreminder",
     "Day 25 of the credit period, and again on the due date (day 30).",
     HELLO +
     "This is a gentle reminder regarding your outstanding payment.\n\n"
     "• Firm: M/s {Firm Name}\n"
     "• Invoice: {Invoice No.} dated {Invoice Date}\n"
     "• Amount: *₹{Amount}*\n"
     "• Due date: *{Due Date}*\n\n"
     + POLICY +
     "We request you to kindly clear the payment within the stipulated period. "
     "Bank / UPI: {Bank Details}\n\n"
     "We highly value our business relationship and appreciate your cooperation.\n" + SIGN_ACC),

    ("Payments", "No response – payment follow-up", "/payfollowup",
     "Day 35 (grace period ends) with no payment or reply. Call the same day.",
     HELLO +
     "We have tried to reach you regarding your pending payment of *₹{Amount}* "
     "(Invoice {Invoice No.}), which is now past the due date.\n\n"
     "We understand you may be busy. Kindly share the expected payment date or a convenient "
     "time to speak, so we can update our records.\n\n"
     "Please note that as per our credit policy, further orders can be processed only after "
     "the dues are cleared.\n" + SIGN_ACC),

    ("Payments", "Overdue – total outstanding", "/overdue",
     "After 35 days. Attach the ledger statement.",
     HELLO +
     "As per our records, the account of *M/s {Firm Name}* has crossed the permitted credit "
     "period of 30 days.\n\n"
     "• Overdue amount: *₹{Overdue Amount}*\n"
     "• Total outstanding: *₹{Total Outstanding}*\n\n"
     "The account statement is attached for your reference. We request you to clear the "
     "overdue amount by *{Date}*. If already paid, kindly share the payment details.\n\n"
     "As per our policy, new invoices cannot be generated until the overdue amount is cleared.\n"
     + SIGN_ACC),

    ("Payments", "Order on hold – dues pending", "/hold",
     "A new order is ready but the account is overdue.",
     HELLO +
     "Your order *{Order No.}* is packed and ready for dispatch.\n\n"
     "However, your account shows an overdue amount of *₹{Overdue Amount}*. As per our credit "
     "policy, our accounting software does not permit invoicing on overdue accounts, so the "
     "dispatch is on hold.\n\n"
     "We will dispatch your order within 24 hours of receiving the payment. We value our "
     "association and appreciate your cooperation.\n" + SIGN_ACC),

    ("After-sales & relationship", "Return – lot variation / wrong article", "/return",
     "When a party reports lot variation or a wrong article.",
     "*Regarding Your Order {Order No.}*\n\n" + HELLO +
     "We are sorry for the inconvenience caused by the {lot variation / wrong article} in your "
     "order. To resolve it quickly, kindly:\n\n"
     "• Share photos of the fabric with the roll tag and lot number\n"
     "• Keep the material uncut and unused\n\n"
     "Once verified, we will arrange a {replacement / pickup / credit note} within "
     "*{Days} working days*. Thank you for bringing this to our notice.\n" + SIGN_CARE),

    ("After-sales & relationship", "Inactive partner – new collections", "/inactive",
     "No order for 60 days. Send once, then call after 7 days.",
     "🌿 *New Collections at Osho Decor*\n\n"
     "Dear Business Partner,\n\n"
     "Warm greetings from Osho International – Osho Decor!\n\n"
     "It has been a while since we last served you, and we would be happy to work with you again.\n\n"
     "We have recently added new collections: *{New Collections}*.\n\n"
     "Shall we send you our latest catalogue, price list and sample books? Our team will be "
     "glad to assist you.\n" + SIGN_TEAM),

    ("After-sales & relationship", "Inactive partner – reconnect (no new collection)", "/reconnect",
     "No order for 60 days and no new collection to share. Call after 7 days.",
     "🤝 *We Would Love to Work With You Again*\n\n"
     "Dear Business Partner,\n\n"
     "Warm greetings from Osho International – Osho Decor!\n\n"
     "It has been a while since your last order, and we would be happy to serve you again. "
     "Our full range is available in ready stock, and our team can help you with:\n\n"
     "• Shade cards and catalogues\n"
     "• Our current B2B price list\n"
     "• Samples for your upcoming projects\n\n"
     "If there is anything we can do better for you, we would truly value your feedback. "
     "Kindly share your requirement, and we will be glad to assist.\n" + SIGN_TEAM),
]

RULES = [
    ("Reply fast", "Every message answered within 2 working hours (10 AM – 8 PM, Mon – Sat)."),
    ("Same opening", "“Dear Business Partner,” + “Greetings from Osho International!” – sign off as “Team Osho”."),
    ("Short & clear", "One message, one topic. Amounts, dates and order numbers in *bold*."),
    ("Show proof", "Attach the invoice, ledger statement, LR copy or photos with the message."),
    ("Bad news early", "Inform delays, stock-outs and holds before the party has to ask."),
    ("Firm, never rude", "Payment messages state policy politely. No threats, no capital letters."),
    ("Call when upset", "Complaint or angry reply: call first, then confirm in writing."),
    ("Log everything", "Record each message, reply and promised date in the CRM the same day."),
]

LADDER = [
    ("Day 25", "Payment reminder", "/payreminder"),
    ("Day 30 – due date", "Payment reminder", "/payreminder"),
    ("Day 35 – grace ends", "Follow-up + phone call", "/payfollowup"),
    ("After 35 days", "Overdue + statement", "/overdue"),
    ("New order, dues open", "Order on hold", "/hold"),
    ("45+ days", "Proprietor calls the party", "call"),
]

PLACEHOLDERS = ["{Firm Name}", "{Party Code}", "{Order No.}", "{Invoice No.}", "{Amount}", "{Due Date}", "{Article}", "{Shade}", "{Qty}", "{Rate}", "{Lot No.}", "{LR No.}", "{Bank Details}"]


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
<p>For our B2B trade parties – dealers &amp; furnishing stores · {len(T)} templates</p></div></div>

<h2>How we look after our trade parties</h2>
<div class="rules">{rules}</div>

<h2>Payment follow-up – what to send, when</h2>
<p class="lead">Credit policy: 30 days, plus up to 5 days' grace at our discretion. No new invoice or order while dues are overdue. Stop as soon as the party pays or commits to a date, and log it in the CRM.</p>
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
