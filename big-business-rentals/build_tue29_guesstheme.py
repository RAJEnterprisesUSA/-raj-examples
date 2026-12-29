"""Tuesday Dec 29 GUESS THE THEME. Theme: tropical luau. Prior: Old Vegas, Dia de Muertos, Winter Wonderland, Hot Cocoa,
70s Roller Disco, 1920s Art Deco NYE. Three clue columns (colors, pattern, props), reveal in caption.
No prices, no counts, no 'free', no em dashes."""
import math
from playwright.sync_api import sync_playwright
from PIL import Image
import flyer2026 as F

CSS = """.hd{position:absolute;left:56px;right:56px;top:138px}
.kick{font-family:'Inter';font-weight:800;font-size:23px;letter-spacing:.14em;text-transform:uppercase;color:#E5B84B;margin-bottom:14px}
.cols{position:absolute;left:56px;right:56px;top:408px;height:640px;display:flex;gap:20px}
.c{flex:1;display:flex;flex-direction:column;align-items:center;padding:26px 18px 0;text-align:center}
.n{font-family:'Brico';font-weight:800;font-size:76px;letter-spacing:-.04em;color:#E5B84B;line-height:1}
.vis{height:300px;display:flex;align-items:center;justify-content:center;margin-top:6px}
.lb{font-family:'Inter';font-weight:800;font-size:19px;letter-spacing:.14em;text-transform:uppercase;color:#E5B84B;margin-top:14px}
.ln{font-family:'Brico';font-weight:800;font-size:37px;letter-spacing:-.03em;line-height:1.04;margin-top:10px}
.sw{width:78px;height:78px;border-radius:50%;border:2px solid rgba(255,255,255,.6)}
.sws{display:grid;grid-template-columns:78px 78px;gap:16px}
.q{position:absolute;left:56px;right:56px;top:1086px;font-family:'Serif';font-style:italic;font-size:34px;color:#fbf6ea;text-align:center}"""

# palm frond: curved rib with paired leaflets
rib = lambda t: (125 + 10*t, 250 - 230*t)
leaf = ""
for i in range(1, 12):
    t = i/12; x, y = 120 + 20*t*t, 250 - 225*t
    L = 95*(1-0.55*t)
    for s in (-1, 1):
        ex, ey = x + s*L, y - 30 - 18*t + 26*(1-t)
        leaf += (f"<path d='M{x:.0f} {y:.0f} Q{x+s*L*0.5:.0f} {y-34:.0f} {ex:.0f} {ey+30:.0f} Q{x+s*L*0.5:.0f} {y-6:.0f} {x:.0f} {y:.0f}Z' "
                 f"fill='#2FA36B' stroke='#0f5a3a' stroke-width='1.5'/>")
frond = ("<svg width='250' height='270' viewBox='0 0 250 270'>" + leaf +
         "<path d='M118 262 Q122 140 140 22' fill='none' stroke='#F3E3B5' stroke-width='5' stroke-linecap='round'/></svg>")

# pineapple + tiki torch
hatch = "".join(f"<line x1='{x}' y1='70' x2='{x+60}' y2='200' stroke='#B8870F' stroke-width='3'/><line x1='{x+60}' y1='70' x2='{x}' y2='200' stroke='#B8870F' stroke-width='3'/>" for x in range(-10, 110, 30))
crown = "".join(f"<path d='M70 70 Q{70+d*0.6} {20-abs(d)*0.2} {70+d} {6+abs(d)*0.5} Q{70+d*0.3} 50 70 70Z' fill='#2FA36B' stroke='#0f5a3a' stroke-width='2'/>" for d in (-50, -28, 0, 28, 50))
pine = ("<svg width='130' height='250' viewBox='0 0 140 250'><defs><clipPath id='pc'><ellipse cx='70' cy='140' rx='50' ry='72'/></clipPath></defs>"
        "<ellipse cx='70' cy='140' rx='50' ry='72' fill='#FFD23F'/><g clip-path='url(#pc)'>" + hatch + "</g>"
        "<ellipse cx='70' cy='140' rx='50' ry='72' fill='none' stroke='#B8870F' stroke-width='3'/>" + crown + "</svg>")
