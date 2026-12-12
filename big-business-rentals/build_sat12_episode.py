"""Sat Dec 12 EP. 58 The Gift Table (reelsD REELS[58], 26s, SFX only; Season Two record 12 W · 6 L).
Usage: python3 build_sat12_episode.py qa   |   python3 build_sat12_episode.py   (full render)"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent/'audio'))
from render30 import render_reel, kit, bed, tone, noise, BASE, CHROME, SCRATCH
OUT = BASE.parent/'fb_safe/BB_Chronicles_Ep58_TheGiftTable.mp4'
def cues(add):
    add(kit('theme'), 0.0)
    add(bed(21.5, 100, 'groove'), 0.5, 0.34)
    add(kit('pop'), 0.6, 0.6)
    for i in range(4): add(kit('pop2' if i % 2 else 'pop'), 0.5+i*0.45, 0.2)
    for t_ in (3.8, 4.6, 6.0, 6.8, 8.0, 8.6): add(kit('whoosh'), t_-0.6, 0.3); add(kit('pop'), t_, 0.5)   # relay drops
    add(kit('whoosh'), 7.4, 0.4); add(kit('pop'), 9.6, 0.7); add(kit('pop2'), 9.6, 0.8); add(kit('pop'), 11.6, 0.6)  # Mrs NW, Tyler, last gift
    for b in (12.3, 13.0, 13.7, 14.3, 14.7): add(tone(140+int(b*3), 0.28, 0.2, 'saw', -0.3, 6), b)   # creaking pile
    add(kit('freeze'), 15.0); add(kit('kick'), 15.05, 0.9); add(kit('rimshot'), 15.7, 0.5)
    add(kit('whoosh'), 15.7, 0.6); add(kit('pop'), 16.4, 0.6); add(kit('pop2'), 16.55, 0.6)
    add(kit('pop'), 17.0, 0.6); add(kit('applause'), 17.0, 0.6); add(kit('win'), 17.0, 0.6)
    add(kit('whoosh'), 18.0, 0.3); add(kit('pop'), 18.9, 0.6)
    add(kit('theme'), 22.5, 0.6)
def qa():
    from playwright.sync_api import sync_playwright
    d = SCRATCH/'qa58'; d.mkdir(parents=True, exist_ok=True)
    times = [0.5, 1.6, 3.9, 4.7, 5.6, 6.5, 7.6, 8.8, 9.8, 11.0, 11.9, 12.9, 14.0, 15.2, 16.0, 16.8, 17.4, 18.5, 19.5, 20.5, 22.0, 24.5]
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=CHROME)
        pg = b.new_page(viewport={'width': 540, 'height': 960}, device_scale_factor=1)
        errs = []; pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
        pg.on('requestfailed', lambda r: errs.append('FAILED '+r.url))
        pg.goto('file://'+str(BASE/'reelsD.html')); pg.wait_for_function("document.fonts.status==='loaded'")
        pg.evaluate("""async()=>{for(const f of ['900 48px "Archivo Black"','600 30px Oswald']){try{await document.fonts.load(f)}catch(e){}}}""")
        pg.wait_for_timeout(600); pg.evaluate("setReel(58)"); pg.evaluate("drawFrame(0)")
        for t in times:
            pg.evaluate(f"drawFrame({t})"); pg.locator('canvas').screenshot(path=str(d/f'f_{t:05.1f}.png'))
        w = pg.evaluate("""()=>{const c=document.createElement('canvas').getContext('2d'); const out={};
          const L=[['DEC 19 GIFT TABLE.',46],['LIL CARRIES ONE.',48],['BABY CARRIES ONE.',48],['BABY CARRIES',52],['TYLER ADDS',52],['THE LAST ONE.',52],['MRS. NEVER WRONG',48],['ALREADY KNEW.',48],['THE CAT TOOK',52],['THE BEST SEAT.',52],['WHAT GOES ON',52],['YOUR GIFT TABLE?',52],['SEASON TWO RECORD: 12 W · 6 L',30]];
          for(const [s,z] of L){ c.font=z+'px "Archivo Black"'; out[s]=Math.round(c.measureText(s).width);} return out;}""")
        print('widths', w)
        b.close()
    print('console errors:', errs)
    from PIL import Image
    fs = sorted(d.glob('f_*.png')); w_, h_ = 216, 384
    sheet = Image.new('RGB', (w_*11, h_*2))
    for i, f in enumerate(fs): sheet.paste(Image.open(f).resize((w_, h_)), ((i % 11)*w_, (i//11)*h_))
    out = BASE/'daily-posts/qa_ep58_contact.png'; sheet.save(out); print('sheet', out, len(fs))
if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'qa': qa()
    else: render_reel('reelsD.html', 58, 26.0, 25.2, OUT, cues)
