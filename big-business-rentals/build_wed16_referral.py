"""Wednesday Dec 16 REFERRAL FLYER: WEDDING OFFICIANTS (profession run: ... Caterer, Florist, Realtor, Officiant).
Hook: you say the vows, someone else has to find the chairs. Plum + gold. Feed 4:5 + story 9:16. FTC line added to fine print."""
import flyer2026 as F
from playwright.sync_api import sync_playwright
F.REFERRAL_FINE = F.REFERRAL_FINE + \
    " · If you share this publicly, say that you earn a reward"
orig = F.render
def checked(name, body, size=(1080, 1350), extra_css=''):
    w, h = size
    html = (f"<!doctype html><html><head><meta charset='utf-8'><style>{F.CSS}{extra_css}</style></head>"
            f"<body style='--w:{w}px;--h:{h}px'><div class='card'>{body}<div class='grain'></div></div></body></html>")
    f = F.OUT/f'{name}_chk.html'; f.write_text(html)
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=F.CHROME); pg = b.new_page(viewport={'width': w, 'height': h})
        pg.goto('file://'+str(f)); pg.wait_for_function("document.fonts.status==='loaded'")
        r = pg.evaluate("""()=>{const q=s=>document.querySelector(s).getBoundingClientRect();
          const c=q('.col'),fi=q('.fine'),ct=q('.contact'),h=q('.h1'),m=q('.money'),t=q('.top');
          return {colH:c.height,h1:[h.top,h.bottom],money:[m.top,m.bottom],fine:[fi.top,fi.bottom],contact:[ct.top,ct.bottom],top:[t.top,t.bottom],
          h1scroll:document.querySelector('.h1').scrollHeight}}""")
        print(name, r); b.close()
    f.unlink()
    return orig(name, body, size, extra_css)
F.render = checked
args = dict(kicker='Wedding officiants · Las Vegas',
            headline_html="You say the vows. We find the <em>chairs.</em>",
            steps=['Send your couples our way with their date and headcount', 'We deliver and pick up. Setup crews available', 'Your thank-you is paid after their event'],
            bg='radial-gradient(120% 80% at 0% 0%,#4a1f5c 0%,#2a1236 50%,#12061a 100%)',
            glow='radial-gradient(55% 40% at 100% 25%,rgba(229,184,75,.30),rgba(229,184,75,0))',
            sub='Every ceremony needs somewhere to sit. Tables, chairs, tents and crews.',
            tags=['Tables + chairs', 'Tents', 'Setup + teardown crews'])
print(F.referral('BB26_Referral_Wed16', **args))
print(F.referral('BB26_Referral_Wed16_Story', size=(1080, 1920), **args))
