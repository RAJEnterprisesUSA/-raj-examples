"""Sat Dec 19 EP. 59 The Doors Open (reelsD REELS[59], 26s, SFX only; Season Two record 13 W · 6 L).
Usage: python3 build_sat19_episode.py qa   |   python3 build_sat19_episode.py   (full render)"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent/'audio'))
from render30 import render_reel, kit, bed, tone, noise, BASE, CHROME, SCRATCH
OUT = BASE.parent/'fb_safe/BB_Chronicles_Ep59_TheDoorsOpen.mp4'
def cues(add):
    add(kit('theme'), 0.0)
    add(bed(21.5, 104, 'groove'), 0.5, 0.32)
    add(kit('pop'), 0.3, 0.5); add(kit('pop2'), 0.6, 0.4); add(kit('pop'), 0.9, 0.4)
    for i, t_ in enumerate((1.2, 1.4, 1.6, 1.8, 2.0)): add(kit('pop2' if i % 2 else 'pop'), t_, 0.35)     # chairs pop in
    for t_ in (4.4, 5.2, 5.8, 6.6, 7.2): add(kit('whoosh'), t_-0.8, 0.25); add(kit('pop'), t_, 0.45)       # guests sit
    add(kit('pop2'), 9.6, 0.8); add(kit('pop'), 9.6, 0.7); add(kit('pop'), 11.6, 0.5)                    # Tyler
    for b in (12.0, 12.6, 13.2): add(tone(150+int(b*4), 0.3, 0.2, 'saw', -0.3, 6), b)                    # dad worries
    add(kit('whoosh'), 13.8, 0.5); add(kit('pop'), 14.8, 0.6); add(kit('pop'), 15.3, 0.5)
    add(kit('freeze'), 15.3); add(kit('kick'), 15.35, 0.8); add(kit('win'), 15.9, 0.5)
    add(kit('whoosh'), 16.2, 0.3); add(kit('pop2'), 16.6, 0.5); add(kit('pop'), 17.2, 0.6)
    add(kit('pop'), 19.7, 0.6); add(kit('applause'), 19.8, 0.7); add(kit('win'), 19.8, 0.5)
    add(kit('pop'), 21.5, 0.5)
    add(kit('theme'), 22.5, 0.6)
def qa():
    from playwright.sync_api import sync_playwright
    d = SCRATCH/'qa59'; d.mkdir(parents=True, exist_ok=True)
    times = [0.5, 1.6, 3.9, 5.0, 6.0, 7.0, 8.4, 9.9, 11.0, 12.9, 14.2, 15.0, 15.5, 16.3, 17.0, 18.2, 19.5, 20.5, 22.0, 24.5]
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=CHROME)
        pg = b.new_page(viewport={'width': 540, 'height': 960}, device_scale_factor=1)
        errs = []; pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
        pg.on('requestfailed', lambda r: errs.append('FAILED '+r.url))
        pg.goto('file://'+str(BASE/'reelsD.html')); pg.wait_for_function("document.fonts.status==='loaded'")
        pg.evaluate("""async()=>{for(const f of ['900 48px "Archivo Black"','600 30px Oswald']){try{await document.fonts.load(f)}catch(e){}}}""")
        pg.wait_for_timeout(600); pg.evaluate("setReel(59)"); pg.evaluate("drawFrame(0)")
        for t in times:
            pg.evaluate(f"drawFrame({t})"); pg.locator('canvas').screenshot(path=str(d/f'f_{t:05.1f}.png'))
        w = pg.evaluate("""()=>{const c=document.createElement('canvas').getContext('2d'); const out={};
          const L=[['DEC 19. DOORS OPEN.',46],['THE ROOM IS READY.',46],['THE GUESTS ARRIVE.',48],['EVERYBODY SITS.',48],['MRS. NEVER WRONG',48],['ALREADY KNEW.',48],['HAPPY HOLIDAYS FROM',46],['THE WHOLE FAMILY.',46],['WHO SITS NEXT TO YOU',48],['AT HOLIDAY DINNER?',48],['SEASON TWO RECORD: 13 W · 6 L',30],['...im the new intern.',40],['EVEN COME FROM?',40]];
          for(const [s,z] of L){ c.font=z+'px "Archivo Black"'; out[s]=Math.round(c.measureText(s).width);} return out;}""")
        print('widths', w)
        b.close()
    print('console errors:', errs)
    from PIL import Image
    fs = sorted(d.glob('f_*.png')); w_, h_ = 216, 384
    sheet = Image.new('RGB', (w_*10, h_*2))
    for i, f in enumerate(fs): sheet.paste(Image.open(f).resize((w_, h_)), ((i % 10)*w_, (i//10)*h_))
    out = BASE/'daily-posts/qa_ep59_contact.png'; sheet.save(out); print('sheet', out, len(fs))
if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'qa': qa()
    else: render_reel('reelsD.html', 59, 26.0, 25.2, OUT, cues)
