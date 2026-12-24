"""Thursday Dec 24 HOLIDAY BOOKING FLYER (weekly promotion, 1pm): FB feed (4:5) + IG Story (9:16), Flyer 2026, deep wine + gold.
New angle vs Nov 1 (November starts today, copper) and Nov 15 (only three Saturdays, pine green, set price tiles):
a day COUNT from today to each pre-Christmas Saturday. Counts computed with python from 2026-11-22 (13, 20, 27).
Prices only from the owner's card ($2 chair, $10 6 ft table, $22 table + 6 chairs, full-service from $265). No scarcity claims.
Includes an overflow QA pass because there is no image viewer in unattended runs."""
import json
import datetime as dt
import flyer2026 as F
from playwright.sync_api import sync_playwright
from PIL import Image

QA = {}
assert [dt.date(2026,12,25).weekday(),dt.date(2026,12,31).weekday(),dt.date(2027,1,1).weekday()]==[4,3,4]


def render_qa(name, body, size=(1080, 1350), extra_css=''):
    w, h = size
    extra_css += '.num{white-space:nowrap}' + ('.num{font-size:70px!important}' if h > 1500 else '')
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
        QA[name] = pg.evaluate("""() => {
          const r = s => [...document.querySelectorAll(s)].map(e => {const b = e.getBoundingClientRect(); return [s, Math.round(b.left), Math.round(b.top), Math.round(b.right), Math.round(b.bottom), e.scrollWidth > e.clientWidth + 1 ? 'OVERFLOW_X' : '']});
          const col = document.querySelector('.col').getBoundingClientRect();
          return {col: [col.left, col.top, col.right, col.bottom],
                  colScroll: [document.querySelector('.col').scrollHeight, document.querySelector('.col').clientHeight],
                  items: [].concat(r('.kick'), r('.h1'), r('.dates .chip'), r('.tile'), r('.num'), r('.ask'), r('.note'), r('.contact'))}
        }""")
        QA[name]['console_errors'] = errs
        tmp = F.OUT / f'{name}.2x.png'
        pg.screenshot(path=str(tmp))
        b.close()
    Image.open(tmp).resize((w, h), Image.LANCZOS).save(F.OUT / f'{name}.png')
    tmp.unlink()
    f.unlink()
    return F.OUT / f'{name}.png'


F.render = render_qa

A = dict(kicker="New Year's Eve, Thursday Dec 31",
         headline_html="Seven days to midnight. <em>Does everyone have a seat?</em>",
         date_chips=['Chair $2', 'Round table $15', 'Packages from $265'],
         tiles=[("Today", 'Count', 'Guess your headcount'), ("This week", 'Book', 'Send us the date'),
                ("Dec 31", 'Toast', 'Everyone has a seat')],
         ask_html="Ring it in <em>seated.</em> Message us your date and headcount.",
         note_html="<b>Delivered and picked up across Las Vegas.</b> Delivery is quoted with your order. Our crew can set up and break down too.",
         bg='radial-gradient(120% 80% at 100% 0%,#0f4a52 0%,#08262d 50%,#031014 100%)',
         glow='radial-gradient(55% 40% at 0% 45%,rgba(229,184,75,.32),rgba(229,184,75,0))',
         chip='Book early')

if __name__ == '__main__':
    print(F.holiday('BB26_Holiday_Thu24', **A))
    print(F.holiday('BB26_Holiday_Thu24_Story', size=(1080, 1920), **A))
    print(json.dumps(QA, indent=1))
