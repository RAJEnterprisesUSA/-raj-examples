"""Friday Dec 11 SAVE-WORTHY promo (1pm): Party Math "Nobody sits all night. How many chairs for a mingle?"
Single 1080x1350 image, Flyer 2026, deep plum + gold. Rule of thumb: seats for 50 percent of guests at an open house, 60 percent with kids or older guests. No prices, no inventory counts."""
import flyer2026 as F

BG = ("<div class='bg' style='background:radial-gradient(120% 80% at 0% 0%,#4a2478 0%,#2a1248 50%,#150827 100%)'></div>"
      "<div class='bg' style='background:radial-gradient(55% 40% at 100% 30%,rgba(229,184,75,.26),rgba(229,184,75,0))'></div>")
CSS = """.blk{position:absolute;left:56px;right:56px;top:150px}
.kick{font-family:'Inter';font-weight:800;font-size:24px;letter-spacing:.14em;text-transform:uppercase;color:#E5B84B;margin-bottom:16px}
.sub{font-size:31px;line-height:1.35;font-weight:500;margin-top:22px;opacity:.95}.sub b{color:#E5B84B;font-weight:800}
table{width:100%;border-collapse:separate;border-spacing:0 10px;margin-top:22px}
th{font-family:'Inter';font-weight:800;font-size:18px;letter-spacing:.1em;text-transform:uppercase;color:#E5B84B;text-align:right;padding:0 20px;line-height:1.2}
th:first-child{text-align:left}
td{padding:14px 20px;font-size:30px;font-weight:600;background:rgba(255,255,255,.08);border-top:1px solid rgba(255,255,255,.16);border-bottom:1px solid rgba(255,255,255,.16);text-align:right}
td:first-child{border-radius:20px 0 0 20px;border-left:1px solid rgba(255,255,255,.16);text-align:left;font-family:'Brico';font-weight:800;font-size:40px;color:#E5B84B}
td:last-child{border-radius:0 20px 20px 0;border-right:1px solid rgba(255,255,255,.16)}
td.m{font-family:'Brico';font-weight:800;font-size:38px}
.note{font-size:24px;line-height:1.35;margin-top:14px;opacity:.85}
.ghost{position:absolute;right:10px;top:70px;font-family:'Brico';font-weight:800;font-size:420px;line-height:.8;color:transparent;-webkit-text-stroke:3px rgba(229,184,75,.14);letter-spacing:-.06em}"""

def rows():
    out = ""
    for g in (30, 50, 80, 120):
        out += f"<tr><td>{g}</td><td class='m'>{g//2}</td><td class='m'>{round(g*0.6)}</td><td class='m'>{g}</td></tr>"
    return out

body = (BG + F.top_bar("<div class='chip gold'>Party math · Save this</div>") + "<div class='ghost'>50%</div>"
        "<div class='blk'><div class='kick'>Party math</div>"
        "<div class='h1' style='font-size:100px'>Nobody sits all night. How many <em>chairs?</em></div>"
        "<div class='sub'>For an open house or mingle, seat about <b>half</b> your guests. Bring kids or older guests? Go to <b>60%</b>. "
        "A sit-down dinner needs a seat for <b>everyone</b>.</div>"
        "<table><tr><th>Guests</th><th>Mingle<br>(50%)</th><th>Mingle + kids<br>(60%)</th><th>Sit-down<br>(100%)</th></tr>"
        + rows() + "</table>"
        "<div class='note'>Chairs to plan for. Guests cycle between standing, eating and sitting, so seats get shared all night.</div>"
        "</div>" + F.contact_bar())
if __name__ == '__main__':
    print(F.render('BB26_PartyMath_Fri11', body, (1080, 1350), CSS))
