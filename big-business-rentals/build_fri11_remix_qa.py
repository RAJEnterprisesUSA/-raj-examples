import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent/'audio'))
from render30 import CHROME, BASE
from playwright.sync_api import sync_playwright
from PIL import Image
TS=[2.8,4.5,7.5,10.8,12.0,14.0,15.4,17.5,18.5,20.5,22.5,24.5]
errs=[]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=CHROME); pg=b.new_page(viewport={'width':540,'height':960},device_scale_factor=2)
    pg.on('console',lambda m: errs.append(m.text) if m.type=='error' else None); pg.on('pageerror',lambda e: errs.append(str(e)))
    pg.goto('file://'+str(BASE/'halloween/reelH.html')); pg.wait_for_function("document.fonts.status==='loaded'"); pg.wait_for_timeout(600)
    pg.evaluate("setReel(63)"); pg.evaluate("drawFrame(0)")
    ims=[]
    for i,t in enumerate(TS):
        pg.evaluate(f"drawFrame({t})"); f=f'/tmp/q{i}.png'; pg.locator('canvas').screenshot(path=f); ims.append(Image.open(f).convert('RGB').resize((360,640)))
    b.close()
sh=Image.new('RGB',(360*6,640*2))
for i,im in enumerate(ims): sh.paste(im,((i%6)*360,(i//6)*640))
sh.save(BASE/'daily-posts/qa_fri11_remix_contact.png'); print('errors',errs)
