"""Osho International - weekly Marketing Team meeting agenda + record sheets.

Writes output/agenda.html; render.js turns it into the A4 PDF.
Run:  python3 build.py && node render.js
"""

import html
import os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")
FONTS = "../../festival-posts/assets/fonts"
LOGO = "../../osho-international-logo/output/Osho_International_Logo_Navy.svg"

ADDRESS = ("Osho International, House No. 29, Block-1, 2nd Floor, WHS Timber Market, "
           "Kirti Nagar, New Delhi – 110015")

# (time, title, what each member brings, record-sheet columns, blank rows)
AGENDA = [
    ("10:30 – 10:45", "Pricing challenges from parties",
     "Party name, item name and the pricing issue raised",
     ["Party name", "Item name", "Pricing issue (our rate / rate asked)", "Raised by",
      "Decision / action"], 8),
    ("10:45 – 10:55", "Visits made last week",
     "Number of visits by each member",
     ["Team member", "No. of visits", "Key parties visited", "Orders from visits",
      "Remarks"], 6),
    ("10:55 – 11:05", "Success stories",
     "Big orders converted through individual effort",
     ["Team member", "Party name", "Order (item / value)", "How it was converted"], 5),
    ("11:05 – 11:20", "Top 20 collection visits – scheduling",
     "Selected parties for a car visit with Santosh ji or Vijay ji",
     ["Party name", "Area / city", "Planned date", "Team member",
      "With (Santosh ji / Vijay ji)", "Car booked"], 8),
    ("11:20 – 11:35", "Payment concerns from parties",
     "Each member's list of parties with payment concerns",
     ["Team member", "Party name", "Amount due (₹)", "Days overdue", "Concern raised",
      "Next step & date"], 8),
    ("11:35 – 11:45", "Challenges faced this week",
     "Challenges and the solution conveyed",
     ["Team member", "Challenge faced", "Solution conveyed", "Status"], 6),
    ("11:45 – 11:55", "Next week's target – self declaration",
     "Each member declares their own target",
     ["Team member", "Visits", "Order value (₹)", "New parties", "Payment collection (₹)",
      "Signature"], 6),
    ("11:55 – 12:05", "New customers identified",
     "Actual new customers found last week",
     ["Party name", "Area / city", "Contact person & phone", "Identified by",
      "Interested in", "Next step"], 6),
    ("12:05 – 12:15", "Most asked items – orders & complaints",
     "Items most asked for in orders, and most complained about",
     ["Item name", "Asked for orders (times)", "Complaints (times)", "Complaint type",
      "Action"], 6),
    ("12:15 – 12:25", "Catalogue orders & pending dispatch",
     "Parties whose catalogue orders were received, and catalogues still to dispatch",
     None, 0),
    ("12:25 – 12:30", "Action points & close",
     "Summary of actions, owners and due dates",
     ["Action", "Responsible", "Due date", "Done"], 8),
]
CATALOGUE_TABLES = [
    ("A. Catalogue orders received",
     ["Party name", "Catalogue / book", "Qty", "Order date", "Team member"], 6),
    ("B. Catalogues pending dispatch",
     ["Party name", "Catalogue / book", "Pending since", "Reason", "Dispatch by (date)"], 6),
]


def table(cols, rows, sno=True):
    head = ("<th class='n'>#</th>" if sno else "") + "".join(f"<th>{html.escape(c)}</th>" for c in cols)
    body = "".join("<tr>" + (f"<td class='n'>{i}</td>" if sno else "")
                   + "".join("<td></td>" for _ in cols) + "</tr>" for i in range(1, rows + 1))
    return f"<table class='rec'><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table>"


