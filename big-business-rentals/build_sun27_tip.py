"""Sunday Dec 27 PARTY & EVENTS TIP: "Everything works until it is all plugged in." Power load check.
Single 1080x1350 image, Flyer 2026, deep forest green + gold. No prices, no inventory counts. DOM QA (no image viewer)."""
import json
import flyer2026 as F
from build_sun13_tip import render_qa, QA
import build_sun20_tip as P

BG = ("<div class='bg' style='background:radial-gradient(120% 80% at 0% 0%,#14573d 0%,#0b3325 50%,#051a12 100%)'></div>"
      "<div class='bg' style='background:radial-gradient(55% 40% at 100% 30%,rgba(229,184,75,.24),rgba(229,184,75,0))'></div>")
step = P.step
steps = (step(1, "Find the watts on each label", "Bottom or back of the item. No watts listed? Amps x 120 = <i>watts</i>.")
         + step(2, "Add it all up before you plug in", "One standard circuit tops out near <i>1,800 W</i>. Stay under about <i>1,400 W</i>.")
         + step(3, "Give the heat its own circuit", "Coffee urns, warmers and heaters pull the most. Outlets in one room often share a breaker.")
         + step(4, "Run it all at once the night before", "Ten minutes, everything on. A tripped breaker is better found at 6 pm than at the toast."))
body = (BG + F.top_bar("<div class='chip gold'>Party tip · Save this</div>") + "<div class='ghost'>W</div>"
        "<div class='blk'><div class='kick'>Power check · 4 steps</div>"
        "<div class='h1' style='font-size:80px'>Everything works until it is <em>all</em> plugged in.</div>"
        "<div class='steps' style='margin-top:36px'>" + steps + "</div>"
        "<div class='note'><b>Outside?</b> Use heavy-duty, outdoor-rated cords, skip daisy-chained power strips, and tape down any cord that crosses a walkway.</div>"
        "</div>" + F.contact_bar())
if __name__ == '__main__':
    print(render_qa('BB26_PartyTip_Sun27', body, (1080, 1350), P.CSS))
    print(json.dumps(QA))