torch = ("<svg width='80' height='260' viewBox='0 0 80 260'>"
         "<path d='M40 6 C62 40 58 64 40 76 C22 64 18 40 40 6Z' fill='#FF6F61'/><path d='M40 30 C52 50 50 62 40 70 C30 62 28 50 40 30Z' fill='#FFD23F'/>"
         "<rect x='22' y='78' width='36' height='16' rx='6' fill='#14B8A6'/>"
         "<rect x='32' y='92' width='16' height='160' rx='6' fill='#8a5a2b'/>"
         "<g stroke='#5a3615' stroke-width='3'><line x1='32' y1='130' x2='48' y2='130'/><line x1='32' y1='170' x2='48' y2='170'/><line x1='32' y1='210' x2='48' y2='210'/></g></svg>")
props = f"<div style='display:flex;align-items:flex-end;gap:6px'>{pine}{torch}</div>"

def col(n, vis, lb, ln):
    return f"<div class='c glass'><div class='n'>{n}</div><div class='vis'>{vis}</div><div class='lb'>{lb}</div><div class='ln'>{ln}</div></div>"
sw = lambda c: f"<div class='sw' style='background:{c}'></div>"
body = ("<div class='bg' style='background:radial-gradient(120% 80% at 100% 0%,#0f3a3a 0%,#0a1f26 52%,#06090d 100%)'></div>"
        "<div class='bg' style='background:radial-gradient(60% 40% at 0% 25%,rgba(229,184,75,.22),rgba(229,184,75,0))'></div>"
        + F.top_bar("<div class='chip gold'>Guess the theme</div>")
        + "<div class='hd'><div class='kick'>Three clues · one party theme</div>"
          "<div class='h1' style='font-size:108px'>Where are we <em>pretending to be?</em></div></div>"
        + "<div class='cols'>"
        + col(1, "<div class='sws'>" + sw('#FF6F61') + sw('#14B8A6') + sw('#FFD23F') + sw('#2FA36B') + "</div>", 'The colors', 'Sunset, surf and sunshine.')
        + col(2, frond, 'The pattern', 'Big leaves. Zero snow.')
        + col(3, props, 'The props', 'One fruit. One flame.')
        + "</div><div class='q'>Got it? The answer is in the caption.</div>"
        + F.contact_bar())
html = (f"<!doctype html><html><head><meta charset='utf-8'><style>{F.CSS}{CSS}</style></head>"
        f"<body style='--w:1080px;--h:1350px'><div class='card'>{body}<div class='grain'></div></div></body></html>")
f = F.OUT/'BB26_GuessTheme_Tue29.html'; f.write_text(html)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=F.CHROME)
    pg = b.new_page(viewport={'width': 1080, 'height': 1350}, device_scale_factor=2)
    errs = []
    pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
    pg.goto('file://' + str(f)); pg.wait_for_function("document.fonts.status==='loaded'"); pg.wait_for_timeout(500)
    boxes = pg.evaluate("""() => [...document.querySelectorAll('.h1,.kick,.c,.ln,.vis,.q,.contact')].map(e => {const b=e.getBoundingClientRect(); return [e.className+(e.scrollHeight>e.clientHeight+1?' OVERFLOW':''), Math.round(b.left), Math.round(b.top), Math.round(b.right), Math.round(b.bottom)]})""")
    tmp = F.OUT/'BB26_GuessTheme_Tue29.2x.png'; pg.screenshot(path=str(tmp)); b.close()
Image.open(tmp).resize((1080, 1350), Image.LANCZOS).save(F.OUT/'BB26_GuessTheme_Tue29.png'); tmp.unlink(); f.unlink()
for r in boxes: print(r)
print(errs)
