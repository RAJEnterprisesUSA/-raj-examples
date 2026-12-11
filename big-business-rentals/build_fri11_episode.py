"""Fri Dec 11 EP. 57 The Photo Corner (reelsD REELS[57], 26s, SFX only; Season Two record 11 W · 6 L).
Usage: python3 build_fri11_episode.py qa   |   python3 build_fri11_episode.py   (full render)"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent/'audio'))
from render30 import render_reel, kit, bed, tone, noise, BASE, CHROME, SCRATCH
OUT = BASE.parent/'fb_safe/BB_Chronicles_Ep57_ThePhotoCorner.mp4'
def cues(add):
    add(kit('theme'), 0.0)
    add(bed(21.5, 100, 'groove'), 0.5, 0.34)
    add(kit('pop'), 0.6, 0.6)                                                           # chair appears
    for i in range(4): add(kit('pop2' if i % 2 else 'pop'), 0.5+i*0.45, 0.2)             # Dad sets the corner
    add(kit('whoosh'), 2.8, 0.5); add(kit('pop'), 3.4, 0.4)                              # Mrs. Never Wrong
    for i in range(6): add(noise(0.05, 0.3, 0.3), 4.9+i*0.13)                            # lights buzz and blink
    add(tone(880, 0.22, 0.3, 'square', 0.9), 5.3); add(tone(1180, 0.2, 0.3, 'square', 0.6), 5.5)   # evil squeak
    add(kit('whoosh'), 6.8, 0.4); add(kit('pop'), 7.6, 0.6); add(kit('pop2'), 7.6, 0.8)  # Unc sits, Tyler pops
    add(kit('pop'), 9.2, 0.5)
    for b in (10.3, 11.6, 12.5, 13.3, 14.0, 14.5): add(tone(140+int(b*3), 0.28, 0.2, 'saw', -0.3, 6), b)   # creaking
    add(kit('whoosh'), 14.45, 0.6); add(kit('freeze'), 15.0); add(kit('kick'), 15.05, 0.9); add(kit('rimshot'), 15.7, 0.5)
    add(kit('boing'), 15.75, 0.6); add(noise(0.5, 0.5, 0.2), 15.75)                      # collapse
    add(tone(1000, 0.2, 0.3, 'square', 0.7), 16.6); add(tone(1250, 0.2, 0.3, 'square', 0.5), 16.85)   # Wobbles squeaks away
    add(kit('whoosh'), 17.2, 0.6); add(kit('pop'), 17.85, 0.7)                           # extra chair, Unc sits
    add(kit('whoosh'), 18.0, 0.3)
    add(tone(1000, 0.2, 0.3, 'square', 0.7), 18.95)                                      # photobomb squeak
    add(tone(2600, 0.08, 0.3), 19.4); add(kit('pop'), 19.4, 0.6); add(kit('applause'), 19.5, 0.6); add(kit('win'), 19.5, 0.6)
    add(kit('pop'), 21.6, 0.6)
    add(kit('theme'), 22.5, 0.6)
def qa():
    from playwright.sync_api import sync_playwright
    d = SCRATCH/'qa57'; d.mkdir(parents=True, exist_ok=True)
    times = [0.5, 1.6, 3.4, 5.0, 5.2, 6.4, 7.4, 8.2, 9.5, 11.3, 12.8, 14.2, 15.2, 15.9, 16.9, 17.4, 18.3, 19.0, 19.5, 20.5, 22.0, 24.5]
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=CHROME)
        pg = b.new_page(viewport={'width': 540, 'height': 960}, device_scale_factor=1)
        errs = []; pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
        pg.on('requestfailed', lambda r: errs.append('FAILED '+r.url))
        pg.goto('file://'+str(BASE/'reelsD.html')); pg.wait_for_function("document.fonts.status==='loaded'")
        pg.evaluate("""async()=>{for(const f of ['900 48px "Archivo Black"','600 30px Oswald']){try{await document.fonts.load(f)}catch(e){}}}""")
        pg.wait_for_timeout(600); pg.evaluate("setReel(57)"); pg.evaluate("drawFrame(0)")
        for t in times:
            pg.evaluate(f"drawFrame({t})"); pg.locator('canvas').screenshot(path=str(d/f'f_{t:05.1f}.png'))
        w = pg.evaluate("""()=>{const c=document.createElement('canvas').getContext('2d'); const out={};
          const L=[['DEC 19 PHOTO CORNER.',46],['THE SANTA CHAIR.',46],['MRS. NEVER WRONG',48],['SAYS TEST IT.',48],['THE LIGHTS BLINKED.',46],['NOBODY NOTICED.',46],['UNC TESTS IT.',50],['(LEANING BACK.)',50],
            ['THE CHAIR',52],['IS WOBBLING.',52],['ALREADY KNEW.',48],['LIL WOBBLES',52],['STRIKES AGAIN.',52],['THE REAL CHAIR',52],['SOMEBODY',54],['PHOTOBOMBED.',54],['WHO SITS IN YOUR',52],['SANTA CHAIR?',52],
            ['SEASON TWO RECORD: 11 W · 6 L',30]];
          for(const [s,z] of L){ c.font=z+'px "Archivo Black"'; out[s]=Math.round(c.measureText(s).width);} return out;}""")
        print('widths', w)
        b.close()
    print('console errors:', errs)
    from PIL import Image
    fs = sorted(d.glob('f_*.png')); w_, h_ = 216, 384
    sheet = Image.new('RGB', (w_*11, h_*2))
    for i, f in enumerate(fs): sheet.paste(Image.open(f).resize((w_, h_)), ((i % 11)*w_, (i//11)*h_))
    out = BASE/'daily-posts/qa_ep57_contact.png'; sheet.save(out); print('sheet', out, len(fs))
if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'qa': qa()
    else: render_reel('reelsD.html', 57, 26.0, 25.2, OUT, cues)
