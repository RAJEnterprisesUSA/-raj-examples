"""Sunday Dec 20 PARTY & EVENTS TIP: "Walk the route before the truck does." Delivery-day path check.
Single 1080x1350 image, Flyer 2026, deep plum + gold. No prices, no counts. DOM QA (no image viewer)."""
import json
import flyer2026 as F
from build_sun13_tip import render_qa, QA
import build_sun13_tip as B

CSS = """.blk{position:absolute;left:56px;right:56px;top:140px}
.kick{font-family:'Inter';font-weight:800;font-size:24px;letter-spacing:.14em;text-transform:uppercase;color:#E5B84B;margin-bottom:14px}
.sub{font-size:30px;line-height:1.35;font-weight:500;margin-top:18px;opacity:.95}.sub b{color:#E5B84B;font-weight:800}
.steps{margin-top:30px;display:flex;flex-direction:column;gap:16px}
.step{display:flex;align-items:center;gap:26px;border-radius:22px;padding:18px 26px;background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.22)}
.num{flex:none;width:84px;height:84px;border-radius:50%;background:#E5B84B;color:#0f0a17;display:flex;align-items:center;justify-content:center;font-family:'Brico';font-weight:800;font-size:50px}
.tx b{display:block;font-family:'Brico';font-weight:800;font-size:36px;line-height:1.1;margin-bottom:6px}
.tx span{display:block;font-family:'Inter';font-weight:500;font-size:26px;line-height:1.3;opacity:.92}.tx span i{font-style:normal;color:#E5B84B;font-weight:800}
.note{font-size:26px;line-height:1.35;margin-top:26px;opacity:.92}.note b{color:#E5B84B}
.ghost{position:absolute;right:10px;top:60px;font-family:'Brico';font-weight:800;font-size:400px;line-height:.8;color:transparent;-webkit-text-stroke:3px rgba(229,184,75,.14);letter-spacing:-.06em}"""

BG = ("<div class='bg' style='background:radial-gradient(120% 80% at 0% 0%,#4a1f5c 0%,#2a1236 50%,#12071a 100%)'></div>"
      "<div class='bg' style='background:radial-gradient(55% 40% at 100% 30%,rgba(229,184,75,.24),rgba(229,184,75,0))'></div>")


def step(n, h, t):
    return f"<div class='step'><div class='num'>{n}</div><div class='tx'><b>{h}</b><span>{t}</span></div></div>"


steps = (step(1, "Measure the tightest spot", "Doors, gates, hallways, turns. Aim for <i>36 in</i> of clear width, not just the room size.")
         + step(2, "Clear the route and the drop zone", "Move cars, bins and decor. Pets inside. Stairs? Plan the carry.")
         + step(3, "Mark where each table lands", "Tape an X on the floor or grass so setup is one move, not ten.")
         + step(4, "Have a person on site in the window", "Gate open, door unlocked, someone who knows the plan."))

body = (BG + F.top_bar("<div class='chip gold'>Party tip · Save this</div>") + "<div class='ghost'>4</div>"
        "<div class='blk'><div class='kick'>Delivery day · 4 checks</div>"
        "<div class='h1' style='font-size:84px'>Walk the route <em>before</em> the truck does.</div>"
        "<div class='sub'>Tables that fit the room can still get stuck at the gate. Do this the day before.</div>"
        "<div class='steps'>" + steps + "</div>"
        "<div class='note'><b>Tell your rental company</b> about stairs, tight gates and long carries when you book.</div>"
        "</div>" + F.contact_bar())

if __name__ == '__main__':
    import re
    src = B.render_qa.__code__
    print(render_qa('BB26_PartyTip_Sun20', body, (1080, 1350), CSS))
    print(json.dumps(QA))
