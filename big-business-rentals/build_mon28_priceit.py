"""Monday Dec 28 PRICE IT. Prices pulled live Dec 28 from bigbusinesspartyrentals.com/packages-and-pricing/. Angle: two more seats for $2 (6 vs 8 chair set) plus by-the-piece strip. No inventory counts, no free, no em dashes."""
import json
from playwright.sync_api import sync_playwright
from PIL import Image
import flyer2026 as F

CSS = """.hd{position:absolute;left:56px;right:56px;top:140px}
.kick{font-family:'Inter';font-weight:800;font-size:23px;letter-spacing:.14em;text-transform:uppercase;color:#E5B84B;margin-bottom:14px}
.pk{position:absolute;left:56px;right:56px;top:392px;display:flex;flex-direction:column;gap:16px}
.row{position:relative;height:176px;display:flex;align-items:center;padding:0 38px;justify-content:space-between}
.row.hot{background:rgba(229,184,75,.16);border:1.5px solid #E5B84B}
.nm{font-family:'Brico';font-weight:800;font-size:54px;letter-spacing:-.03em;line-height:1}
.st{font-family:'Inter';font-weight:600;font-size:26px;opacity:.88;margin-top:10px}
.pr{font-family:'Brico';font-weight:800;font-size:112px;letter-spacing:-.045em;line-height:1;color:#fff}
.pr.g{color:#E5B84B}
.tag{position:absolute;top:-17px;left:34px;background:#E5B84B;color:#0f0a17;font-family:'Inter';font-weight:800;font-size:17px;letter-spacing:.1em;text-transform:uppercase;border-radius:999px;padding:8px 16px}
.inc{position:absolute;left:56px;right:56px;top:964px;font-size:25px;line-height:1.3;opacity:.95}.inc b{color:#E5B84B;font-weight:800}
.pc{position:absolute;left:56px;right:56px;top:1030px;display:grid;grid-template-columns:repeat(4,1fr);gap:14px}
.pc .t{height:96px;padding:12px 18px;display:flex;flex-direction:column;justify-content:center;border-radius:24px}
.pc .l{font-size:19px;font-weight:600;opacity:.9;line-height:1.1}
.pc .n{font-family:'Brico';font-weight:800;font-size:44px;letter-spacing:-.03em;line-height:1;margin-top:6px;color:#E5B84B}"""

def row(name, seats, price, hot=False, tg='Most booked'):
    tag = f"<div class='tag'>{tg}</div>" if hot else ""
    return (f"<div class='row glass{' hot' if hot else ''}'>{tag}<div><div class='nm'>{name}</div>"
            f"<div class='st'>{seats}</div></div><div class='pr{' g' if hot else ''}'>{price}</div></div>")

def tile(l, n):
    return f"<div class='t glass'><div class='l'>{l}</div><div class='n'>{n}</div></div>"

body = ("<div class='bg' style='background:radial-gradient(120% 80% at 0% 0%,#1d3a6b 0%,#0f2147 48%,#070f24 100%)'></div>"
        "<div class='bg' style='background:radial-gradient(55% 38% at 100% 22%,rgba(229,184,75,.28),rgba(229,184,75,0))'></div>"
        + F.top_bar("<div class='chip gold'>Real prices</div>")
        + "<div class='hd'><div class='kick'>Table + chair sets</div>"
          "<div class='h1' style='font-size:104px'>Two more seats for <em>$2.</em></div></div>"
        + "<div class='pk'>" + row('Table + 6 chairs', 'One 6 ft table, 6 white chairs', '$16') + row('Table + 8 chairs', 'One 6 ft table, 8 white chairs', '$18', True, 'Two more seats') + row('White folding chair', 'Priced per chair', '$2') + "</div>"
        + "<div class='inc'><b>Delivered and picked up.</b> Delivery is quoted with your order.</div>"
        + "<div class='pc'>" + tile('6 ft table', '$10') + tile('Round table', '$15') + tile('Table cover', '$2') + tile('Chair cover', '$1.50') + "</div>"
        + F.contact_bar())

html = (f"<!doctype html><html><head><meta charset='utf-8'><style>{F.CSS}{CSS}</style></head>"
        f"<body style='--w:1080px;--h:1350px'><div class='card'>{body}<div class='grain'></div></div></body></html>")
f = F.OUT/'BB26_PriceIt_Mon28.html'; f.write_text(html)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=F.CHROME)
    pg = b.new_page(viewport={'width': 1080, 'height': 1350}, device_scale_factor=2)
    errs = []
    pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
    pg.goto('file://' + str(f)); pg.wait_for_function("document.fonts.status==='loaded'"); pg.wait_for_timeout(500)
    boxes = pg.evaluate("""() => [...document.querySelectorAll('.h1,.kick,.row,.nm,.pr,.inc,.pc .t,.pc .n,.contact')].map(e => {const b=e.getBoundingClientRect(); return [e.className+(e.scrollHeight>e.clientHeight+1?' HOVER':''), Math.round(b.left), Math.round(b.top), Math.round(b.right), Math.round(b.bottom), (e.scrollWidth>e.clientWidth+1)?'WOVER':'']})""")
    tmp = F.OUT/'BB26_PriceIt_Mon28.2x.png'; pg.screenshot(path=str(tmp)); b.close()
Image.open(tmp).resize((1080, 1350), Image.LANCZOS).save(F.OUT/'BB26_PriceIt_Mon28.png'); tmp.unlink(); pass
for r in boxes: print(r)
print(errs)