def build():
    rows = "".join(
        f"<tr><td class='no'>{i}</td><td><b>{html.escape(t)}</b><span>{html.escape(w)}</span></td>"
        f"<td class='tm'>{tm}</td></tr>"
        for i, (tm, t, w, *_) in enumerate(AGENDA, 1))
    sheets = []
    for i, (tm, t, w, cols, n) in enumerate(AGENDA, 1):
        if cols is None:
            inner = "".join(f"<h4>{html.escape(st)}</h4>{table(c, r)}" for st, c, r in CATALOGUE_TABLES)
        else:
            inner = table(cols, n)
        sheets.append(f"<div class='sheet'><div class='sh'><span class='no'>{i}</span>"
                      f"<div><b>{html.escape(t)}</b><span>{tm} · {html.escape(w)}</span></div></div>"
                      f"{inner}</div>")
    css = f"""
@font-face{{font-family:PP;src:url({FONTS}/Poppins-Regular.ttf);font-weight:400}}
@font-face{{font-family:PP;src:url({FONTS}/Poppins-Medium.ttf);font-weight:500}}
@font-face{{font-family:PP;src:url({FONTS}/Poppins-SemiBold.ttf);font-weight:600}}
@page{{size:A4;margin:13mm 12mm 14mm}}
:root{{--navy:#1C2B5A;--navyL:#E9EDF7;--ink:#1E2433;--muted:#5D6478;--line:#C9CFDD;--soft:#F6F7FB}}
*{{box-sizing:border-box;margin:0;padding:0}}
body{{font-family:PP,sans-serif;color:var(--ink);font-size:9pt;line-height:1.4}}
.top{{display:flex;justify-content:space-between;align-items:center;border-bottom:2.5px solid var(--navy);padding-bottom:9pt}}
.top img{{height:40pt}}
.top .t{{text-align:right}}
.top h1{{font-size:16pt;font-weight:600;color:var(--navy);line-height:1.15}}
.top p{{color:var(--muted);font-size:9pt}}
.meta{{display:grid;grid-template-columns:repeat(4,auto);gap:4pt 16pt;background:var(--soft);
border:1px solid var(--line);border-radius:6pt;padding:9pt 12pt;margin:12pt 0}}
.meta div b{{display:block;font-size:7.4pt;font-weight:600;color:var(--muted);letter-spacing:.8pt;text-transform:uppercase}}
.meta div{{font-weight:500}}
.meta .wide{{grid-column:1/-1}}
.blank{{display:inline-block;border-bottom:1px solid var(--ink);min-width:110pt;height:11pt}}
h2{{font-size:11pt;font-weight:600;color:var(--navy);margin:12pt 0 6pt}}
table.ag{{width:100%;border-collapse:collapse}}
table.ag th{{background:var(--navy);color:#fff;text-align:left;font-weight:600;padding:5pt 7pt;font-size:8.6pt}}
table.ag td{{border-bottom:1px solid var(--line);padding:5.5pt 7pt;vertical-align:top}}
table.ag td b{{font-weight:600;color:var(--navy);display:block;font-size:9.4pt}}
table.ag td span{{color:var(--muted);font-size:8.3pt}}
table.ag td.no{{width:24pt;font-weight:600;color:var(--navy);font-size:10pt}}
table.ag td.tm{{width:82pt;white-space:nowrap;font-weight:500}}
.rules{{display:grid;grid-template-columns:1fr 1fr;gap:4pt 14pt;margin-top:4pt}}
.rules li{{margin-left:12pt;color:var(--ink)}}
.sheet{{break-inside:avoid;margin-bottom:13pt}}
.sh{{display:flex;gap:8pt;align-items:center;margin-bottom:5pt}}
.sh .no{{flex:none;width:20pt;height:20pt;border-radius:5pt;background:var(--navy);color:#fff;font-weight:600;
display:flex;align-items:center;justify-content:center;font-size:9.5pt}}
.sh b{{display:block;font-weight:600;color:var(--navy);font-size:10.4pt;line-height:1.2}}
.sh span{{color:var(--muted);font-size:8pt}}
h4{{font-size:8.8pt;font-weight:600;color:var(--navy);margin:6pt 0 3pt}}
table.rec{{width:100%;border-collapse:collapse;table-layout:fixed}}
table.rec th{{background:var(--navyL);color:var(--navy);font-weight:600;font-size:7.8pt;text-align:left;
padding:4pt 5pt;border:1px solid var(--line);line-height:1.25}}
table.rec td{{border:1px solid var(--line);height:19pt}}
table.rec .n{{width:20pt;text-align:center;color:var(--muted);font-size:7.8pt}}
.page{{break-before:page}}
.sig{{display:flex;justify-content:space-between;margin-top:18pt;font-size:8.6pt}}
"""
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<title>Osho International – Weekly Marketing Team Meeting</title><style>{css}</style></head><body>
<div class="top"><img src="{LOGO}" alt="Osho International">
<div class="t"><h1>Weekly Marketing Team Meeting</h1><p>Agenda &amp; record sheet</p></div></div>
<div class="meta">
  <div><b>Day</b>Every Monday</div>
  <div><b>Time</b>10:30 AM – 12:30 PM</div>
  <div><b>Date</b><span class="blank"></span></div>
  <div><b>Chaired by</b><span class="blank"></span></div>
  <div class="wide"><b>Venue</b>{html.escape(ADDRESS)}</div>
  <div class="wide"><b>Attendees</b><span class="blank" style="min-width:100%"></span></div>
</div>
<h2>Agenda</h2>
<table class="ag"><thead><tr><th>#</th><th>Agenda item</th><th>Time</th></tr></thead><tbody>{rows}</tbody></table>
<h2>Meeting rules</h2>
<ul class="rules">
<li>Start on time at 10:30 AM.</li><li>Bring your party list and CRM data.</li>
<li>Fill your own rows before the meeting.</li><li>Phones on silent.</li>
<li>Name the party and item for every issue.</li><li>Minutes shared on WhatsApp the same day.</li>
</ul>
<div class="page"></div>
{''.join(sheets)}
<div class="sig"><span>Minutes recorded by: <span class="blank"></span></span>
<span>Approved by: <span class="blank"></span></span></div>
</body></html>"""


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "agenda.html"), "w", encoding="utf-8") as f:
        f.write(build())
    print("Wrote agenda.html")
