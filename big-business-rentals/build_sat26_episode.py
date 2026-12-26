"""Sat Dec 26 EP. 60 The Morning After (reelsD REELS[60], 26s, SFX only; Season Two record 13 W · 7 L).
Usage: python3 build_sat26_episode.py qa   |   python3 build_sat26_episode.py   (full render)"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent/'audio'))
from render30 import render_reel, kit, bed, tone, noise, BASE, CHROME, SCRATCH
OUT = BASE.parent/'fb_safe/BB_Chronicles_Ep60_TheMorningAfter.mp4'
def cues(add):
    add(kit('theme'), 0.0)
    add(bed(21.5, 100, 'groove'), 0.5, 0.30)
    add(kit('pop'), 0.3, 0.5); add(kit('pop2'), 0.5, 0.4); add(kit('pop'), 0.7, 0.4)
    for i, t_ in enumerate((0.9, 1.05, 1.2, 1.35, 1.5)): add(kit('pop2' if i % 2 else 'pop'), t_, 0.3)
    for t_ in (3.8, 4.6, 6.4): add(kit('whoosh'), t_-0.5, 0.2)
    for t_ in (5.0, 5.9, 7.9, 14.0): add(kit('pop'), t_, 0.55); add(noise(0.06, 0.25, lp=0.05), t_)
    add(kit('pop2'), 8.2, 0.5); add(kit('pop2'), 8.5, 0.5)
    add(kit('pop2'), 8.6, 0.8); add(kit('pop'), 8.6, 0.7); add(kit('pop'), 10.6, 0.5)
    for b in (14.5, 15.3, 16.1): add(tone(150+int(b*3), 0.3, 0.2, 'saw', -0.3, 6), b)
    add(kit('freeze'), 17.0); add(kit('kick'), 17.05, 0.8); add(kit('win'), 17.2, 0.5)
    add(noise(0.07, 0.3, lp=0.05), 18.0); add(tone(110, 0.1, 0.35), 18.0)
    add(tone(660, 0.16, 0.3, 'saw', -0.2), 18.25); add(tone(520, 0.22, 0.3, 'saw', -0.25), 18.45)
    add(kit('whoosh'), 18.8, 0.3); add(kit('pop'), 19.9, 0.6)
    add(noise(0.12, 0.35, lp=0.04), 20.1); add(tone(90, 0.2, 0.35), 20.1); add(kit('sadtrom'), 20.1, 0.4)
    add(kit('pop'), 21.5, 0.5)
    add(kit('theme'), 22.5, 0.6)
def qa():
    from playwright.sync_api import sync_playwright
    d = SCRATCH/'qa60'; d.mkdir(parents=True, exist_ok=True)
    times = [0.5, 1.6, 3.9, 4.6, 5.5, 7.0, 8.0, 9.0, 10.8, 12.0, 13.5, 14.8, 16.0, 17.1, 18.2, 19.4, 20.3, 21.0, 22.0, 23.0]
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=CHROME)
        pg = b.new_page(viewport={'width': 540, 'height': 960}, device_scale_factor=1)
        errs = []; pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
        pg.on('requestfailed', lambda r: errs.append('FAILED '+r.url))
        pg.goto('file://'+str(BASE/'reelsD.html')); pg.wait_for_function("document.fonts.status==='loaded'")
        pg.evaluate("""async()=>{for(const f of ['900 48px "Archivo Black"','600 30px Oswald']){try{await document.fonts.load(f)}catch(e){}}}""")
        pg.wait_for_timeout(600); pg.evaluate("setReel(60)"); pg.evaluate("drawFrame(0)")
        for t in times:
            pg.evaluate(f"drawFrame({t})"); pg.locator('canvas').screenshot(path=str(d/f'f_{t:05.1f}.png'))
        w = pg.evaluate("""()=>{const c=document.createElement('canvas').getContext('2d'); const out={};
          const L=[['DEC 26. MORNING AFTER.',46],['PICKUP DAY.',46],['CARRIES IT BACK.',48],['MRS. NEVER WRONG',48],['COUNTED TWICE.',48],['THE CAT TOOK',50],['THE BEST SEAT.',50],['WHO PICKS UP',48],['AFTER YOUR PARTY?',48],['SEASON TWO RECORD: 13 W · 7 L',30],['...im the new intern.',40],['EVEN COME FROM?',40]];
          for(const [s,z] of L){ c.font=z+'px "Archivo Black"'; out[s]=Math.round(c.measureText(s).width);} return out;}""")
        print('widths', w)
        b.close()
    print('console errors:', errs)
    from PIL import Image
    fs = sorted(d.glob('f_*.png')); w_, h_ = 216, 384
    sheet = Image.new('RGB', (w_*10, h_*2))
    for i, f in enumerate(fs): sheet.paste(Image.open(f).resize((w_, h_)), ((i % 10)*w_, (i//10)*h_))
    out = BASE/'daily-posts/qa_ep60_contact.png'; sheet.save(out); print('sheet', out, len(fs))
if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'qa': qa()
    else: render_reel('reelsD.html', 60, 26.0, 25.2, OUT, cues)
