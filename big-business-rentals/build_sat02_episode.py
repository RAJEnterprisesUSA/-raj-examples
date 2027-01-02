"""Sat Jan 2 EP. 61 The Resolutions (reelsD REELS[61], 27s, SFX only; Season Two record 14 W · 7 L).
Usage: python3 build_sat02_episode.py qa   |   python3 build_sat02_episode.py   (full render)"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent/'audio'))
from render30 import render_reel, kit, bed, tone, noise, BASE, CHROME, SCRATCH
OUT = BASE.parent/'fb_safe/BB_Chronicles_Ep61_TheResolutions.mp4'
def cues(add):
    add(kit('theme'), 0.0)
    add(bed(23.5, 100, 'groove'), 0.5, 0.30)
    add(kit('pop'), 0.3, 0.5); add(kit('pop2'), 0.6, 0.4); add(kit('pop'), 0.9, 0.4)
    for t_ in (0.8, 2.6, 7.6, 11.7, 20.6): add(noise(0.18, 0.2, lp=0.08), t_)
    for t_ in (1.8, 6.95, 10.9, 19.4, 21.7): add(kit('pop2'), t_, 0.5)
    for t_ in (3.4, 5.0, 7.4, 11.6, 18.6): add(kit('whoosh'), t_-0.3, 0.2)
    add(kit('freeze'), 6.7); add(kit('kick'), 6.75, 0.8); add(kit('win'), 6.95, 0.5)
    add(noise(0.07, 0.3, lp=0.05), 7.4); add(tone(110, 0.1, 0.35), 7.4)
    for t_ in (8.6, 9.3): add(kit('pop'), t_, 0.5)
    add(tone(660, 0.16, 0.3, 'saw', -0.2), 15.8); add(tone(520, 0.22, 0.3, 'saw', -0.25), 16.0)
    add(kit('pop'), 15.6, 0.6); add(kit('pop2'), 15.7, 0.6)
    add(kit('pop'), 19.3, 0.5); add(kit('pop'), 19.6, 0.4)
    add(kit('pop2'), 20.6, 0.5)
    add(kit('theme'), 24.3, 0.6)
def qa():
    from playwright.sync_api import sync_playwright
    d = SCRATCH/'qa61'; d.mkdir(parents=True, exist_ok=True)
    times = [1.0, 2.0, 4.2, 5.8, 6.9, 7.5, 9.6, 10.6, 12.2, 13.2, 14.5, 16.6, 17.2, 18.4, 19.4, 20.2, 21.0, 22.0, 23.0, 24.0]
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=CHROME)
        pg = b.new_page(viewport={'width': 540, 'height': 960}, device_scale_factor=1)
        errs = []; pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
        pg.on('requestfailed', lambda r: errs.append('FAILED '+r.url))
        pg.goto('file://'+str(BASE/'reelsD.html')); pg.wait_for_function("document.fonts.status==='loaded'")
        pg.evaluate("""async()=>{for(const f of ['900 48px "Archivo Black"','600 30px Oswald']){try{await document.fonts.load(f)}catch(e){}}}""")
        pg.wait_for_timeout(600); pg.evaluate("setReel(61)"); pg.evaluate("drawFrame(0)")
        for t in times:
            pg.evaluate(f"drawFrame({t})"); pg.locator('canvas').screenshot(path=str(d/f'f_{t:05.1f}.png'))
        w = pg.evaluate("""()=>{const c=document.createElement('canvas').getContext('2d'); const out={};
          const L=[['JAN 2. NEW YEAR.',46],['NEW RESOLUTIONS.',46],['MRS. NEVER WRONG: BE RIGHT.',32],['DAD: ALL CHAIRS, ONE TRIP.',32],['LIL + BABY: CARRY LIKE DAD.',32],['PRINCESS: A BIGGER THRONE.',32],['THE CAT: NO CHANGES.',32],['2027 RESOLUTIONS',46],['A BIGGER THRONE.',40],['...im the new intern.',40],['EVEN COME FROM?',40],['2027 RESOLUTION?',48],['SEASON TWO RECORD: 14 W · 7 L',30]];
          for(const [s,z] of L){ c.font=z+'px "Archivo Black"'; out[s]=Math.round(c.measureText(s).width);} return out;}""")
        print('widths', w)
        b.close()
    print('console errors:', errs)
    from PIL import Image
    fs = sorted(d.glob('f_*.png')); w_, h_ = 216, 384
    sheet = Image.new('RGB', (w_*10, h_*2))
    for i, f in enumerate(fs): sheet.paste(Image.open(f).resize((w_, h_)), ((i % 10)*w_, (i//10)*h_))
    out = BASE/'daily-posts/qa_ep61_contact.png'; sheet.save(out); print('sheet', out, len(fs))
if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'qa': qa()
    else: render_reel('reelsD.html', 61, 27.0, 26.2, OUT, cues)
