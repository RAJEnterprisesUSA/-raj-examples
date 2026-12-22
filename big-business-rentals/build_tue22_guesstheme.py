"""Tuesday Dec 22 GUESS THE THEME. Theme: 1920s art deco New Year's Eve. New vs Old Vegas, Dia de Muertos,
Winter Wonderland, Hot Cocoa, 70s Roller Disco. Three tall clue columns (colors, pattern, props), reveal in caption.
No prices, no counts, no 'free', no em dashes."""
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

fan = ("<svg width='230' height='230' viewBox='-115 -115 230 230'>"
       + "".join(f"<path d='M0 100 L{-100*__import__('math').cos(__import__('math').radians(a)):.1f} {100-200*__import__('math').sin(__import__('math').radians(a)):.1f} L{-100*__import__('math').cos(__import__('math').radians(a+9)):.1f} {100-200*__import__('math').sin(__import__('math').radians(a+9)):.1f}Z' fill='#E5B84B' fill-opacity='{0.95 if i%2==0 else 0.35}'/>" for i, a in enumerate(range(0, 180, 9)))
       + "<path d='M-100 100 A100 100 0 0 1 100 100' fill='none' stroke='#E5B84B' stroke-width='4'/>"
       + "<path d='M-60 100 A60 60 0 0 1 60 100Z' fill='#0b0b12' stroke='#E5B84B' stroke-width='4'/>"
       + "<rect x='-100' y='100' width='200' height='6' fill='#E5B84B'/></svg>")

def coupe(x, y, s=1.0):
    return (f"<g transform='translate({x},{y}) scale({s})'><path d='M-28 0 Q-28 30 0 32 Q28 30 28 0Z' fill='#F3E3B5' fill-opacity='.85' stroke='#fff' stroke-opacity='.8' stroke-width='2'/>"
            "<rect x='-2' y='32' width='4' height='20' fill='#F3E3B5'/><rect x='-16' y='52' width='32' height='4' rx='2' fill='#F3E3B5'/></g>")
tower = ("<svg width='250' height='260' viewBox='0 0 250 260'>"
         + coupe(125, 40) + coupe(85, 112) + coupe(165, 112) + coupe(45, 184) + coupe(125, 184) + coupe(205, 184)
         + "<g fill='#fff' fill-opacity='.7'><circle cx='118' cy='14' r='3'/><circle cx='132' cy='6' r='2'/><circle cx='125' cy='-2' r='2.5'/></g></svg>")
feather = ("<svg width='230' height='260' viewBox='0 0 230 260'><g transform='rotate(20 115 130)'>"
           "<path d='M115 245 C40 190 40 70 115 10 C190 70 190 190 115 245Z' fill='#F6F1E6' fill-opacity='.92' stroke='#E5B84B' stroke-width='3'/>"
           "<line x1='115' y1='10' x2='115' y2='245' stroke='#E5B84B' stroke-width='3'/>"
           + "".join(f"<line x1='115' y1='{y}' x2='{115-40+abs(y-120)*0.15:.0f}' y2='{y-22}' stroke='#E5B84B' stroke-opacity='.6' stroke-width='2'/><line x1='115' y1='{y}' x2='{115+40-abs(y-120)*0.15:.0f}' y2='{y-22}' stroke='#E5B84B' stroke-opacity='.6' stroke-width='2'/>" for y in range(60, 240, 26))
           + "</g></svg>")

def col(n, vis, lb, ln):
    return f"<div class='c glass'><div class='n'>{n}</div><div class='vis'>{vis}</div><div class='lb'>{lb}</div><div class='ln'>{ln}</div></div>"
sw = lambda c: f"<div class='sw' style='background:{c}'></div>"
body = ("<div class='bg' style='background:radial-gradient(120% 80% at 100% 0%,#1d1a2e 0%,#0e0d18 52%,#07070c 100%)'></div>"
        "<div class='bg' style='background:radial-gradient(60% 40% at 0% 25%,rgba(229,184,75,.22),rgba(229,184,75,0))'></div>"
        + F.top_bar("<div class='chip gold'>Guess the theme</div>")
        + "<div class='hd'><div class='kick'>Three clues · one party theme</div>"
          "<div class='h1' style='font-size:108px'>What are we <em>counting down to?</em></div></div>"
        + "<div class='cols'>"
        + col(1, "<div class='sws'>" + sw('#0b0b12') + sw('#E5B84B') + sw('#F3E3B5') + sw('#F6F1E6') + "</div>", 'The colors', 'Dressed to the nines.')
        + col(2, fan, 'The pattern', 'Sharp fans. Rising sun.')
        + col(3, tower + "", 'The props', 'Stacked glasses. One plume.')
        + "</div><div class='q'>Got it? The answer is in the caption.</div>"
        + F.contact_bar())
html = (f"<!doctype html><html><head><meta charset='utf-8'><style>{F.CSS}{CSS}</style></head>"
        f"<body style='--w:1080px;--h:1350px'><div class='card'>{body}<div class='grain'></div></div></body></html>")
f = F.OUT/'BB26_GuessTheme_Tue22.html'; f.write_text(html)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=F.CHROME)
    pg = b.new_page(viewport={'width': 1080, 'height': 1350}, device_scale_factor=2)
    errs = []
    pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
    pg.goto('file://' + str(f)); pg.wait_for_function("document.fonts.status==='loaded'"); pg.wait_for_timeout(500)
    boxes = pg.evaluate("""() => [...document.querySelectorAll('.h1,.kick,.c,.ln,.vis,.q,.contact')].map(e => {const b=e.getBoundingClientRect(); return [e.className+(e.scrollHeight>e.clientHeight+1?' OVERFLOW':''), Math.round(b.left), Math.round(b.top), Math.round(b.right), Math.round(b.bottom)]})""")
    tmp = F.OUT/'BB26_GuessTheme_Tue22.2x.png'; pg.screenshot(path=str(tmp)); b.close()
Image.open(tmp).resize((1080, 1350), Image.LANCZOS).save(F.OUT/'BB26_GuessTheme_Tue22.png'); tmp.unlink(); f.unlink()
for r in boxes: print(r)
print(errs)
