"""Tuesday Dec 15 GUESS THE THEME (new system). Theme: 70s roller disco. Not a repeat of Old Vegas, Dia de Muertos,
Winter Wonderland, Hot Cocoa (all earlier GTT). Single image, three clue rows (colors, floor, props), reveal in caption.
No prices, no counts, no 'free', no em dashes."""
from playwright.sync_api import sync_playwright
from PIL import Image
import flyer2026 as F

CSS = """.hd{position:absolute;left:56px;right:56px;top:138px}
.kick{font-family:'Inter';font-weight:800;font-size:23px;letter-spacing:.14em;text-transform:uppercase;color:#E5B84B;margin-bottom:14px}
.cl{position:absolute;left:56px;right:56px;top:400px;display:flex;flex-direction:column;gap:16px}
.r{height:210px;display:flex;align-items:center;gap:34px;padding:0 36px}
.n{flex:none;font-family:'Brico';font-weight:800;font-size:92px;letter-spacing:-.04em;color:#E5B84B;width:64px;line-height:1}
.vis{flex:none;width:330px;display:flex;align-items:center;justify-content:center;gap:16px}
.sw{width:70px;height:70px;border-radius:50%;border:2px solid rgba(255,255,255,.55)}
.chk{width:170px;height:170px;border-radius:22px;border:2px solid rgba(255,255,255,.55);
 background-color:#fff;background-image:conic-gradient(#111 25%,#fff 0 50%,#111 0 75%,#fff 0);background-size:56.66px 56.66px}
.tx .lb{font-family:'Inter';font-weight:800;font-size:20px;letter-spacing:.14em;text-transform:uppercase;color:#E5B84B}
.tx .ln{font-family:'Brico';font-weight:800;font-size:44px;letter-spacing:-.03em;line-height:1.02;margin-top:8px}
.q{position:absolute;left:56px;right:56px;top:1092px;font-family:'Serif';font-style:italic;font-size:34px;color:#fbf6ea;text-align:center}"""

vinyl = ("<svg width='150' height='150' viewBox='0 0 150 150'><circle cx='75' cy='75' r='72' fill='#16101f' stroke='#fff' stroke-opacity='.5' stroke-width='2'/>"
         "<circle cx='75' cy='75' r='58' fill='none' stroke='#fff' stroke-opacity='.18' stroke-width='2'/><circle cx='75' cy='75' r='46' fill='none' stroke='#fff' stroke-opacity='.18' stroke-width='2'/>"
         "<circle cx='75' cy='75' r='26' fill='#FF2E93'/><circle cx='75' cy='75' r='5' fill='#16101f'/></svg>")
wheel = ("<svg width='150' height='150' viewBox='0 0 150 150'><circle cx='75' cy='75' r='70' fill='#FF7A1A' stroke='#fff' stroke-opacity='.6' stroke-width='2'/>"
         "<circle cx='75' cy='75' r='44' fill='#3b1466'/><circle cx='75' cy='75' r='14' fill='#E5B84B'/>"
         "<g stroke='#E5B84B' stroke-width='5'><line x1='75' y1='31' x2='75' y2='119'/><line x1='31' y1='75' x2='119' y2='75'/>"
         "<line x1='44' y1='44' x2='106' y2='106'/><line x1='106' y1='44' x2='44' y2='106'/></g></svg>")

def row(n, vis, lb, ln):
    return f"<div class='r glass'><div class='n'>{n}</div><div class='vis'>{vis}</div><div class='tx'><div class='lb'>{lb}</div><div class='ln'>{ln}</div></div></div>"

sw = lambda c: f"<div class='sw' style='background:{c}'></div>"
body = ("<div class='bg' style='background:radial-gradient(120% 80% at 0% 0%,#4a1d7a 0%,#2a0f4d 48%,#12081f 100%)'></div>"
        "<div class='bg' style='background:radial-gradient(55% 38% at 100% 20%,rgba(255,46,147,.30),rgba(255,46,147,0))'></div>"
        + F.top_bar("<div class='chip gold'>Guess the theme</div>")
        + "<div class='hd'><div class='kick'>Three clues · one party theme</div>"
          "<div class='h1' style='font-size:108px'>Name this party <em>in one look.</em></div></div>"
        + "<div class='cl'>"
        + row(1, sw('#FF7A1A') + sw('#FF2E93') + sw('#E5B84B') + sw('#3b1466'), 'The colors', 'Sunset on purpose.')
        + row(2, "<div class='chk'></div>", 'The floor', 'It is the decor. Lights bounce off it.')
        + row(3, vinyl + wheel, 'The props', 'One spins. One rolls.')
        + "</div>"
        + "<div class='q'>Got it? The answer is in the caption.</div>"
        + F.contact_bar())
html = (f"<!doctype html><html><head><meta charset='utf-8'><style>{F.CSS}{CSS}</style></head>"
        f"<body style='--w:1080px;--h:1350px'><div class='card'>{body}<div class='grain'></div></div></body></html>")
f = F.OUT/'BB26_GuessTheme_Tue15.html'; f.write_text(html)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=F.CHROME)
    pg = b.new_page(viewport={'width': 1080, 'height': 1350}, device_scale_factor=2)
    errs = []
    pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
    pg.goto('file://' + str(f)); pg.wait_for_function("document.fonts.status==='loaded'"); pg.wait_for_timeout(500)
    boxes = pg.evaluate("""() => [...document.querySelectorAll('.h1,.kick,.r,.tx .ln,.q,.contact')].map(e => {const b=e.getBoundingClientRect(); return [e.className+(e.scrollHeight>e.clientHeight+1?' HOVER':''), Math.round(b.left), Math.round(b.top), Math.round(b.right), Math.round(b.bottom)]})""")
    tmp = F.OUT/'BB26_GuessTheme_Tue15.2x.png'; pg.screenshot(path=str(tmp)); b.close()
Image.open(tmp).resize((1080, 1350), Image.LANCZOS).save(F.OUT/'BB26_GuessTheme_Tue15.png'); tmp.unlink(); f.unlink()
for r in boxes: print(r)
print(errs)
