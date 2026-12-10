"""QA for Mon Nov 23 remix (reelH REELS[61], Pick Your Job): console errors, key-time frames, contact sheet, caption/cloud/tile widths, coarse text maps."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent/'audio'))
from render30 import CHROME, BASE, SCRATCH
from playwright.sync_api import sync_playwright
from PIL import Image
TIMES = [1.5, 2.8, 4.5, 7.0, 8.8, 10.2, 11.3, 12.5, 13.7, 15.0, 17.0, 18.0, 18.9, 20.4, 21.5, 23.5]
out = SCRATCH/'qa61'; out.mkdir(parents=True, exist_ok=True)
errs = []
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=CHROME)
    pg = b.new_page(viewport={'width': 540, 'height': 960}, device_scale_factor=1)
    pg.on('console', lambda m: errs.append(m.text) if m.type in ('error', 'warning') else None)
    pg.on('pageerror', lambda e: errs.append('PAGEERROR ' + str(e)))
    pg.on('requestfailed', lambda r: errs.append('REQFAIL ' + r.url))
    pg.on('response', lambda r: errs.append('HTTP %d %s' % (r.status, r.url)) if r.status >= 400 else None)
    pg.goto('file://' + str(BASE/'halloween/reelH.html'))
    pg.wait_for_function("document.fonts.status==='loaded'")
    pg.evaluate("""async()=>{for(const f of ['900 48px "Archivo Black"','600 30px Oswald','700 30px Montserrat']){try{await document.fonts.load(f)}catch(e){}}}""")
    pg.wait_for_timeout(600)
    pg.evaluate("setReel(61)"); pg.evaluate("drawFrame(0)")
    w = pg.evaluate("""()=>{const r={}; const m=(f,s)=>{ctx.font=f; return Math.round(ctx.measureText(s).width)};
      const A='px "Archivo Black"'; const mx=(sz,a)=>Math.max(...a.map(s=>m(sz+A,s)));
      r.cap1=mx(46,['HOSTS ARE HANDING OUT','JOBS THIS THANKSGIVING.']);
      r.cap2=mx(50,['LIL TAKES CHAIRS.','BABY TAKES CHAIRS TOO.']);
      r.cap3=mx(48,['VAEH TAKES THE TABLE.','SHE DOES NOT LOOK UP.']);
      r.cap4=mx(50,['UNC TAKES SUPERVISOR.','OF COURSE.']);
      r.cap5=mx(44,['ONE JOB IS STILL OPEN.','SUDDENLY EVERYONE IS BUSY.']);
      r.cap6=mx(44,['SKIP THE JOB LIST.','WE DO SETUP AND TEARDOWN.']);
      r.cloudDad1=mx(44,['EVERYBODY PICK','A JOB.'])+70; r.cloudDad2=mx(44,['WHO TEARS','IT DOWN?'])+70; r.cloudVaeh=mx(44,['...this is SO','embarrassing.'])+70;
      r.tileSupervisor=m('40'+A,'SUPERVISOR'); r.tileTeardown=m('40'+A,'TEARDOWN'); r.tileCap=m('600 32px Oswald','LIL + BABY'); r.tileCap2=m('600 32px Oswald','CAT: ASLEEP'); return r;}""")
    print('widths', w, '(canvas 1080, tile text max 201)')
    for t in TIMES:
        pg.evaluate("drawFrame(%s)" % t)
        pg.locator('canvas').screenshot(path=str(out/('f_%05.2f.png' % t)))
    b.close()
print('errors:', errs if errs else 'none')
ims = [Image.open(out/('f_%05.2f.png' % t)).resize((270, 480)) for t in TIMES]
cols = 8; rows = (len(ims) + cols - 1)//cols
sheet = Image.new('RGB', (cols*270, rows*480), 'black')
for i, im in enumerate(ims): sheet.paste(im, ((i % cols)*270, (i//cols)*480))
dst = BASE/'daily-posts/qa_mon23_remix_contact.png'; sheet.save(dst); print('sheet', dst)
def tmap(t):
    im = Image.open(out/('f_%05.2f.png' % t)).convert('RGB')
    W, H = im.size; rows = []
    for y in range(int(H*0.20), int(H*0.82), 8):
        row = ''
        for x in range(0, W, 5):
            r, g, bl = im.getpixel((x, y))
            if r < 60 and g < 50 and bl < 60: c = '#'
            elif r > 225 and g > 225 and bl > 215: c = 'w'
            elif abs(r-0xb9) < 28 and abs(g-0x84) < 28 and abs(bl-0x5a) < 28: c = 's'
            elif r > 200 and g < 120: c = 'p'
            elif r > 200 and g > 170 and bl < 120: c = 'g'
            elif g > 130 and r < 90 and bl < 130: c = 'G'
            else: c = '.'
            row += c
        rows.append(row)
    return '\n'.join(rows)
for t in [float(a) for a in sys.argv[1:]]:
    print('--- t=%.1f' % t); print(tmap(t))
