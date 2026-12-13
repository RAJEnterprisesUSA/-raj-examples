"""Sunday Dec 13 PARTY & EVENTS TIP (1pm): "Your tables fit. Can anyone get past them?" Walkway math.
Single 1080x1350 image, Flyer 2026, deep ocean teal + gold. Rule of thumb: 24 in chair pull-out + 36 in walkway.
Between two seated rows 24+36+24 = 84 in (7 ft); table to wall 24+36 = 60 in (5 ft). No prices, no inventory counts.
Includes a DOM overflow QA pass (no image viewer in unattended runs)."""
import json
import flyer2026 as F
from playwright.sync_api import sync_playwright
from PIL import Image

QA = {}
SC = 8.8  # px per inch inside the strips
TB = 110  # table slab width px


def seg(inches, cls, label):
    return f"<div class='sg {cls}' style='width:{inches*SC:.0f}px'><b>{inches}\"</b><span>{label}</span></div>"


def strip(title, total, parts, wall=False):
    end = ("<div class='wall'>WALL</div>" if wall else "<div class='tbl'>TABLE</div>")
    return (f"<div class='strip'><div class='st'>{title}<span>{total}</span></div>"
            f"<div class='row'><div class='tbl'>TABLE</div>{parts}{end}</div></div>")


CSS = """.blk{position:absolute;left:56px;right:56px;top:150px}
.kick{font-family:'Inter';font-weight:800;font-size:24px;letter-spacing:.14em;text-transform:uppercase;color:#E5B84B;margin-bottom:16px}
.sub{font-size:32px;line-height:1.35;font-weight:500;margin-top:20px;opacity:.95}.sub b{color:#E5B84B;font-weight:800}
.strip{margin-top:44px}
.st{display:flex;justify-content:space-between;align-items:baseline;font-family:'Brico';font-weight:800;font-size:34px;margin-bottom:10px}
.st span{font-family:'Brico';font-size:40px;color:#E5B84B}
.row{display:flex;height:112px;border-radius:20px;overflow:hidden;border:1px solid rgba(255,255,255,.24);background:rgba(255,255,255,.06)}
.tbl,.wall{width:110px;flex:none;display:flex;align-items:center;justify-content:center;font-family:'Inter';font-weight:800;font-size:18px;letter-spacing:.14em;color:#0f0a17;background:#fbf6ea}
.wall{background:#8a93a0;flex:1}
.row .tbl:last-child{flex:1}
.sg{flex:none;display:flex;flex-direction:column;align-items:center;justify-content:center;border-left:1px solid rgba(255,255,255,.2)}
.sg b{font-family:'Brico';font-weight:800;font-size:40px;line-height:1}
.sg span{font-family:'Inter';font-weight:600;font-size:17px;letter-spacing:.08em;text-transform:uppercase;margin-top:6px;text-align:center;line-height:1.15}
.sg.ch{background:rgba(229,184,75,.9);color:#0f0a17}
.sg.wk{background:rgba(255,255,255,.10)}
.note{font-size:27px;line-height:1.35;margin-top:44px;opacity:.9}.note b{color:#E5B84B}
.ghost{position:absolute;right:10px;top:70px;font-family:'Brico';font-weight:800;font-size:420px;line-height:.8;color:transparent;-webkit-text-stroke:3px rgba(229,184,75,.14);letter-spacing:-.06em}"""

BG = ("<div class='bg' style='background:radial-gradient(120% 80% at 0% 0%,#0f5560 0%,#093842 50%,#041b21 100%)'></div>"
      "<div class='bg' style='background:radial-gradient(55% 40% at 100% 30%,rgba(229,184,75,.24),rgba(229,184,75,0))'></div>")

s1 = strip("Two rows, both seated", '84 in · 7 ft', seg(24, 'ch', 'chair out') + seg(36, 'wk', 'walkway') + seg(24, 'ch', 'chair out'))
s2 = strip("Table next to a wall", '60 in · 5 ft', seg(24, 'ch', 'chair out') + seg(36, 'wk', 'walkway'), wall=True)

body = (BG + F.top_bar("<div class='chip gold'>Party tip · Save this</div>") + "<div class='ghost'>36</div>"
        "<div class='blk'><div class='kick'>Layout tip · Walkway math</div>"
        "<div class='h1' style='font-size:92px'>Your tables fit. Can anyone get <em>past</em> them?</div>"
        "<div class='sub'>A seated guest needs about <b>24 in</b> to pull a chair out. Anyone walking behind that chair needs about <b>36 in</b>. Add it up before you place a single table.</div>"
        + s1 + s2 +
        "<div class='note'><b>Check it for real:</b> tape the table edges on the floor the day before. Need strollers or wheelchairs to get through? Go wider.</div>"
        "</div>" + F.contact_bar())


def render_qa(name, body, size, extra_css):
    w, h = size
    html = (f"<!doctype html><html><head><meta charset='utf-8'><style>{F.CSS}{extra_css}</style></head>"
            f"<body style='--w:{w}px;--h:{h}px'><div class='card'>{body}<div class='grain'></div></div></body></html>")
    f = F.OUT / f'{name}.html'
    f.write_text(html)
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=F.CHROME)
        pg = b.new_page(viewport={'width': w, 'height': h}, device_scale_factor=2)
        errs = []
        pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
        pg.goto('file://' + str(f))
        pg.wait_for_function("document.fonts.status==='loaded'")
        pg.wait_for_timeout(500)
        QA['boxes'] = pg.evaluate("""() => [...document.querySelectorAll('.h1,.sub,.strip,.row,.sg,.note,.contact')].map(e => {const b = e.getBoundingClientRect(); return [e.className, Math.round(b.left), Math.round(b.top), Math.round(b.right), Math.round(b.bottom), (e.scrollWidth > e.clientWidth + 1 || e.scrollHeight > e.clientHeight + 1) ? 'OVERFLOW' : '']})""")
        QA['console_errors'] = errs
        tmp = F.OUT / f'{name}.2x.png'
        pg.screenshot(path=str(tmp))
        b.close()
    Image.open(tmp).resize((w, h), Image.LANCZOS).save(F.OUT / f'{name}.png')
    tmp.unlink()
    f.unlink()
    return F.OUT / f'{name}.png'


if __name__ == '__main__':
    print(render_qa('BB26_PartyTip_Sun13', body, (1080, 1350), CSS))
    print(json.dumps(QA))
